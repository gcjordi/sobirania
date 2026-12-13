#!/usr/bin/env bash
set -euo pipefail
d="$(mktemp -d)"
net="sobirania-lab-interna"
image="sobirania-federacio:prova"
receptor="sobirania-receptor-lab"
emissor="sobirania-emissor-lab"
neteja() {
  docker rm -f "$receptor" "$emissor" >/dev/null 2>&1 || true
  docker network rm "$net" >/dev/null 2>&1 || true
  sudo rm -rf -- "$d"
}
trap neteja EXIT
sudo chown 10001:10001 "$d"
common=(--read-only --tmpfs /tmp:rw,nosuid,nodev,size=64m --cap-drop ALL --security-opt no-new-privileges --no-healthcheck -v "$GITHUB_WORKSPACE/lab:/app/lab:ro")
docker run --rm --network none "${common[@]}" -v "$d:/dades:rw" "$image" python -m lab.federacio_nodes prepara
docker network create --internal "$net" >/dev/null
test "$(docker network inspect -f '{{.Internal}}' "$net")" = true
grups=0
prova() {
  local mode="$1" esperat="$2" fase="$3" carpeta=emissor codi=0
  if [ "$mode" = altre ]; then carpeta=altre; fi
  docker run -d --name "$receptor" --network "$net" --network-alias receptor "${common[@]}" \
     -v "$d/receptor:/node:ro" -v "$d/estat:/estat:ro" "$image" python -m lab.federacio_nodes receptor >/dev/null
  for i in $(seq 1 50); do
    if docker logs "$receptor" 2>&1 | grep -q '^PREPARAT$'; then break; fi
    sleep .1
  done
  docker logs "$receptor" 2>&1 | grep -q '^PREPARAT$'
  test -z "$(docker port "$receptor")"
  docker run --name "$emissor" --network "$net" "${common[@]}" -v "$d/$carpeta:/node:ro" \
     "$image" python -m lab.federacio_nodes emissor "$mode" > "$RUNNER_TEMP/emissor.txt" || codi=$?
  test "$codi" = "$esperat"
  test "$(timeout 20 docker wait "$receptor")" = "$esperat"
  test -z "$(docker port "$emissor")"
  docker inspect "$receptor" "$emissor" > "$RUNNER_TEMP/nodes.json"
  docker logs "$receptor" > "$RUNNER_TEMP/receptor.txt" 2>&1
  python - "$RUNNER_TEMP" "$esperat" "$fase" "$net" <<'PY'
import json,sys,pathlib
d=pathlib.Path(sys.argv[1]);ok=sys.argv[2]=="0";fase=sys.argv[3];net=sys.argv[4]
def llegeix(n):
    rows=[json.loads(l.removeprefix("RESULTAT ")) for l in (d/n).read_text().splitlines() if l.startswith("RESULTAT ")]
    assert len(rows)==1
    return rows[0]
r=llegeix("receptor.txt");e=llegeix("emissor.txt")
assert r["correcte"] is ok and e["correcte"] is ok
if ok:
    assert r==e and r["tls"]=="TLSv1.3" and r["estat"]==fase
    assert not r["importat"] and not r["publicat"]
    assert r["elegible"] == (fase=="primera_observacio")
else:assert r["fase"]==fase
a,b=json.loads((d/"nodes.json").read_text())
for n in (a,b):
    h=n["HostConfig"]
    assert n["Config"]["User"]=="10001" and h["ReadonlyRootfs"] is True
    assert "ALL" in h["CapDrop"] and "no-new-privileges" in h["SecurityOpt"]
    assert not h["PortBindings"] and set(n["NetworkSettings"]["Networks"])=={net}
    assert all(not m["RW"] for m in n["Mounts"])
assert a["Id"]!=b["Id"]
ma={m["Source"] for m in a["Mounts"] if m["Destination"] in ("/node","/estat")}
mb={m["Source"] for m in b["Mounts"] if m["Destination"] in ("/node","/estat")}
assert len(ma)==2 and len(mb)==1 and not ma&mb
print("SUPERAT:",fase,"; contenidors i muntatges diferenciats")
PY
  docker rm "$receptor" "$emissor" >/dev/null
  grups=$((grups+1))
}
prova normal 0 primera_observacio
prova sense_certificat 2 tls
prova altre 2 pin_client
prova alterada 2 recepcio
test -z "$(sudo find "$d/estat" -name '*.recepcio.json' -print)"
echo "SUPERAT: inspeccions sense persistència"
# Confirmació fora del transport. Es munten només els fitxers documentals.
docker run --rm --network none "${common[@]}" -v "$d/receptor:/node:ro" -v "$d/estat:/estat:rw" \
  -v "$d/emissor/paquet.json:/paquet.json:ro" -v "$d/emissor/signatura.json:/signatura.json:ro" \
  "$image" python -m lab.federacio_nodes operador registra
prova normal 0 repeticio
docker run --rm --network none "${common[@]}" -v "$d/receptor:/node:ro" -v "$d/estat:/estat:rw" \
  "$image" python -m lab.federacio_nodes operador revoca
prova normal 2 recepcio
printf '{"transaccions_superades":%s,"inspeccio_sense_persistencia":true,"xarxa_interna":true,"ports_publicats":0,"claus_separades":true,"importat":false,"publicat":false}\n' "$grups"

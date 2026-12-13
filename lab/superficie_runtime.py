"""Observació de la superfície efectiva del candidat Trixie, sense xarxa externa.
Les biblioteques no observades no equivalen a codi inabastable.
"""
import json
import os
import subprocess
from pathlib import Path
import acceptacio_pilot as acceptacio

PAQUETS=("bsdutils","libblkid1","liblastlog2-2","libmount1","libsmartcols1",
         "libuuid1","login","mount","util-linux","libacl1","libncursesw6",
         "libtinfo6","ncurses-base","ncurses-bin","libsqlite3-0","libsystemd0",
         "libudev1","perl-base")

def ordre(args):
    p=subprocess.run(args,capture_output=True,text=True,timeout=30)
    return p.returncode,p.stdout,p.stderr

def camins_maps(raw):
    # No conservar adreces virtuals ni informació de memòria.
    return sorted({parts[5] for l in raw.splitlines()
                   if len(parts:=l.split(maxsplit=5))==6 and parts[5].startswith("/")})

def estat_pid():
    s=dict(l.split(":",1) for l in Path("/proc/1/status").read_text().splitlines() if ":" in l)
    return {k:s[k].strip() for k in ("Uid","CapEff","CapPrm","CapBnd","NoNewPrivs","Seccomp")}

def main():
    est=estat_pid()
    xarxa=sorted(p.name for p in Path("/sys/class/net").iterdir())
    assert xarxa==["lo"],xarxa
    assert all(int(x)!=0 for x in est["Uid"].split())
    assert all(int(est[x],16)==0 for x in ("CapEff","CapPrm","CapBnd"))
    assert est["NoNewPrivs"]=="1" and est["Seccomp"]=="2"
    assert os.statvfs("/").f_flag & os.ST_RDONLY
    acceptacio.PORT=7860
    resultat=acceptacio.main()
    informe={"entorn":"Trixie reconstruït, Docker local, network none",
             "controls":est,"interficies_xarxa":xarxa,"arrel_nomes_lectura":True,
             "guardian_superat":resultat==0,"paquets":[],"simulacions_purga":[],
             "avis":"Observació limitada a les peticions de la bateria. No prova inabastabilitat, explotabilitat, absència de vulnerabilitats ni configuració del proveïdor."}
    try:
        carregats={os.path.realpath(p) for p in camins_maps(Path("/proc/1/maps").read_text())}
        informe["mapes_disponibles"]=True
    except OSError:
        carregats=set()
        informe["mapes_disponibles"]=False
    for p in PAQUETS:
        fmt="-f=VERSION=$"+"{Version};ESSENTIAL=$"+"{Essential};PRIORITY=$"+"{Priority}\n"
        c,v,_=ordre(["dpkg-query","-W",fmt,p])
        if c:raise RuntimeError("No s'ha pogut inventariar "+p)
        c,fs,_=ordre(["dpkg-query","-L",p])
        if c:raise RuntimeError("Llista de fitxers absent "+p)
        fitxers=[x for x in fs.splitlines() if x.startswith("/") and os.path.isfile(x)]
        observats=sorted({os.path.realpath(x) for x in fitxers}&carregats)
        informe["paquets"].append({"paquet":p,"metadades":v.strip(),
            "fitxers_executables":sum(os.access(x,os.X_OK) for x in fitxers),
            "fitxers_observats_en_memoria":observats if informe["mapes_disponibles"] else None})
    for p in ("mount","util-linux","ncurses-bin","perl-base"):
        # Simulació únicament: no es purga, no es força la retirada d'essencials.
        c,out,err=ordre(["apt-get","-s","purge",p])
        operacions=[l for l in out.splitlines() if l.startswith(("Remv ","Purg ","Inst ","Conf "))]
        informe["simulacions_purga"].append({"paquet":p,"codi":c,"operacions":operacions,
              "advertiments":err.splitlines()[:12]})
    text=json.dumps(informe,ensure_ascii=False,indent=2)
    Path("/tmp/superficie-runtime.json").write_text(text+"\n",encoding="utf-8")
    print(text,flush=True)
    return resultat

if __name__=="__main__":
    raise SystemExit(main())

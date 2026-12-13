"""Paquet explícit de distribució privada. No desplega ni autoritza."""
import argparse
import hashlib
import io
import json
import posixpath
import re
import subprocess
import zipfile
from pathlib import Path

FITXERS = [
    ".dockerignore",
    ".gitignore",
    "Dockerfile",
    "LICENSE",
    "README.md",
    "SECURITY.md",
    "docs/ACCEPTACIO_PILOT.md",
    "docs/ACCESSIBILITAT.md",
    "docs/AGENTS.md",
    "docs/ARQUITECTURA.md",
    "docs/COBERTURA.md",
    "docs/CONFIANCA.md",
    "docs/CONNECTOR_IDESCAT.md",
    "docs/COORDINADOR.md",
    "docs/CORPUS.md",
    "docs/DECISIO_RC_080.md",
    "docs/DEMOGRAFIA.md",
    "docs/DEPENDENCIES.md",
    "docs/DISTRIBUCIO.md",
    "docs/EXPEDIENTS.md",
    "docs/FEDERACIO_LAB.md",
    "docs/FISCAL.md",
    "docs/IDENTITAT.md",
    "docs/INTEGRAT.md",
    "docs/INTERCANVI.md",
    "docs/INTEROPERABILITAT.md",
    "docs/ITINERARIS.md",
    "docs/LABORATORI_PAIS.md",
    "docs/LABORATORI_REAL.md",
    "docs/LLANCAMENT.md",
    "docs/MOTOR_GENERATIU.md",
    "docs/PILOT.md",
    "docs/PRINCIPIS.md",
    "docs/PRIVACITAT.md",
    "docs/RC_080.md",
    "docs/RC_080_2.md",
    "docs/RC_080_3.md",
    "docs/RC_080_4.md",
    "docs/RC_080_5.md",
    "docs/INTEGRITAT_DEPENDENCIES_RC2.md",
    "docs/RECEPCIO.md",
    "docs/REGISTRE.md",
    "docs/REVISIO_EDITORIAL_ED2.md",
    "docs/RISC_RESIDUAL.md",
    "docs/SEGURETAT.md",
    "docs/SEMANTIC.md",
    "requirements-generatiu.txt",
    "sobirania/__init__.py",
    "sobirania/agents.py",
    "sobirania/client.py",
    "sobirania/cobertura.json",
    "sobirania/cobertura.py",
    "sobirania/coneixement.py",
    "sobirania/confianca.py",
    "sobirania/contracte.json",
    "sobirania/contracte.py",
    "sobirania/coordinador.py",
    "sobirania/core.py",
    "sobirania/corpus.py",
    "sobirania/corpus_fonts.json",
    "sobirania/demografia.py",
    "sobirania/evidencies.py",
    "sobirania/expedients.py",
    "sobirania/fiscal.py",
    "sobirania/fitxes_revisades.json",
    "sobirania/fonts.json",
    "sobirania/generatiu.py",
    "sobirania/guardian.py",
    "sobirania/identitat.py",
    "sobirania/idescat.py",
    "sobirania/integrat.py",
    "sobirania/intercanvi.py",
    "sobirania/itineraris.py",
    "sobirania/laboratori.py",
    "sobirania/magatzem.py",
    "sobirania/manifest_corpus.json",
    "sobirania/politica.py",
    "sobirania/recepcio.py",
    "sobirania/registre.py",
    "sobirania/server.py",
    "web/app.js",
    "web/index.html",
    "web/style.css"
]
MAX_FITXER=2*1024*1024
MAX_TOTAL=12*1024*1024
REPO="https://github.com/gcjordi/sobirania"

def git(*args):
    return subprocess.check_output(["git",*args],timeout=30)

def sha(b):
    return hashlib.sha256(b).hexdigest()

def json_bytes(x):
    return (json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2)+"\n").encode()

def comprova_enllacos(out):
    """Comprova destinacions relatives d'enllaços Markdown simples del paquet.

    No resol ancoratges, sintaxi Markdown complexa ni comprova webs remotes.
    Els documents exclosos s'han de referenciar amb un permalink de GitHub.
    """
    for ruta, data in sorted(out.items()):
        if not ruta.endswith(".md"):
            continue
        for desti in re.findall(r'(?<!!)\[[^\]\n]+\]\(([^\s)]+)\)', data.decode("utf-8")):
            if desti.startswith("#") or "://" in desti or desti.startswith("mailto:"):
                continue
            target=posixpath.normpath(posixpath.join(posixpath.dirname(ruta),desti.split("#",1)[0]))
            if target not in out:
                raise ValueError("Referència fora del paquet: "+ruta+" -> "+target)

def contingut(commit):
    if not re.fullmatch(r"[a-f0-9]{40}",commit) or git("rev-parse","--verify",commit+"^{commit}").decode().strip()!=commit:
        raise ValueError("Cal un commit complet disponible localment.")
    out={}
    for p in FITXERS:
        tree=git("ls-tree",commit,"--",p).decode().strip()
        if not tree.startswith("100644 blob ") or tree.split("\t",1)[-1]!=p:
            raise ValueError("Fitxer absent o no ordinari: "+p)
        data=git("show",commit+":"+p)
        if len(data)>MAX_FITXER:
            raise ValueError("Fitxer massa gran.")
        out[p]=data
    comprova_enllacos(out)
    v=re.fullmatch(r'(?s).*?__version__\s*=\s*[\'"]([0-9]+\.[0-9]+\.[0-9]+(?:-(?:rc|dev)\.[0-9]+)?)[\'"]\s*',out["sobirania/__init__.py"].decode())
    if not v:raise ValueError("Versió no reconeguda.")
    versio=v.group(1)
    if ("v"+versio).encode() not in out["README.md"] or versio.encode() not in out["web/index.html"]:
        raise ValueError("Versions discordants.")
    out["ORIGEN.json"]=json_bytes({"repositori":REPO,"commit":commit,"versio":versio,"tipus":"candidat de distribució privada; GitHub és la font de veritat","autoritzacio_publica":False})
    out["MANIFEST.json"]=json_bytes({"esquema":1,"commit":commit,"versio":versio,"autoritzacio_publica":False,"risc_acceptat":False,"fitxers":[{"ruta":p,"bytes":len(b),"sha256":sha(b)} for p,b in sorted(out.items())]})
    if sum(map(len,out.values()))>MAX_TOTAL:raise ValueError("Paquet massa gran.")
    return out

def paquet(out):
    buf=io.BytesIO()
    with zipfile.ZipFile(buf,"w",compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for p,b in sorted(out.items()):
            info=zipfile.ZipInfo(p,(1980,1,1,0,0,0))
            info.compress_type=zipfile.ZIP_DEFLATED
            info.create_system=3
            info.external_attr=0o100644<<16
            z.writestr(info,b,compresslevel=9)
    return buf.getvalue()

def verifica(path,esperat):
    if Path(path).stat().st_size>MAX_TOTAL:raise ValueError("ZIP massa gran.")
    with zipfile.ZipFile(path) as z:
        entries=z.infolist()
        names=[x.filename for x in entries]
        if len(names)!=len(set(names)) or set(names)!=set(esperat):
            raise ValueError("Fitxers absents, extres o duplicats.")
        for x in entries:
            b=esperat[x.filename]
            if x.is_dir() or x.file_size!=len(b) or (x.external_attr>>16)!=0o100644:
                raise ValueError("Mida o tipus incorrectes: "+x.filename)
            if z.read(x)!=b:
                raise ValueError("Contingut discrepant: "+x.filename)
    return {"fitxers_verificats":len(esperat),"sha256_paquet":sha(Path(path).read_bytes()),"risc_acceptat":False,"autoritzacio_publica":False}

def main():
    p=argparse.ArgumentParser(description="Distribució candidata, sense publicació")
    p.add_argument("accio",choices=["crea","verifica"])
    p.add_argument("commit")
    p.add_argument("fitxer",type=Path)
    a=p.parse_args()
    out=contingut(a.commit)
    if a.accio=="crea":
        b=paquet(out)
        with a.fitxer.open("xb") as h:h.write(b)
    resultat=verifica(a.fitxer,out)
    print(json.dumps(resultat,ensure_ascii=False))
    return 0

if __name__=="__main__":
    raise SystemExit(main())

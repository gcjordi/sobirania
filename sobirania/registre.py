"""Registre d'integritat de les edicions del corpus. No acredita vigència ni autoria."""
import argparse
import hashlib
import json
import re
from pathlib import Path
from .generatiu import objecte_sense_duplicats

ARREL=Path(__file__).parent
MANIFEST=ARREL/"manifest_corpus.json"
TIPUS=("fitxes","preguntes")
LIMITS={"fitxes":1000,"preguntes":200}

class IntegritatError(RuntimeError):
    """El corpus no correspon a l'edició registrada."""

def llegeix(path,limit):
    with Path(path).open("rb") as f:
        raw=f.read(limit+1)
    if len(raw)>limit:raise ValueError("Fitxer documental massa gran.")
    return json.loads(raw.decode("utf-8"),object_pairs_hook=objecte_sense_duplicats)

def digest(x):
    return hashlib.sha256(json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(",",":"),allow_nan=False).encode("utf-8")).hexdigest()

def entrades(registres):
    return sorted(({"id":r["id"],"sha256":digest(r)} for r in registres),key=lambda r:r["id"])

def valida_manifest(m):
    if not isinstance(m,dict) or set(m)!={"esquema","edicio",*TIPUS} or type(m["esquema"]) is not int or m["esquema"]!=1 or type(m["edicio"]) is not int or not 1<=m["edicio"]<=1000000:
        raise ValueError("Manifest incorrecte.")
    for t in TIPUS:
        rs=m[t]
        if not isinstance(rs,list) or not 1<=len(rs)<=LIMITS[t]:
            raise ValueError("Nombre de registres incorrecte.")
        ids=[]
        for r in rs:
            if not isinstance(r,dict) or set(r)!={"id","sha256"} or not isinstance(r["id"],str) or not isinstance(r["sha256"],str) or not re.fullmatch(r"[a-z0-9-]{1,64}",r["id"]) or not re.fullmatch(r"[a-f0-9]{64}",r["sha256"]):
                raise ValueError("Entrada de manifest incorrecta.")
            ids.append(r["id"])
        if ids!=sorted(set(ids)):
            raise ValueError("Identificadors de manifest duplicats o desordenats.")
    return m

def carrega_manifest():
    try:return valida_manifest(llegeix(MANIFEST,262144))
    except (OSError,ValueError,TypeError,RecursionError) as e:
        raise IntegritatError("Manifest del corpus no verificable.") from e

def verifica(t,registres,m=None):
    if t not in TIPUS:raise ValueError("Tipus de registre incorrecte.")
    if m is None:m=carrega_manifest()
    if entrades(registres)!=m[t]:
        raise IntegritatError("El corpus no correspon al manifest registrat.")
    return m

def construeix(fitxes,preguntes,edicio):
    return valida_manifest({"esquema":1,"edicio":edicio,"fitxes":entrades(fitxes),"preguntes":entrades(preguntes)})

def canvis(anterior,nou):
    resum={}
    for t in TIPUS:
        a={r["id"]:r["sha256"] for r in anterior[t]}
        b={r["id"]:r["sha256"] for r in nou[t]}
        resum[t]={"altes":sorted(b.keys()-a.keys()),"baixes":sorted(a.keys()-b.keys()),
                  "modificacions":sorted(k for k in a.keys()&b.keys() if a[k]!=b[k])}
    return resum

def dades_candidatures():
    # Només eina local de manteniment. No passa per la comprovació de l'edició antiga.
    from .coneixement import valida as valida_fitxes
    from .cobertura import valida as valida_preguntes
    fs=valida_fitxes(llegeix(ARREL/"fitxes_revisades.json",1024*1024))
    ps=valida_preguntes(llegeix(ARREL/"cobertura.json",262144),fs)
    return fs,ps

def estat():
    from .coneixement import carrega
    from .cobertura import carrega_registres
    m=carrega_manifest()
    fs=carrega()
    ps=carrega_registres(fs)
    verifica("fitxes",fs,m)
    verifica("preguntes",ps,m)
    return {"edicio":m["edicio"],"sha256_manifest":digest(m),"fitxes":len(fs),
            "preguntes":len(ps),"integritat":"verificada",
            "avis":"Integritat interna de l'edició, no signatura d'origen ni revisió jurídica independent."}

def proposa(sortida):
    anterior=carrega_manifest()
    fs,ps=dades_candidatures()
    nou=construeix(fs,ps,anterior["edicio"]+1)
    diff=canvis(anterior,nou)
    if not any(v for t in diff.values() for v in t.values()):
        raise ValueError("No hi ha canvis documentals.")
    # No sobreescriu cap fitxer, ni modifica el manifest registrat.
    with Path(sortida).open("x",encoding="utf-8") as f:
        json.dump(nou,f,ensure_ascii=False,indent=2)
        f.write("\n")
    return {"edicio_proposada":nou["edicio"],"sha256_manifest":digest(nou),
            "canvis":diff,"publicada":False,"avis":"Requereix revisió editorial i incorporació explícita a Git."}

def main():
    p=argparse.ArgumentParser(description="Registre d'edicions de SobiranIA")
    g=p.add_mutually_exclusive_group(required=True)
    g.add_argument("--verifica",action="store_true")
    g.add_argument("--proposa",metavar="FITXER_NOU")
    a=p.parse_args()
    try: r=estat() if a.verifica else proposa(a.proposa)
    except (ValueError,OSError,IntegritatError,RecursionError) as e:
        p.exit(1,f"Registre no acceptat: {e}\n")
    print(json.dumps(r,ensure_ascii=False,indent=2))

if __name__=="__main__":
    main()

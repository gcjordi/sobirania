"""Verificador independent d'expedients compactes. Només biblioteca estàndard."""
import argparse
import json
import sys
from pathlib import Path
from decimal import DecimalException
from . import __version__
from .expedients import crea, verifica_expedient
from .guardian import MAX_COS, decodifica
from .registre import digest, IntegritatError

def llegeix(path):
    with Path(path).open("rb") as f:
        return decodifica(f.read(MAX_COS+1))

def escriu_nou(path,data,*,compacte=False):
    # Serialitzar abans de crear el fitxer. Mai sobreescriure ni seguir enllaços existents.
    raw=json.dumps(data,ensure_ascii=False,allow_nan=False,
                   separators=(",",":") if compacte else None,
                   indent=None if compacte else 2).encode("utf-8")+b"\n"
    if compacte and len(raw)>MAX_COS:
        raise ValueError("L'expedient supera el límit d'importació.")
    with Path(path).open("xb") as f:
        f.write(raw)

def informe(e,r):
    reproduits=r["resultats_reproduits"]
    doc=r["documentacio"]
    return {"esquema":1,"versio_verificador":__version__,
            "sha256_expedient":e["sha256_expedient"],
            "empremta_interna":r["empremta_interna"],
            "models":r["models"],"resultats_reproduits":reproduits,
            "documentacio":doc,
            "sha256_resultats_recalculats":digest(r["resultats"]),
            "estat":"coincident" if reproduits and doc=="coincident" else "discrepancies",
            "dades_oficials":False,"avis":r["avis"]}

def main(argv=None):
    p=argparse.ArgumentParser(description="Verificació local d'expedients SobiranIA")
    sub=p.add_subparsers(dest="operacio",required=True)
    c=sub.add_parser("crea",help="Crea un expedient a partir d'hipòtesis JSON")
    c.add_argument("entrada",type=Path)
    c.add_argument("sortida",type=Path)
    v=sub.add_parser("verifica",help="Recalcula i compara un expedient compacte")
    v.add_argument("entrada",type=Path)
    v.add_argument("--informe",type=Path)
    v.add_argument("--resultats",type=Path)
    a=p.parse_args(argv)
    try:
        dades=llegeix(a.entrada)
        if a.operacio=="crea":
            r=crea(dades)
            escriu_nou(a.sortida,r["expedient"],compacte=True)
            print(json.dumps({"estat":"creat","sha256_expedient":r["expedient"]["sha256_expedient"],
                              "models":len(r["expedient"]["models"]),"dades_oficials":False},ensure_ascii=False))
            return 0
        r=verifica_expedient(dades)
        inf=informe(dades,r)
        # Comprovar destinacions abans d'escriure; open xb és la protecció final.
        sortides=[x for x in (a.informe,a.resultats) if x is not None]
        if len(set(x.resolve() for x in sortides))!=len(sortides) or any(x.exists() or x.is_symlink() for x in sortides):
            raise ValueError("Les destinacions han de ser fitxers nous i diferents.")
        if a.informe:escriu_nou(a.informe,inf)
        if a.resultats:
            escriu_nou(a.resultats,{"informe":inf,"resultats_recalculats":r["resultats"]})
        print(json.dumps(inf,ensure_ascii=False,indent=2))
        return 0 if inf["estat"]=="coincident" else 2
    except (OSError,ValueError,TypeError,OverflowError,RecursionError,DecimalException,IntegritatError):
        print("Expedient o operació no verificable. No s'ha acreditat cap coincidència.",file=sys.stderr)
        return 1

if __name__=="__main__":
    raise SystemExit(main())

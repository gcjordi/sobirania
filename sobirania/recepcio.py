"""Recepció documental explícita i monotònica per clau. No importa contingut."""
import argparse
import json
import os
import secrets
import subprocess
from pathlib import Path
from . import confianca,identitat,intercanvi,registre
from .generatiu import objecte_sense_duplicats

MAX_ESTAT=2048
SUFIX=".recepcio.json"

def valida_estat(x,id):
    intercanvi.claus(x,{"esquema","id_clau","edicio","sha256_manifest","sha256_paquet","sha256_estat"})
    if type(x["esquema"]) is not int or x["esquema"]!=1 or x["id_clau"]!=id:
        raise ValueError("Estat de recepció incorrecte.")
    if type(x["edicio"]) is not int or not 1<=x["edicio"]<=1000000:
        raise ValueError("Edició registrada incorrecta.")
    for k in ("id_clau","sha256_manifest","sha256_paquet","sha256_estat"):
        confianca.identificador(x[k])
    if registre.digest({k:v for k,v in x.items() if k!="sha256_estat"})!=x["sha256_estat"]:
        raise ValueError("Integritat de l'estat discrepant.")
    return x

def estat(fd,id):
    raw=confianca.llegeix(fd,id+SUFIX,MAX_ESTAT)
    if raw is None:return None
    return valida_estat(json.loads(raw.decode("utf-8"),object_pairs_hook=objecte_sense_duplicats),id)

def persisteix(fd,id,x):
    nom=id+SUFIX
    tmp=".recepcio-"+secrets.token_hex(16)+".tmp"
    raw=(json.dumps(x,sort_keys=True,separators=(",",":"))+"\n").encode()
    valida_estat(x,id)
    if len(raw)>MAX_ESTAT:raise ValueError("Estat massa gran.")
    try:
        confianca.escriu(fd,tmp,raw)
        os.replace(tmp,nom,src_dir_fd=fd,dst_dir_fd=fd)
        os.fsync(fd)
    finally:
        try:os.unlink(tmp,dir_fd=fd)
        except FileNotFoundError:pass

def classifica(anterior,edicio,manifest):
    if anterior is None:return "primera_observacio"
    if edicio<anterior["edicio"]:return "regressio"
    if edicio==anterior["edicio"]:
        return "repeticio" if manifest==anterior["sha256_manifest"] else "conflicte"
    return "edicio_superior"

def recepcio(path,paquet,signatura,*,confirma=None):
    """Sense confirmació: només inspecció. Amb SHA confirmat: registra observació."""
    if not isinstance(signatura,dict):raise ValueError("Signatura incorrecta.")
    id=confianca.identificador(signatura.get("id_clau"))
    if confirma is not None:confianca.identificador(confirma)
    with confianca.bloqueig(path,escriptura=confirma is not None) as fd:
        e,pub=confianca.estat(fd,id)
        if e!="autoritzada":raise confianca.ErrorConfianca("Clau "+e+".")
        identitat.verifica(paquet,signatura,pub)
        informe=intercanvi.compara(paquet)
        h=paquet["sha256_paquet"]
        if confirma is not None and confirma!=h:
            raise ValueError("L'empremta confirmada no correspon al paquet.")
        m=paquet["manifest"]
        edicio=m["edicio"];manifest=registre.digest(m)
        anterior=estat(fd,id)
        c=classifica(anterior,edicio,manifest)
        elegible=c in ("primera_observacio","edicio_superior")
        desat=False
        if confirma is not None and elegible:
            x={"esquema":1,"id_clau":id,"edicio":edicio,
               "sha256_manifest":manifest,"sha256_paquet":h}
            x["sha256_estat"]=registre.digest(x)
            persisteix(fd,id,x)
            desat=True
        return {"id_clau":id,"sha256_paquet":h,"signatura_valida":True,
                "clau_autoritzada":True,"estat_recepcio":c,"elegible_registre":elegible,
                "observacio_registrada":desat,"edicio_anterior":None if anterior is None else anterior["edicio"],
                "edicio_declarada":edicio,"comparacio_documental":informe,
                "importat":False,"publicat":False,"revisio_editorial_requerida":True,
                "avis":"Ordre d'observació per clau autoritzada, no frescor temporal ni aprovació del contingut. Comparació local independent. No s'ha importat ni publicat res."}

def main():
    p=argparse.ArgumentParser(description="Recepció documental local")
    p.add_argument("registre",type=Path)
    p.add_argument("accio",choices=["inspecciona","registra"])
    p.add_argument("paquet",type=Path);p.add_argument("signatura",type=Path)
    p.add_argument("--confirma")
    a=p.parse_args()
    try:
        if (a.accio=="registra")!=(a.confirma is not None):
            raise ValueError("Cal confirmació explícita només per registrar.")
        x=intercanvi.llegeix(identitat.llegeix(a.paquet,intercanvi.MAX_BYTES))
        z=json.loads(identitat.llegeix(a.signatura,identitat.MAX_SIGNATURA).decode("utf-8"),object_pairs_hook=objecte_sense_duplicats)
        r=recepcio(a.registre,x,z,confirma=a.confirma)
        print(json.dumps(r,ensure_ascii=False,indent=2))
        return 0 if r["elegible_registre"] else 2
    except (OSError,ValueError,TypeError,registre.IntegritatError,RecursionError,subprocess.TimeoutExpired):
        print("Recepció no acceptada.");return 1

if __name__=="__main__":
    raise SystemExit(main())

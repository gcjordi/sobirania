"""Registre local de confiança explícita. No és una PKI ni un importador."""
import argparse
import fcntl
import json
import os
import re
import stat
import subprocess
from contextlib import contextmanager
from pathlib import Path
from . import identitat,intercanvi,registre
from .generatiu import objecte_sense_duplicats

MARCA=b"revocada\n"

class ErrorConfianca(ValueError):
    pass

def identificador(x):
    if not isinstance(x,str) or not re.fullmatch(r"[a-f0-9]{64}",x):
        raise ErrorConfianca("Identificador de clau incorrecte.")
    return x

def inicia(path):
    Path(path).mkdir(mode=0o700,parents=False,exist_ok=False)

@contextmanager
def bloqueig(path,escriptura=False):
    fd=os.open(path,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
    try:
        s=os.fstat(fd)
        if s.st_uid!=os.getuid() or s.st_mode&0o077:
            raise ErrorConfianca("Directori de confiança no privat.")
        fcntl.flock(fd,fcntl.LOCK_EX if escriptura else fcntl.LOCK_SH)
        yield fd
    finally:
        os.close(fd)

def llegeix(fd,nom,limit):
    try:
        n=os.open(nom,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK,dir_fd=fd)
    except FileNotFoundError:
        return None
    with os.fdopen(n,"rb") as h:
        s=os.fstat(h.fileno())
        if not stat.S_ISREG(s.st_mode) or s.st_uid!=os.getuid() or s.st_mode&0o077:
            raise ErrorConfianca("Registre no segur.")
        b=h.read(limit+1)
    if not 1<=len(b)<=limit:
        raise ErrorConfianca("Registre malmès.")
    return b

def escriu(fd,nom,b):
    n=os.open(nom,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600,dir_fd=fd)
    with os.fdopen(n,"wb") as h:
        h.write(b);h.flush();os.fsync(h.fileno())
    os.fsync(fd)

def estat(fd,id):
    id=identificador(id)
    rev=llegeix(fd,id+".revocada",len(MARCA))
    if rev is not None:
        if rev!=MARCA:raise ErrorConfianca("Marca de revocació malmesa.")
        return "revocada",None
    pub=llegeix(fd,id+".der",44)
    if pub is None:return "desconeguda",None
    if identitat.id_clau(pub)!=id:
        raise ErrorConfianca("Clau registrada discrepant.")
    return "autoritzada",pub

def autoritza(path,pub,empremta_confirmada):
    id=identitat.id_clau(pub)
    if identificador(empremta_confirmada)!=id:
        raise ErrorConfianca("L'empremta confirmada no correspon a la clau.")
    with bloqueig(path,True) as fd:
        e,_=estat(fd,id)
        if e!="desconeguda":raise ErrorConfianca("Clau ja registrada o revocada.")
        escriu(fd,id+".der",pub)
    return {"id_clau":id,"estat":"autoritzada","abast":"signatura_documental"}

def revoca(path,id):
    id=identificador(id)
    with bloqueig(path,True) as fd:
        e,_=estat(fd,id)
        if e!="autoritzada":raise ErrorConfianca("Cal una clau autoritzada no revocada.")
        escriu(fd,id+".revocada",MARCA)
    return {"id_clau":id,"estat":"revocada"}

def consulta(path,id):
    with bloqueig(path) as fd:
        e,_=estat(fd,id)
    return {"id_clau":id,"estat":e}

def verifica(path,paquet,signatura):
    if not isinstance(signatura,dict):raise ErrorConfianca("Signatura incorrecta.")
    id=identificador(signatura.get("id_clau"))
    with bloqueig(path) as fd:
        e,pub=estat(fd,id)
        if e!="autoritzada":raise ErrorConfianca("Clau "+e+".")
        r=identitat.verifica(paquet,signatura,pub)
        informe=intercanvi.compara(paquet)
        return dict(r,clau_confiada_per_operador=True,
                    abast="signatura_documental",estat_confianca=e,
                    comparacio_documental=informe,
                    revisio_editorial_requerida=True,
                    avis="Signatura correcta d'una clau autoritzada localment en el moment de la verificació. No acredita identitat institucional, veracitat ni aprovació editorial. No s'ha importat ni publicat res.")

def main():
    p=argparse.ArgumentParser(description="Registre de confiança local de SobiranIA")
    p.add_argument("registre",type=Path)
    sub=p.add_subparsers(dest="accio",required=True)
    sub.add_parser("inicia")
    a=sub.add_parser("autoritza");a.add_argument("publica");a.add_argument("empremta_confirmada")
    for nom in ("revoca","consulta"):
        a=sub.add_parser(nom);a.add_argument("id")
    a=sub.add_parser("verifica");a.add_argument("paquet");a.add_argument("signatura")
    a=p.parse_args()
    try:
        if a.accio=="inicia":
            inicia(a.registre);r={"registre_creat":True,"claus_autoritzades":0}
        elif a.accio=="autoritza":
            r=autoritza(a.registre,identitat.llegeix(a.publica,44),a.empremta_confirmada)
        elif a.accio=="revoca":r=revoca(a.registre,a.id)
        elif a.accio=="consulta":r=consulta(a.registre,a.id)
        else:
            x=intercanvi.llegeix(identitat.llegeix(a.paquet,intercanvi.MAX_BYTES))
            z=json.loads(identitat.llegeix(a.signatura,identitat.MAX_SIGNATURA).decode("utf-8"),object_pairs_hook=objecte_sense_duplicats)
            r=verifica(a.registre,x,z)
        print(json.dumps(r,ensure_ascii=False,indent=2));return 0
    except (OSError,ValueError,TypeError,registre.IntegritatError,RecursionError,subprocess.TimeoutExpired):
        print("Operació de confiança no acceptada.");return 1

if __name__=="__main__":
    raise SystemExit(main())

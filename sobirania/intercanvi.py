"""Intercanvi documental fora de línia. Mai no importa ni publica una edició."""
import argparse
import json
import re
import unicodedata
from pathlib import Path
from . import __version__,registre,coneixement,cobertura
from .generatiu import objecte_sense_duplicats

MAX_BYTES=512*1024
MAX_NODES=40000
MAX_DEPTH=12
FORMAT="sobirania-corpus-1"
AVIS="Integritat interna i comparació amb l'edició local; no acredita autoria, autenticitat, vigència, drets ni aprovació editorial. No s'ha importat ni publicat res."

def claus(x,esperades):
    if not isinstance(x,dict) or set(x)!=esperades:
        raise ValueError("Camps d'intercanvi incorrectes.")

def estructura(x):
    pila=[(x,0)]
    n=0
    while pila:
        v,d=pila.pop()
        n+=1
        if n>MAX_NODES or d>MAX_DEPTH:
            raise ValueError("Estructura massa complexa.")
        if isinstance(v,dict):
            pila.extend((k,d+1) for k in v)
            pila.extend((y,d+1) for y in v.values())
        elif isinstance(v,list):
            pila.extend((y,d+1) for y in v)
        elif isinstance(v,str):
            if any(unicodedata.category(c) in ("Cf","Cs") or
                   (unicodedata.category(c)=="Cc" and c not in "\t\r\n") for c in v):
                raise ValueError("Caràcter no admès.")
        elif type(v) not in (int,bool,type(None)):
            raise ValueError("Tipus de dada no admès.")

def _constant(v):
    raise ValueError("Constant JSON no admesa.")

def bytes_json(x):
    raw=(json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(",",":"),allow_nan=False)+"\n").encode()
    if len(raw)>MAX_BYTES:raise ValueError("Paquet documental massa gran.")
    return raw

def edicio_local():
    m=registre.carrega_manifest()
    fs=coneixement.carrega()
    ps=cobertura.carrega_registres(fs)
    registre.verifica("fitxes",fs,m)
    registre.verifica("preguntes",ps,m)
    return m,fs,ps

def crea():
    m,fs,ps=edicio_local()
    x={"format":FORMAT,"esquema":1,"idioma":"ca",
       "versio_declarada":__version__,"manifest":m,
       "fitxes":sorted(fs,key=lambda f:f["id"]),
       "preguntes":sorted(ps,key=lambda p:p["id"])}
    x["sha256_paquet"]=registre.digest(x)
    valida(x)
    bytes_json(x)
    return x

def valida(x):
    estructura(x)
    claus(x,{"format","esquema","idioma","versio_declarada","manifest","fitxes","preguntes","sha256_paquet"})
    if x["format"]!=FORMAT or type(x["esquema"]) is not int or x["esquema"]!=1 or x["idioma"]!="ca":
        raise ValueError("Format no admès.")
    if not isinstance(x["versio_declarada"],str) or not re.fullmatch(r"[0-9]{1,6}\.[0-9]{1,6}\.[0-9]{1,6}(?:-(?:rc|dev)\.[0-9]{1,6})?",x["versio_declarada"]):
        raise ValueError("Versió declarada incorrecta.")
    h=x["sha256_paquet"]
    if not isinstance(h,str) or not re.fullmatch(r"[a-f0-9]{64}",h):
        raise ValueError("Empremta incorrecta.")
    if registre.digest({k:v for k,v in x.items() if k!="sha256_paquet"})!=h:
        raise ValueError("Empremta de paquet discrepant.")
    m=registre.valida_manifest(x["manifest"])
    fs=coneixement.valida(x["fitxes"])
    ps=cobertura.valida(x["preguntes"],fs)
    for t,rs in (("fitxes",fs),("preguntes",ps)):
        if [r["id"] for r in rs]!=sorted(r["id"] for r in rs):
            raise ValueError("Registres desordenats.")
        registre.verifica(t,rs,m)
    bytes_json(x)
    return m

def llegeix(raw):
    if not isinstance(raw,bytes) or not 1<=len(raw)<=MAX_BYTES:
        raise ValueError("Mida no admesa.")
    try:
        x=json.loads(raw.decode("utf-8"),object_pairs_hook=objecte_sense_duplicats,parse_constant=_constant)
        valida(x)
    except RecursionError:
        raise ValueError("Estructura massa profunda.") from None
    return x

def compara(x):
    m=valida(x)
    local,_,_=edicio_local()
    dl,dr=registre.digest(local),registre.digest(m)
    if dl==dr:estat="coincident"
    elif local["edicio"]==m["edicio"]:estat="conflicte_mateixa_edicio"
    elif m["edicio"]>local["edicio"]:estat="edicio_declarada_superior"
    else:estat="edicio_declarada_inferior"
    return {"format":FORMAT,"sha256_paquet":x["sha256_paquet"],
            "edicio_local":local["edicio"],"edicio_declarada":m["edicio"],
            "sha256_manifest_local":dl,"sha256_manifest_declarat":dr,
            "estat":estat,"canvis":registre.canvis(local,m),
            "fitxes":len(x["fitxes"]),"preguntes":len(x["preguntes"]),
            "integritat_interna":True,"origen_autenticat":False,
            "importat":False,"publicat":False,"revisio_editorial_requerida":True,"avis":AVIS}

def main():
    p=argparse.ArgumentParser(description="Intercanvi documental fora de línia")
    p.add_argument("accio",choices=["exporta","verifica"])
    p.add_argument("fitxer",type=Path)
    a=p.parse_args()
    try:
        if a.accio=="exporta":
            x=crea()
            informe=compara(x)
            with a.fitxer.open("xb") as h:h.write(bytes_json(x))
        else:
            with a.fitxer.open("rb") as h:x=llegeix(h.read(MAX_BYTES+1))
            informe=compara(x)
        print(json.dumps(informe,ensure_ascii=False,indent=2))
        return 0
    except (OSError,ValueError,TypeError,registre.IntegritatError,RecursionError):
        print("Paquet documental no acceptat.")
        return 1

if __name__=="__main__":
    raise SystemExit(main())

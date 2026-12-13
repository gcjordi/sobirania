"""Guia de cobertura explícita. No infereix intencions ni respon preguntes lliures."""
import json
import re
from pathlib import Path
from .coneixement import carrega,empremta
from .generatiu import objecte_sense_duplicats

CAMPS={"id","fitxa","pregunta","sha256","fragments"}
AVIS="Fragments literals dels resums propis revisats, no del text legal. No s'acredita vigència ni aplicabilitat jurídica. Selecciona una pregunta concreta; no s'interpreten preguntes lliures."

def valida(registres,fitxes):
    if not isinstance(registres,list) or not 1<=len(registres)<=200:
        raise ValueError("Guia de cobertura incorrecta.")
    per_id={f["id"]:f for f in fitxes}
    ids=set()
    for r in registres:
        if not isinstance(r,dict) or set(r)!=CAMPS or any(not isinstance(r[k],str) for k in CAMPS-{"fragments"}):
            raise ValueError("Registre de cobertura incorrecte.")
        if not re.fullmatch(r"[a-z0-9-]{1,64}",r["id"]) or r["id"] in ids:
            raise ValueError("Identificador de cobertura incorrecte.")
        ids.add(r["id"])
        f=per_id.get(r["fitxa"])
        if f is None or empremta(f)!=r["sha256"]:
            raise ValueError("Fitxa absent o modificada; cal revisar la cobertura.")
        if not 1<=len(r["pregunta"])<=300 or not r["pregunta"].endswith("?"):
            raise ValueError("Pregunta de cobertura incorrecta.")
        frases=re.split(r"(?<=[.!?])\s+",f["text"].strip())
        t=r["fragments"]
        if not isinstance(t,list) or not 1<=len(t)<=len(frases) or any(not isinstance(x,str) or x not in frases for x in t):
            raise ValueError("Fragment sense evidència literal.")
        pos=[frases.index(x) for x in t]
        if pos!=sorted(set(pos)):
            raise ValueError("Ordre o duplicació de fragments incorrectes.")
    return registres

def guia():
    fitxes=carrega()
    raw=Path(__file__).with_name("cobertura.json").read_bytes()
    if len(raw)>262144:raise ValueError("Guia massa gran.")
    r=valida(json.loads(raw,object_pairs_hook=objecte_sense_duplicats),fitxes)
    per_id={f["id"]:f for f in fitxes}
    return {"tipus":"guia documental de cobertura explícita","inferencies_llm":0,
            "preguntes":[{"id":x["id"],"pregunta":x["pregunta"],"modul":per_id[x["fitxa"]]["modul"]} for x in r],
            "avis":AVIS}

def respon(id):
    if not isinstance(id,str) or not re.fullmatch(r"[a-z0-9-]{1,64}",id):
        raise ValueError("Identificador de cobertura incorrecte.")
    fitxes=carrega()
    raw=Path(__file__).with_name("cobertura.json").read_bytes()
    if len(raw)>262144:raise ValueError("Guia massa gran.")
    r=valida(json.loads(raw,object_pairs_hook=objecte_sense_duplicats),fitxes)
    x=next((x for x in r if x["id"]==id),None)
    base={"tipus":"consulta guiada","inferencies_llm":0,"avis":AVIS,"resposta":None,"font":None}
    if x is None:return dict(base,codi="sense_cobertura")
    f=next(f for f in fitxes if f["id"]==x["fitxa"])
    return dict(base,codi="fragment_revisat",pregunta=x["pregunta"],resposta=" ".join(x["fragments"]),
                font={k:f[k] for k in ("id","titol","norma","article","url","revisio","vigencia")},
                sha256_fitxa=x["sha256"])

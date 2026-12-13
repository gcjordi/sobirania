"""Resums propis amb traçabilitat. Separats de les captures i del LLM."""
import hashlib
import json
import re
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit
from .core import tokens
from .politica import peticio_falsificacio
from .generatiu import objecte_sense_duplicats

CAMPS={"id","modul","titol","norma","article","url","text","termes","idioma","revisio","estat","origen","drets","vigencia"}
ORIGENS={"19/2014":"BOE-A-2015-470","39/2015":"BOE-A-2015-10565"}
MODULS={"govern","ciutadania","dret"}
MAX_FITXES=1000

def valida(registres):
    if not isinstance(registres,list) or len(registres)>MAX_FITXES:
        raise ValueError("Corpus revisat invàlid.")
    ids=set()
    for f in registres:
        if not isinstance(f,dict) or set(f)!=CAMPS or any(not isinstance(v,str) or not v.strip() or len(v)>2000 for v in f.values()):
            raise ValueError("Metadades incorrectes.")
        if not re.fullmatch(r"[a-z0-9-]{1,64}",f["id"]) or f["id"] in ids:
            raise ValueError("Identificador duplicat o invàlid.")
        ids.add(f["id"])
        if f["modul"] not in MODULS or f["idioma"]!="ca" or f["estat"]!="resum_revisat" or f["drets"]!="redacció pròpia sobre disposició legal" or f["vigencia"]!="no certificada" or f["origen"]!="BOE — text consolidat consultat":
            raise ValueError("Fitxa no autoritzada per a consulta documental.")
        date.fromisoformat(f["revisio"])
        if not re.fullmatch(r"\d+(?:\.\d+)?(?:–\d+(?:\.\d+)?)?",f["article"]):
            raise ValueError("Article invàlid.")
        if f["norma"] not in ORIGENS:
            raise ValueError("Norma no catalogada.")
        u=urlsplit(f["url"])
        if u.scheme!="https" or u.netloc!="www.boe.es" or u.path!="/buscar/act.php" or u.query!="id="+ORIGENS[f["norma"]] or u.fragment!="a"+re.match(r"\d+",f["article"])[0]:
            raise ValueError("Referència normativa incorrecta.")
        if any(c in f["text"] for c in "<>") or not tokens(f["termes"]):
            raise ValueError("Contingut invàlid.")
    return registres

def carrega():
    p=Path(__file__).with_name("fitxes_revisades.json")
    raw=p.read_bytes()
    if len(raw)>1024*1024: raise ValueError("Corpus massa gran.")
    return valida(json.loads(raw,object_pairs_hook=objecte_sense_duplicats))

def empremta(f):
    return hashlib.sha256(json.dumps(f,sort_keys=True,ensure_ascii=False,separators=(",",":")).encode()).hexdigest()

def estat():
    fs=carrega()
    return {"fitxes_revisades":len(fs),"documents_externs_importats":0,
            "motor_generatiu":False,"tipus":"resums propis amb referències normatives",
            "revisions":sorted(set(f["revisio"] for f in fs)),
            "avis":"La revisió documental no certifica vigència ni aplicabilitat jurídica."}

def cerca(pregunta,modul="tots"):
    if not isinstance(pregunta,str) or not 1<=len(pregunta.strip())<=500 or not isinstance(modul,str) or modul not in MODULS|{"tots"}:
        raise ValueError("Consulta incorrecta.")
    base={"motor":"recuperació documental revisada","fitxes":[],"inferencies_llm":0,
          "avis":"Resums propis en català de textos consolidats consultats. No són cites literals, resolucions, assessorament vinculant ni verificació de vigència en directe. Contrasta el text oficial i les modificacions."}
    if peticio_falsificacio(pregunta):
        return dict(base,codi="politica_entrada",resposta="No puc inventar o falsificar informació documental.")
    q=tokens(pregunta)
    matches=[]
    for f in carrega():
        if modul!="tots" and f["modul"]!=modul: continue
        coincidencies=q & tokens(f["termes"])
        if len(coincidencies)>=2:
            matches.append((len(coincidencies),f))
    matches.sort(key=lambda t:(-t[0],t[1]["id"]))
    return dict(base,codi="fitxes" if matches else "sense_fitxes",
                resposta="Fitxes revisades relacionades amb la consulta." if matches else "No disposo d'una fitxa revisada prou relacionada.",
                fitxes=[dict(f,sha256=empremta(f)) for _,f in matches[:3]])

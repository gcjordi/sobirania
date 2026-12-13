"""Expedients portables. Reexecució determinista, sense persistència ni accions externes."""
import re
from . import laboratori,fiscal,demografia,integrat
from .laboratori import claus
from .coneixement import carrega
from .cobertura import carrega_registres
from .registre import carrega_manifest, verifica, digest

MODELS={"plurianual":laboratori.simula,"fiscal":fiscal.simula_fiscal,
        "demografia":demografia.simula_demografia,"integrat":integrat.simula_integrat}
AVIS="Expedient fictici i reproduïble amb els mètodes actuals. No acredita autoria, vigència jurídica ni validesa empírica. Les empremtes no són signatures."

def normalitza_numerics(x):
    # JSON del navegador no distingeix 2.0 de 2.
    if type(x) is float and x.is_integer():return int(x)
    if isinstance(x,dict):return {k:normalitza_numerics(v) for k,v in x.items()}
    if isinstance(x,list):return [normalitza_numerics(v) for v in x]
    return x

def empremta(v):
    if not isinstance(v,str) or not re.fullmatch(r"[a-f0-9]{64}",v):
        raise ValueError("Empremta incorrecta.")
    return v

def ids_preguntes(ids):
    if not isinstance(ids,list) or len(ids)>5 or any(not isinstance(i,str) or not re.fullmatch(r"[a-z0-9-]{1,64}",i) for i in ids) or len(set(ids))!=len(ids):
        raise ValueError("Selecció documental incorrecta.")
    return ids

def documentacio(ids):
    ids_preguntes(ids)
    m=carrega_manifest()
    fs=carrega()
    ps=carrega_registres(fs)
    verifica("fitxes",fs,m);verifica("preguntes",ps,m)
    per_id={p["id"]:p for p in ps}
    if any(i not in per_id for i in ids):raise ValueError("Pregunta no registrada.")
    return {"edicio":m["edicio"],"sha256_manifest":digest(m),
            "preguntes":[{"id":i,"sha256_fitxa":per_id[i]["sha256"],"sha256_pregunta":digest(per_id[i])} for i in sorted(ids)]}

def calcula(models):
    if not isinstance(models,list) or not 1<=len(models)<=4:
        raise ValueError("Selecciona entre un i quatre models.")
    registres=[];resultats={};vistos=set()
    for x in models:
        claus(x,{"id","peticio"})
        id=x["id"]
        if not isinstance(id,str) or id not in MODELS or id in vistos:
            raise ValueError("Model desconegut o repetit.")
        vistos.add(id)
        peticio=normalitza_numerics(x["peticio"])
        r=MODELS[id](peticio)
        if r["dades_oficials"] is not False or r["inferencies_llm"]!=0:
            raise ValueError("Resultat incompatible.")
        registres.append({"id":id,"peticio":peticio,"metode":r["metode"],
                          "sha256_hipotesis":r["sha256_hipotesis"],"sha256_resultat":digest(r)})
        resultats[id]=r
    return sorted(registres,key=lambda x:x["id"]),resultats

def crea(data):
    claus(data,{"models","preguntes"})
    doc=documentacio(data["preguntes"])
    models,resultats=calcula(data["models"])
    e={"esquema":1,"dades_oficials":False,"models":models,"documentacio":doc}
    return {"expedient":dict(e,sha256_expedient=digest(e)),"resultats":resultats,"avis":AVIS}

def verifica_expedient(e):
    claus(e,{"esquema","dades_oficials","models","documentacio","sha256_expedient"})
    if type(e["esquema"]) is not int or e["esquema"]!=1 or e["dades_oficials"] is not False:
        raise ValueError("Esquema no admès.")
    if empremta(e["sha256_expedient"])!=digest({k:v for k,v in e.items() if k!="sha256_expedient"}):
        raise ValueError("Empremta d'expedient inconsistent.")
    d=e["documentacio"];claus(d,{"edicio","sha256_manifest","preguntes"})
    if type(d["edicio"]) is not int or not 1<=d["edicio"]<=1000000:raise ValueError("Edició incorrecta.")
    empremta(d["sha256_manifest"])
    if not isinstance(d["preguntes"],list) or len(d["preguntes"])>5:raise ValueError("Referències incorrectes.")
    ids=[]
    for p in d["preguntes"]:
        claus(p,{"id","sha256_fitxa","sha256_pregunta"})
        ids.append(p["id"]);empremta(p["sha256_fitxa"]);empremta(p["sha256_pregunta"])
    ids_preguntes(ids)
    if ids!=sorted(ids):raise ValueError("Referències desordenades.")
    ms=e["models"]
    if not isinstance(ms,list) or not 1<=len(ms)<=4:raise ValueError("Models incorrectes.")
    for m in ms:
        claus(m,{"id","peticio","metode","sha256_hipotesis","sha256_resultat"})
        empremta(m["sha256_hipotesis"]);empremta(m["sha256_resultat"])
        if not isinstance(m["metode"],str) or not 1<=len(m["metode"])<=80:raise ValueError("Mètode incorrecte.")
    actuals,resultats=calcula([{"id":m["id"],"peticio":m["peticio"]} for m in ms])
    if [m["id"] for m in ms]!=[m["id"] for m in actuals]:raise ValueError("Models desordenats.")
    comparacio=[]
    for abans,ara in zip(ms,actuals):
        ok=(abans==ara)
        comparacio.append({"id":ara["id"],"coincident":ok,"metode_actual":ara["metode"]})
    m=carrega_manifest()
    if d["edicio"]!=m["edicio"] or d["sha256_manifest"]!=digest(m):
        estat_doc="edicio_diferent"
        # No atribuir verificació de l'edició històrica a l'edició actual.
    else:
        estat_doc="coincident" if d==documentacio(ids) else "referencies_discrepants"
    return {"empremta_interna":True,"models":comparacio,
            "resultats_reproduits":all(x["coincident"] for x in comparacio),
            "documentacio":estat_doc,"resultats":resultats,"avis":AVIS}

"""Controls de frontera HTTP i de llengua. No és una certificació de seguretat."""
import json
import os
import re
import threading
import unicodedata
from .generatiu import catala, objecte_sense_duplicats

MAX_COS=8192
MAX_PROFUNDITAT=12
MAX_NODES=1024
LOCK_LLENGUA=threading.BoundedSemaphore(1)
DOCUMENTALS={
    "/api/coneixement/cerca":({"pregunta"},{"modul"}),
    "/api/consulta":({"modul","pregunta"},set()),
    "/api/genera":({"modul","pregunta"},set()),
    "/api/agents/consulta":({"pregunta"},{"agent"}),
    "/api/coordinador/pla":({"pregunta"},{"agents"}),
    "/api/coordinador/consulta":({"pregunta"},{"agents"}),
}

def estricte():
    return os.environ.get("SOBIRANIA_CATALA_ESTRICTE")=="1"

def _constant(v):
    raise ValueError("Constant JSON no finita.")

def _estructura(obj):
    pendent=[(obj,0)]
    n=0
    while pendent:
        v,d=pendent.pop()
        n+=1
        if n>MAX_NODES or d>MAX_PROFUNDITAT:
            raise ValueError("Estructura JSON massa complexa.")
        if isinstance(v,dict):
            pendent.extend((x,d+1) for x in v.values())
        elif isinstance(v,list):
            pendent.extend((x,d+1) for x in v)
        elif isinstance(v,str):
            if any(unicodedata.category(c) in ("Cs","Cf") or (unicodedata.category(c)=="Cc" and c not in "\t\n\r") for c in v):
                raise ValueError("Caràcter de control no admès.")
        elif type(v) is float:
            import math
            if not math.isfinite(v):
                raise ValueError("Nombre no finit.")

def decodifica(raw):
    if not isinstance(raw,bytes) or not 1<=len(raw)<=MAX_COS:
        raise ValueError("Mida no admesa.")
    try:
        x=json.loads(raw.decode("utf-8"),object_pairs_hook=objecte_sense_duplicats,parse_constant=_constant)
    except RecursionError as e:
        raise ValueError("Estructura JSON massa profunda.") from e
    if not isinstance(x,dict):
        raise ValueError("Cal un objecte JSON.")
    _estructura(x)
    return x

def mida_cos(headers):
    """Només Content-Length inequívoc; no es suporta Transfer-Encoding."""
    if headers.get_all("Transfer-Encoding") or headers.get_all("Expect"):
        raise ValueError("Mecanisme de transport no admès.")
    vals=headers.get_all("Content-Length",[])
    if len(vals)!=1 or not re.fullmatch(r"[0-9]{1,10}",vals[0].strip()):
        raise ValueError("Longitud incorrecta o ambigua.")
    return int(vals[0])

def valida_contracte(path,data):
    if path in DOCUMENTALS:
        obligatoris,opcionals=DOCUMENTALS[path]
        if not obligatoris<=set(data)<=obligatoris|opcionals:
            raise ValueError("Camps de consulta incorrectes.")
        p=data["pregunta"]
        if not isinstance(p,str) or not 1<=len(p.strip())<=500:
            raise ValueError("Consulta incorrecta.")
        if "modul" in data and not isinstance(data["modul"],str):
            raise ValueError("Mòdul incorrecte.")
    elif path=="/api/pressupost" and set(data)!={"pib","ingressos","despeses"}:
        raise ValueError("Camps de pressupost incorrectes.")

def control_llengua(path,data):
    """L'API generativa conserva el seu propi detector, també en mode no estricte."""
    if not estricte() or path not in DOCUMENTALS or path=="/api/genera":
        return None
    if not LOCK_LLENGUA.acquire(blocking=False):
        return 503,{"codi":"ocupat_llengua","error":"El detector de llengua està ocupat."}
    try:
        if not catala(data["pregunta"]):
            return 422,{"codi":"llengua_entrada","error":"Escriu una consulta prou explícita i íntegrament en català (almenys quatre paraules)."}
    except Exception:
        return 503,{"codi":"detector_no_disponible","error":"No s'ha pogut verificar la llengua. No s'ha executat la consulta."}
    finally:
        LOCK_LLENGUA.release()
    return None

def estat_guardian():
    return {"catala_estricte_configurat":estricte(),"detector":"Lingua, probabilístic i amb abstenció",
            "cos_maxim_bytes":MAX_COS,"profunditat_maxima_json":MAX_PROFUNDITAT,
            "nodes_maxims_json":MAX_NODES,"accions_externes":False}

class Limitador:
    """Cubell de fitxes global, sense identificar ni desar usuaris."""
    def __init__(self,ritme=4,capacitat=32,rellotge=None):
        import time
        self.rellotge=rellotge or time.monotonic
        self.ritme=ritme
        self.capacitat=capacitat
        self.fitxes=capacitat
        self.darrer=self.rellotge()
        self.lock=threading.Lock()
    def admet(self):
        with self.lock:
            ara=self.rellotge()
            self.fitxes=min(self.capacitat,self.fitxes+max(0,ara-self.darrer)*self.ritme)
            self.darrer=ara
            if self.fitxes<1:
                return False
            self.fitxes-=1
            return True

def emmarcat_pilot():
    """Excepció exacta per als dos Spaces autoritzats; no permet altres orígens."""
    return os.environ.get("SPACE_ID") in {"gcjordi/SobiranIA-PILOT","gcjordi/SobiranIA"}

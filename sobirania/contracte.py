"""Catàleg de descoberta: no és OpenAPI ni una autorització d'accés."""
import hashlib
import json
from pathlib import Path
from . import __version__
from .guardian import MAX_COS, MAX_PROFUNDITAT, MAX_NODES, estricte
from .generatiu import habilitat

_RAW=Path(__file__).with_name("contracte.json").read_bytes()
_CAT=json.loads(_RAW)
RUTES_POST=frozenset(o["ruta"] for o in _CAT["operacions"] if o["metode"]=="POST")
RUTES_GET=frozenset(o["ruta"] for o in _CAT["operacions"] if o["metode"]=="GET")

def contracte():
    return {"contracte":json.loads(_RAW),"sha256_contracte":hashlib.sha256(_RAW).hexdigest(),
            "versio_aplicacio":__version__,"perfil":{"catala_estricte":estricte(),
            "generatiu_configurat":habilitat(),"accions_externes":False,
            "autoritat_administrativa":False},
            "limits":{"cos_maxim_bytes":MAX_COS,"profunditat_json":MAX_PROFUNDITAT,
            "nodes_json":MAX_NODES,"pregunta_maxim_caracters":500},
            "avis":"Contracte experimental de descoberta; només camps de primer nivell. No substitueix els validadors, no garanteix compatibilitat futura ni autoritza exposició pública."}

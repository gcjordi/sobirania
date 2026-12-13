"""Catàleg previ a la ingestió. No accedeix a la xarxa ni indexa contingut extern."""
import json,re
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit
from .core import MODULS

CAMPS={"id","modul","titol","organisme","url","condicions","tipus","versio","nota","idioma","revisio","estat","drets","ingestat"}
HOSTS={"www.idescat.cat","portaljuridic.gencat.cat","dogc.gencat.cat","tramits.gencat.cat","canalempresa.gencat.cat","www.icgc.cat","analisi.transparenciacatalunya.cat","administraciodigital.gencat.cat"}

def valida_cataleg(registres):
    if not isinstance(registres,list):
        raise ValueError("Catàleg invàlid.")
    ids=set()
    for f in registres:
        if not isinstance(f,dict) or set(f)!=CAMPS:
            raise ValueError("Metadades incompletes.")
        if any(not isinstance(f[k],str) or not f[k].strip() for k in CAMPS-{"ingestat"}):
            raise ValueError("Metadades incorrectes.")
        if not re.fullmatch(r"[a-z0-9-]{1,64}",f["id"]) or f["id"] in ids:
            raise ValueError("Identificador invàlid o duplicat.")
        ids.add(f["id"])
        if f["modul"] not in MODULS or f["modul"]=="laboratori" or f["idioma"]!="ca":
            raise ValueError("Àmbit o idioma no admès.")
        date.fromisoformat(f["revisio"])
        if f["estat"]!="referencia" or f["ingestat"] is not False or f["drets"]!="pendent de revisió específica":
            raise ValueError("El catàleg inicial no admet contingut ingerit.")
        for k in ("url","condicions"):
            u=urlsplit(f[k])
            if u.scheme!="https" or u.hostname not in HOSTS or u.username or u.password or u.port is not None:
                raise ValueError("Origen no admès.")
    return registres

def cataleg():
    p=Path(__file__).with_name("corpus_fonts.json")
    return valida_cataleg(json.loads(p.read_text(encoding="utf-8")))

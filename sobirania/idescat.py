"""Connector experimental de només lectura: indicadors agregats de l'Idescat.

No forma part del motor de consultes ni publica els continguts descarregats.
"""
import argparse
import hashlib
import json
import os
import re
import tempfile
from datetime import datetime, timezone, timedelta
from decimal import Decimal, InvalidOperation
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import Request, build_opener, ProxyHandler, HTTPRedirectHandler
from xml.etree import ElementTree as ET

URL="https://api.idescat.cat/indicadors/v1/dades.xml?p=i/0005,0701&lang=ca"
CONDICIONS="https://www.idescat.cat/dev/api/#condicions"
AVIS_LEGAL="https://www.idescat.cat/institut/web/"
IDS={"0005","0701"}
MAX_BYTES=262144
DC="{http://purl.org/dc/elements/1.1/}date"
CACHE=timedelta(hours=24)

class SenseRedireccions(HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs):
        return None

def data_iso(text):
    d=datetime.fromisoformat(text.replace("Z","+00:00"))
    if d.tzinfo is None:
        raise ValueError("Data sense zona horària.")
    return d

def text_obligatori(node,tag):
    elements=node.findall(tag)
    if len(elements)!=1 or len(elements[0]) or not (elements[0].text or "").strip():
        raise ValueError("Metadada absent o ambigua: "+tag)
    return elements[0].text

def valida_xml(raw):
    if not isinstance(raw,bytes) or not 1<=len(raw)<=MAX_BYTES:
        raise ValueError("Mida no admesa.")
    # Només UTF-8. Rebutja DTD i entitats abans de parsejar.
    text=raw.decode("utf-8-sig")
    if "\x00" in text or re.search(r"<!\s*(?:DOCTYPE|ENTITY)\b",text,re.I):
        raise ValueError("XML no admès.")
    arrel=ET.fromstring(text)
    if arrel.tag!="indicadors" or arrel.get("lang")!="ca" or arrel.get("o")!="dades" or arrel.get("version")!="1.00":
        raise ValueError("Contracte de l'API inesperat.")
    if arrel.get("n")!="2":
        raise ValueError("Resposta parcial.")
    if any(n.get("lang","ca")!="ca" for n in arrel.iter()):
        raise ValueError("Idioma explícit no admès.")
    nodes=arrel.findall("i")
    if len(nodes)!=2 or {n.get("id") for n in nodes}!=IDS:
        raise ValueError("Identificadors inesperats.")
    resultats=[]
    for n in nodes:
        if n.get("error") is not None:
            raise ValueError("Indicador no disponible.")
        for k in ("c","d","r","s","v","l",DC):
            text_obligatori(n,k)
        valor=text_obligatori(n,"v")
        # No convertir ni modificar el valor original. Només verificar-ne el format.
        if not re.fullmatch(r"-?\d+(?:\.\d+)?",valor):
            raise ValueError("Valor no numèric o absent.")
        try:
            if not Decimal(valor).is_finite(): raise ValueError("Valor no finit.")
        except InvalidOperation as e:
            raise ValueError("Valor invàlid.") from e
        unitats=n.findall("u")
        if len(unitats)!=1 or len(unitats[0]):
            raise ValueError("Unitat absent o ambigua.")
        if not re.match(r"^\d{4}(?:-|,|$)",text_obligatori(n,"r")):
            raise ValueError("Període invàlid.")
        actualitzacio=text_obligatori(n,DC)
        data_iso(actualitzacio)
        enllac=text_obligatori(n,"l")
        u=urlsplit(enllac)
        if u.scheme!="https" or u.hostname not in {"www.idescat.cat","idescat.cat"} or u.username or u.password or u.port is not None:
            raise ValueError("Enllaç original no admès.")
        # El manifest només registra metadades de control; no exposa valors.
        resultats.append({"id":n.get("id"),"actualitzacio_font":actualitzacio})
    return sorted(resultats,key=lambda x:x["id"])

def descarrega():
    req=Request(URL,headers={"Accept":"application/xml, text/xml","Accept-Encoding":"identity","User-Agent":"SobiranIA/0.3.0 (prova documental limitada)"})
    with build_opener(ProxyHandler({}),SenseRedireccions()).open(req,timeout=20) as r:
        if r.status!=200 or r.geturl()!=URL:
            raise ValueError("Origen de la resposta inesperat.")
        if r.headers.get_content_type() not in ("application/xml","text/xml"):
            raise ValueError("Tipus de contingut inesperat.")
        if r.headers.get("Content-Encoding","identity").lower()!="identity":
            raise ValueError("Codificació no admesa.")
        return r.read(MAX_BYTES+1)

def manifest(raw,ara):
    registres=valida_xml(raw)
    return {"font":"Idescat","url":URL,"condicions":CONDICIONS,"avis_legal":AVIS_LEGAL,
            "versio_api":"1.00","idioma_declarat":"ca","recuperat_utc":ara.isoformat(),
            "sha256":hashlib.sha256(raw).hexdigest(),"bytes":len(raw),"indicadors":registres,
            "estat":"quarantena documental; no indexat ni autoritzat per a publicació",
            "afiliacio":"Cap vinculació institucional amb l'Idescat."}

def verifica_directori(dest):
    raw=(dest/"original.xml").read_bytes()
    m=json.loads((dest/"manifest.json").read_text(encoding="utf-8"))
    d=data_iso(m["recuperat_utc"])
    if m!=manifest(raw,d):
        raise ValueError("Manifest o contingut no coherent.")
    return m

def captura(dest,*,obte=descarrega,ara=None):
    ara=ara or datetime.now(timezone.utc)
    dest=Path(dest)
    if dest.exists():
        m=verifica_directori(dest)
        edat=ara-data_iso(m["recuperat_utc"])
        if timedelta(0)<=edat<CACHE:
            return m
        # No substituir ni esborrar instantànies prèvies.
        raise ValueError("Instantània anterior: tria un directori nou.")
    raw=obte()
    m=manifest(raw,ara)
    dest.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
        provisional=Path(tmp)/"instantania"
        provisional.mkdir()
        (provisional/"original.xml").write_bytes(raw)
        (provisional/"manifest.json").write_text(json.dumps(m,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        if dest.exists():
            raise ValueError("El destí ja existeix.")
        os.rename(provisional,dest)
    return verifica_directori(dest)

def main():
    parser=argparse.ArgumentParser(description="Captura experimental d'indicadors agregats")
    parser.add_argument("--dest",required=True,type=Path)
    parser.add_argument("--accepto-condicions",action="store_true")
    parser.add_argument("--verifica",action="store_true")
    args=parser.parse_args()
    if args.verifica:
        m=verifica_directori(args.dest)
    else:
        if not args.accepto_condicions:
            parser.error("Cal revisar i acceptar les condicions d'ús abans de descarregar.")
        m=captura(args.dest)
    print(json.dumps(m,ensure_ascii=False,indent=2))

if __name__=="__main__":
    main()

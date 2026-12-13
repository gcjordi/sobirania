"""Captura local acotada de metadades BOE. Mai publica ni actualitza les fitxes."""
import argparse
import hashlib
import json
import re
import sqlite3
from datetime import datetime, timezone, timedelta
from pathlib import Path
from urllib.request import Request, build_opener, ProxyHandler, HTTPRedirectHandler
from urllib.error import HTTPError, URLError
from xml.etree import ElementTree as ET
from .coneixement import ORIGENS, carrega

MAX_BYTES=131072
MAX_CAPTURES=200
INTERVAL=timedelta(hours=24)
BASE="https://www.boe.es/datosabiertos/api/legislacion-consolidada/id/"
CONDICIONS="https://www.boe.es/informacion/aviso_legal/index.php"
FONT="Agencia Estatal Boletín Oficial del Estado"

class SenseRedireccio(HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs):return None

def url_font(id):
    if id not in ORIGENS.values():raise ValueError("Norma no catalogada.")
    return BASE+id+"/metadatos"

def descarrega(id):
    url=url_font(id)
    op=build_opener(ProxyHandler({}),SenseRedireccio())
    with op.open(Request(url,headers={"Accept":"application/xml","Accept-Encoding":"identity","User-Agent":"SobiranIA/0.6.4 (laboratori documental)"}),timeout=15) as r:
        if r.status!=200 or r.geturl()!=url or r.headers.get_content_type() not in ("application/xml","text/xml") or r.headers.get("Content-Encoding","identity").lower()!="identity":
            raise ValueError("Resposta de font no admesa.")
        return r.read(MAX_BYTES+1)

def metadades(raw,id):
    url_font(id)
    if not isinstance(raw,bytes) or not 1<=len(raw)<=MAX_BYTES:raise ValueError("Mida no admesa.")
    text=raw.decode("utf-8")
    if "<!DOCTYPE" in text.upper() or "<!ENTITY" in text.upper() or "\x00" in text:
        raise ValueError("XML no admès.")
    arrel=ET.fromstring(text)
    if arrel.tag!="response" or len(arrel.findall("status"))!=1 or len(arrel.findall("data"))!=1 or arrel.findtext("status/code")!="200":
        raise ValueError("Embolcall de l'API inesperat.")
    data=arrel.find("data")
    nodes=data.findall("metadatos")
    if len(nodes)>1:raise ValueError("Metadades ambigües.")
    node=nodes[0] if nodes else data
    def camp(n):
        xs=node.findall(n)
        if len(xs)!=1 or len(xs[0]) or not xs[0].text:raise ValueError("Metadada absent o ambigua.")
        return xs[0].text.strip()
    if camp("identificador")!=id:raise ValueError("Identificador de font inconsistent.")
    actualitzacio=camp("fecha_actualizacion")
    # Format UTC documentat a API consolidada 2.2.1, no confondre amb publicació.
    if not re.fullmatch(r"[0-9]{8}T[0-9]{6}Z",actualitzacio):
        raise ValueError("Data d'actualització inesperada.")
    datetime.strptime(actualitzacio,"%Y%m%dT%H%M%SZ")
    estat=camp("estado_consolidacion").casefold()
    if estat not in ("finalizado","desactualizado"):raise ValueError("Estat de consolidació inesperat.")
    senyals={}
    for k in ("estatus_derogacion","estatus_anulacion","vigencia_agotada"):
        v=camp(k)
        if v not in ("S","N"):raise ValueError("Indicador d'estat jurídic inesperat.")
        senyals[k]=v
    return {"identificador":id,"data_actualitzacio_original":actualitzacio,
            "estat_consolidacio_original":estat,"senyals_font":senyals}

def obre(path):
    c=sqlite3.connect(path,timeout=5,isolation_level=None)
    c.execute("PRAGMA foreign_keys=ON")
    c.executescript("""
    CREATE TABLE IF NOT EXISTS intents(id TEXT PRIMARY KEY, instant TEXT NOT NULL);
    CREATE TABLE IF NOT EXISTS captures(
        id TEXT NOT NULL, sha256 TEXT NOT NULL, instant TEXT NOT NULL,
        url TEXT NOT NULL, original BLOB NOT NULL, metadades TEXT NOT NULL,
        PRIMARY KEY(id,sha256));
    """)
    return c

def reserva(c,id,ara):
    c.execute("BEGIN IMMEDIATE")
    try:
        fila=c.execute("SELECT instant FROM intents WHERE id=?",(id,)).fetchone()
        if fila and ara-datetime.fromisoformat(fila[0])<INTERVAL:
            c.rollback();return False
        if c.execute("SELECT count(*) FROM captures").fetchone()[0]>=MAX_CAPTURES:
            c.rollback();return False
        c.execute("INSERT INTO intents VALUES(?,?) ON CONFLICT(id) DO UPDATE SET instant=excluded.instant",(id,ara.isoformat()))
        c.commit();return True
    except BaseException:c.rollback();raise

def incorpora(c,id,raw,ara):
    m=metadades(raw,id)
    h=hashlib.sha256(raw).hexdigest()
    c.execute("BEGIN IMMEDIATE")
    try:
        if c.execute("SELECT 1 FROM captures WHERE id=? AND sha256=?",(id,h)).fetchone():
            c.rollback();return "duplicada"
        if c.execute("SELECT count(*) FROM captures").fetchone()[0]>=MAX_CAPTURES:raise ValueError("Límit de captures.")
        c.execute("INSERT INTO captures VALUES(?,?,?,?,?,?)",(id,h,ara.isoformat(),url_font(id),raw,json.dumps(m,ensure_ascii=False,sort_keys=True)))
        c.commit();return "quarantena"
    except BaseException:c.rollback();raise

def inventari(c):
    # No exposa originals ni textos legals. Qualsevol canvi o primera captura obliga a revisar.
    fitxes=carrega()
    res=[]
    rows=c.execute("SELECT id,sha256,instant,url,original,metadades FROM captures ORDER BY id,instant,sha256 LIMIT ?",(MAX_CAPTURES+1,)).fetchall()
    if len(rows)>MAX_CAPTURES:raise ValueError("Límit de captures.")
    for id,h,t,u,raw,m in rows:
        if hashlib.sha256(raw).hexdigest()!=h or u!=url_font(id) or metadades(raw,id)!=json.loads(m):
            raise ValueError("Captura no verificable.")
        res.append({"norma":id,"sha256":h,"recuperat_utc":t,"url":u,**json.loads(m),
                    "fitxes_a_revisar":[f["id"] for f in fitxes if ORIGENS[f["norma"]]==id],
                    "estat":"quarantena","publicada":False})
    return {"font":FONT,"condicions":CONDICIONS,"caracter":"Consolidació informativa, no text oficial.",
            "captures":res,"publicacio":False,"avis":"Cap captura acredita vigència ni modifica el corpus."}

def actualitza(c,id,*,obte=descarrega,ara=None):
    url_font(id)
    ara=ara or datetime.now(timezone.utc)
    if ara.utcoffset()!=timedelta(0):raise ValueError("Cal una data UTC.")
    if not reserva(c,id,ara):return {"norma":id,"resultat":"interval_o_limit"}
    try:raw=obte(id)
    except HTTPError as e:
        return {"norma":id,"resultat":"error_captura","fase":"http","estat_http":e.code}
    except (OSError,URLError):
        return {"norma":id,"resultat":"error_captura","fase":"connexio"}
    except (ValueError,TypeError):
        return {"norma":id,"resultat":"error_captura","fase":"contracte_transport"}
    try:return {"norma":id,"resultat":incorpora(c,id,raw,ara)}
    except ET.ParseError:
        return {"norma":id,"resultat":"error_captura","fase":"xml"}
    except (ValueError,TypeError,RecursionError):
        return {"norma":id,"resultat":"error_captura","fase":"validacio"}
    except (OSError,sqlite3.Error):
        return {"norma":id,"resultat":"error_captura","fase":"magatzem"}

def main():
    p=argparse.ArgumentParser(description="Quarantena documental local")
    p.add_argument("--db",required=True,type=Path)
    p.add_argument("--actualitza",choices=sorted(ORIGENS.values()))
    p.add_argument("--accepto-condicions",action="store_true")
    a=p.parse_args()
    if a.actualitza and not a.accepto_condicions:p.error("Cal revisar les condicions de reutilització.")
    a.db.parent.mkdir(parents=True,exist_ok=True)
    c=obre(a.db)
    try:
        r=actualitza(c,a.actualitza) if a.actualitza else inventari(c)
        print(json.dumps(r,ensure_ascii=False,indent=2))
        if a.actualitza and r["resultat"] not in ("quarantena","duplicada"):raise SystemExit(1)
    finally:c.close()

if __name__=="__main__":main()

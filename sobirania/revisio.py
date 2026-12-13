"""Cua de revisió editorial local. No modifica ni aprova el corpus."""
import argparse
import json
import sqlite3
from datetime import datetime, timezone, timedelta
from pathlib import Path
from .coneixement import ORIGENS, carrega
from .cobertura import carrega_registres
from .registre import carrega_manifest, verifica, digest, IntegritatError
from .ingestio import inventari

INTERVAL=timedelta(hours=24)
PRIORITATS={"alta":0,"mitjana":1,"ordinaria":2}

def utc(text):
    d=datetime.fromisoformat(text)
    if d.utcoffset()!=timedelta(0):
        raise ValueError("Instant de captura no UTC.")
    return d

def informe(c=None,*,ara=None):
    ara=ara or datetime.now(timezone.utc)
    if ara.utcoffset()!=timedelta(0):raise ValueError("Cal una data UTC.")
    m=carrega_manifest()
    fs=carrega()
    ps=carrega_registres(fs)
    verifica("fitxes",fs,m)
    verifica("preguntes",ps,m)
    captures=inventari(c)["captures"] if c is not None else []
    per_norma={n:[] for n in ORIGENS.values()}
    for cap in captures:
        t=utc(cap["recuperat_utc"])
        if t>ara:raise ValueError("Captura futura.")
        actualitzacio=datetime.strptime(cap["data_actualitzacio_original"],"%Y%m%dT%H%M%SZ").replace(tzinfo=timezone.utc)
        if actualitzacio>t:raise ValueError("Actualització posterior a la captura.")
        per_norma[cap["norma"]].append((t,actualitzacio,cap))
    cua=[]
    for norma,id in sorted(ORIGENS.items()):
        fitxes=[f for f in fs if f["norma"]==norma]
        if not fitxes:continue
        regs=sorted(per_norma[id],key=lambda x:x[0],reverse=True)
        for f in fitxes:
            motius=[]
            prioritat="ordinaria"
            referencia=None
            if not regs:
                motius.append("sense_captura_verificada")
                prioritat="mitjana"
            else:
                t,d,cap=regs[0]
                # Si el mateix instant té dues respostes diferents, no triar arbitràriament.
                if len({x[2]["sha256"] for x in regs if x[0]==t})!=1:
                    motius.append("captures_ambigues")
                    prioritat="alta"
                else:
                    referencia={k:cap[k] for k in ("sha256","recuperat_utc","url","data_actualitzacio_original","estat_consolidacio_original","senyals_font")}
                    if any(v=="S" for v in cap["senyals_font"].values()):
                        motius.append("senyal_juridic_font")
                        prioritat="alta"
                    if cap["estat_consolidacio_original"]=="desactualizado":
                        motius.append("consolidacio_desactualitzada")
                        prioritat="alta"
                    revisio=datetime.fromisoformat(f["revisio"]).date()
                    if d.date()>revisio:
                        motius.append("actualitzacio_posterior_a_revisio")
                        prioritat="alta"
                    elif d.date()==revisio:
                        motius.append("ordre_intradia_no_acreditable")
                        if prioritat!="alta":prioritat="mitjana"
                    if any(x[1]>d for x in regs[1:]):
                        motius.append("data_font_retrocedeix")
                        prioritat="alta"
                    if ara-t>=INTERVAL:
                        motius.append("captura_antiga")
                        if prioritat!="alta":prioritat="mitjana"
                    if len(regs)==1:
                        motius.append("primera_observacio")
                        if prioritat!="alta":prioritat="mitjana"
                    elif any(x[2]["sha256"]!=cap["sha256"] for x in regs[1:]):
                        motius.append("bytes_diferents_en_historial")
                        if prioritat!="alta":prioritat="mitjana"
                    if not motius:motius.append("sense_senyal_addicional")
            cua.append({"fitxa":f["id"],"norma":norma,"article":f["article"],"url":f["url"],
                        "data_revisio":f["revisio"],"sha256_fitxa":digest(f),
                        "preguntes_afectades":sorted(p["id"] for p in ps if p["fitxa"]==f["id"]),
                        "prioritat":prioritat,"motius":motius,"captura":referencia,
                        "estat":"pendent_revisio_humana","publicada_nova_versio":False})
    cua.sort(key=lambda r:(PRIORITATS[r["prioritat"]],r["fitxa"]))
    return {"edicio":m["edicio"],"sha256_manifest":digest(m),"instant_utc":ara.isoformat(),
            "captures_verificades":len(captures),
            "recompte":{p:sum(r["prioritat"]==p for r in cua) for p in PRIORITATS},
            "fitxes":cua,"publicacio":False,
            "avis":"Priorització editorial, no determinació de vigència. Sense captura no es coneix l'estat de la font. Canvis de bytes o dates no proven modificació jurídica. No s'altera el corpus."}

def main():
    p=argparse.ArgumentParser(description="Informe local de revisió documental")
    p.add_argument("--db",type=Path,help="Base de quarantena existent, només lectura")
    p.add_argument("--sortida",type=Path,help="Fitxer JSON nou, opcional")
    a=p.parse_args()
    c=None
    try:
        if a.db is not None:
            if not a.db.is_file() or a.db.is_symlink():raise ValueError("Base existent no admesa.")
            c=sqlite3.connect(a.db.resolve().as_uri()+"?mode=ro",uri=True,timeout=5)
        r=informe(c)
        if a.sortida:
            with a.sortida.open("x",encoding="utf-8") as f:
                json.dump(r,f,ensure_ascii=False,indent=2);f.write("\n")
        print(json.dumps(r,ensure_ascii=False,indent=2))
    except (OSError,ValueError,TypeError,sqlite3.Error,IntegritatError,RecursionError) as e:
        p.exit(1,f"Informe no verificable ({type(e).__name__}).\n")
    finally:
        if c is not None:c.close()

if __name__=="__main__":main()

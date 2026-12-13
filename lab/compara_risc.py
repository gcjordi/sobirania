"""Comparació de troballes d'escaneig; no és una acceptació de riscos."""
import json
import sys
from pathlib import Path

def index(informe):
    rows=informe["altes_i_critiques"]
    totals=informe["troballes_per_severitat"]
    if not isinstance(rows,list) or any(type(totals[k]) is not int or totals[k]<0 for k in ("HIGH","CRITICAL")):
        raise ValueError("Informe inconsistent.")
    r={}
    for x in rows:
        k=tuple(x[v] for v in ("id","paquet","classe","objectiu"))
        if any(not isinstance(v,str) or not v for v in k) or k in r:
            raise ValueError("Identificació absent o duplicada.")
        if x["severitat"] not in ("HIGH","CRITICAL") or not isinstance(x["instal·lada"],str):
            raise ValueError("Troballa incorrecta.")
        if x["corregida"] is not None and (not isinstance(x["corregida"],str) or not x["corregida"]):
            raise ValueError("Versió corregida incorrecta.")
        r[k]=x
    for s in ("HIGH","CRITICAL"):
        if sum(x["severitat"]==s for x in rows)!=totals[s]:
            raise ValueError("Recompte de severitat inconsistent.")
    return r

def compara(base,actual):
    if base.get("esquema")!=1 or base.get("estat")!="risc_no_acceptat":
        raise ValueError("Referència no admesa.")
    a,b=index(base),index(actual)
    afegides=[b[k] for k in sorted(b.keys()-a.keys())]
    absents=[a[k] for k in sorted(a.keys()-b.keys())]
    comunes=sorted(a.keys()&b.keys())
    canvis=[{"abans":a[k],"ara":b[k]} for k in comunes if a[k]!=b[k]]
    return {"execucio_referencia":base["execucio"],"commit_referencia":base["commit"],
            "afegides":afegides,"no_observades_com_altes_critiques":absents,
            "canvis":canvis,"correccio_indicada_actual":[x for x in b.values() if x["corregida"]],
            "total_actual":len(b),"cve_uniques_actuals":len({k[0] for k in b}),
            "porta_altes_critiques":not b,"risc_acceptat":False,
            "avis":"Comparació de troballes observades, no de risc explotable. Un canvi de distribució, objectiu o base de dades pot alterar el resultat. No observar una troballa no acredita una correcció."}

def main():
    d=Path(sys.argv[1])
    base=json.loads(Path(__file__).with_name("risc_residual.json").read_text(encoding="utf-8"))
    actual=json.loads((d/"resum.json").read_text(encoding="utf-8"))
    out=compara(base,actual)
    (d/"comparacio-risc.json").write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({k:len(v) if isinstance(v,list) else v for k,v in out.items()},ensure_ascii=False))
    return 0 if out["porta_altes_critiques"] else 1

if __name__=="__main__":
    raise SystemExit(main())

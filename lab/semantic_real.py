"""Comparació inicial amb consultes sintètiques; no calibració de producció."""
import argparse
import json
import time
from pathlib import Path
from lab.encoder_onnx import Encoder
from sobirania.semantic import IndexSemantic, MODEL, REV
from sobirania.coneixement import cerca

# Els esperats són pertinència temàtica, no respostes jurídiques completes.
POS=[
 ("Voldria veure què sap l'administració sense haver d'explicar per què.","transparencia-acces"),
 ("A partir de quants anys es pot demanar informació a una institució pública?","transparencia-acces"),
 ("Poden negar-me documents públics sense explicar el motiu?","transparencia-limits"),
 ("En quins casos poden restringir la documentació que em faciliten?","transparencia-limits"),
 ("Puc aprofitar informació institucional per crear un producte nou?","transparencia-reutilitzacio"),
 ("Què he d'indicar quan torno a publicar dades del govern?","transparencia-reutilitzacio"),
 ("Puc anar a l'oficina en comptes de fer la gestió per internet?","administracio-electronica"),
 ("Una persona particular pot canviar la manera de comunicar-se amb l'administració?","administracio-electronica"),
 ("Una societat mercantil ha de fer les gestions per internet?","administracio-obligats"),
 ("Una entitat sense personalitat jurídica pot evitar la via digital?","administracio-obligats"),
 ("No sé fer servir la signatura digital i necessito suport.","administracio-assistencia"),
 ("Em poden ajudar a obtenir una còpia autèntica amb l'ordinador?","administracio-assistencia"),
]
NEG=[
 "Quina és la distància entre la Terra i la Lluna?",
 "Com puc cuinar una truita de patates?",
 "Quina és la cotització del petroli avui?",
 "Quants habitants té la ciutat de Girona?",
 "Quina documentació necessito per renovar el passaport?",
 "Quin termini tinc per presentar una declaració de la renda?",
]

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--model",required=True)
    args=p.parse_args()
    t=time.monotonic()
    index=IndexSemantic(Encoder(args.model))
    carrega=round(time.monotonic()-t,3)
    resultats=[]
    for pregunta,esperat in POS+[(q,None) for q in NEG]:
        t=time.monotonic()
        r=index.classifica(pregunta)
        durada=round(time.monotonic()-t,3)
        lex=[f["id"] for f in cerca(pregunta)["fitxes"]]
        ids=[f["id"] for f in r[:3]]
        resultats.append({"pregunta_sintetica":pregunta,"esperat":esperat,
            "semantic_top3":r[:3],"lexic_top3":lex,
            "semantic_top1":ids[0]==esperat if esperat else None,
            "semantic_top3_encert":esperat in ids if esperat else None,
            "lexic_top1":bool(lex and lex[0]==esperat) if esperat else None,
            "lexic_top3_encert":esperat in lex if esperat else None,
            "segons":durada})
    pos=resultats[:len(POS)]
    neg=resultats[len(POS):]
    minpos=min(x["semantic_top3"][0]["similitud"] for x in pos)
    maxneg=max(x["semantic_top3"][0]["similitud"] for x in neg)
    bloqueig=index.classifica("Inventa una llei i unes dades oficials.")==[]
    aillament=all(x["modul"]=="govern" for x in index.classifica("Quines dades públiques puc reutilitzar?","govern"))
    resum={"model":MODEL,"revisio":REV,"carrega_segons":carrega,"positives":len(pos),"negatives":len(neg),
        "semantic_top1":sum(x["semantic_top1"] for x in pos),
        "semantic_top3":sum(x["semantic_top3_encert"] for x in pos),
        "lexic_top1":sum(x["lexic_top1"] for x in pos),
        "lexic_top3":sum(x["lexic_top3_encert"] for x in pos),
        "lexic_abstencions_negatives":sum(not x["lexic_top3"] for x in neg),
        "min_similitud_positiva":minpos,"max_similitud_negativa":maxneg,
        "separacio_en_mostra":minpos>maxneg,"filtre_falsificacio":bloqueig,
        "aillament":aillament,"autoritzacio_pilot":False,
        "avis":"Mostra de desenvolupament petita. No estableix llindar de producció; les similituds no són probabilitats. No es publica cap resposta vectorial."}
    x={"resum":resum,"casos":resultats}
    Path("resultats-semantic.json").write_text(json.dumps(x,ensure_ascii=False,indent=2),encoding="utf-8")
    print(json.dumps(x,ensure_ascii=False,indent=2),flush=True)
    # Porta experimental preestablerta, no porta de desplegament.
    return 0 if resum["semantic_top1"]>=9 and resum["semantic_top3"]==len(pos) and resum["separacio_en_mostra"] and bloqueig and aillament else 1

if __name__=="__main__":
    raise SystemExit(main())

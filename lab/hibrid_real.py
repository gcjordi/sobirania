"""Segona mostra exploratòria sintètica, diferent de la primera. No és independent."""
import argparse
import json
from pathlib import Path
from lab.encoder_onnx import Encoder
from lab.semantic_real import POS,NEG
from sobirania.semantic import IndexSemantic
from sobirania.hibrid import corroboracio

NOVES=[
 ("És imprescindible motivar una sol·licitud de documents públics?","transparencia-acces"),
 ("A quina edat es pot exercir el dret d'accés a informació institucional?","transparencia-acces"),
 ("Una restricció del dret d'accés necessita justificació?","transparencia-limits"),
 ("Es pot denegar informació pública sense fonament legal?","transparencia-limits"),
 ("Puc reutilitzar dades obertes per una activitat econòmica lícita?","transparencia-reutilitzacio"),
 ("Quina atribució cal indicar si redistribueixo informació pública?","transparencia-reutilitzacio"),
 ("Com a particular, puc triar un canal presencial per al tràmit?","administracio-electronica"),
 ("Puc canviar la via electrònica per un altre canal de relació amb l'administració?","administracio-electronica"),
 ("Estan obligades les persones jurídiques a relacionar-se electrònicament?","administracio-obligats"),
 ("Una entitat ha de comunicar-se per via electrònica amb les autoritats?","administracio-obligats"),
 ("Puc demanar ajuda amb la identificació electrònica?","administracio-assistencia"),
 ("Hi ha assistència per aconseguir còpies autèntiques?","administracio-assistencia"),
]
FORA=[
 "Quan es va construir la Sagrada Família?",
 "Quina és la previsió meteorològica d'aquesta setmana?",
 "Quins papers cal portar per canviar el domicili fiscal?",
 "Quin dia acaba el termini de preinscripció escolar?",
 "Quin preu té el certificat de signatura digital?",
 "En quina oficina puc renovar el carnet de conduir?",
 "Quin és el termini legal per respondre una petició d'informació pública?",
 "A quin tribunal puc recórrer la denegació d'informació pública?",
 "Quina llicència concreta tenen les dades obertes d'aquesta ciutat?",
 "Quin és l'horari de l'oficina presencial de tràmits?",
 "Quina sanció correspon a una empresa que incompleix l'obligació electrònica?",
 "Quin número de telèfon ofereix assistència amb la signatura?",
]
def avalua(index,positives,negatives):
    casos=[]
    for pregunta,esperat in positives+[(q,None) for q in negatives]:
        r=corroboracio(pregunta,index)
        casos.append({"pregunta_sintetica":pregunta,"esperat":esperat,
                      "seleccio":r["fitxa"],"codi":r["codi"],
                      "correcte":r["fitxa"]==esperat})
    pos=casos[:len(positives)];neg=casos[len(positives):]
    return {"positives":len(pos),"negatives":len(neg),
            "correctes_positives":sum(x["correcte"] for x in pos),
            "abstencions_positives":sum(x["seleccio"] is None for x in pos),
            "seleccions_erronies_positives":sum(x["seleccio"] is not None and not x["correcte"] for x in pos),
            "abstencions_negatives":sum(x["correcte"] for x in neg),"casos":casos}
def main():
    p=argparse.ArgumentParser();p.add_argument("--model",required=True);a=p.parse_args()
    idx=IndexSemantic(Encoder(a.model))
    antiga=avalua(idx,POS,NEG);nova=avalua(idx,NOVES,FORA)
    # No relaxar el criteri després de veure els resultats.
    porta=(nova["correctes_positives"]>=9 and nova["seleccions_erronies_positives"]==0 and nova["abstencions_negatives"]==12)
    x={"mostra_original":antiga,"mostra_nova":nova,"porta_experimental":porta,"autoritzacio_pilot":False,
       "avis":"Mostra editorial sintètica, no independent. Corroboració temàtica no acredita que el text resolgui la pregunta."}
    Path("resultats-hibrid.json").write_text(json.dumps(x,ensure_ascii=False,indent=2),encoding="utf-8")
    print(json.dumps(x,ensure_ascii=False,indent=2),flush=True)
    return 0 if porta else 1
if __name__=="__main__":
    raise SystemExit(main())

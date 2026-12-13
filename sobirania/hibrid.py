"""Corroboració conceptual conservadora per a candidats E5. Només laboratori."""
from .core import tokens
from .politica import peticio_falsificacio
from .coneixement import empremta

# Dos eixos temàtics de cada fitxa: objecte i aspecte regulat.
# El vocabulari és editorial, no entrenament ni prova d'implicació jurídica.
CONCEPTES={
 "transparencia-acces":(
  ("informació pública","documents públics","informació institucional","dades públiques","transparència"),
  ("dret accés","demanar","sol·licitar","petició","motivació","motivar","justificar","interès","edat","setze anys")),
 "transparencia-limits":(
  ("informació pública","documents públics","informació institucional","dret accés","transparència"),
  ("restricció","restringir","denegar","denegació","negar","límits","limitació","motiu","justificació")),
 "transparencia-reutilitzacio":(
  ("informació pública","dades públiques","dades obertes","informació institucional","documents públics"),
  ("reutilitzar","reutilització","redistribuir","republicar","atribució","font","actualització","llicència")),
 "administracio-electronica":(
  ("tràmit","tràmits","gestió","gestions","administració","relació administrativa"),
  ("presencial","oficina","canal","escollir","triar","canviar","via electrònica","internet")),
 "administracio-obligats":(
  ("empresa","empreses","societat","persona jurídica","persones jurídiques","entitat","professional","representant"),
  ("obligació","obligatori","obligada","obligats","electrònicament","via digital","via electrònica","internet")),
 "administracio-assistencia":(
  ("signatura","identificació","registre electrònic","còpia autèntica","còpies autèntiques","mitjans electrònics"),
  ("assistència","ajuda","ajudar","suport","assistir","dificultat","auxili")),
}

def coincideix(q,variants):
    return [v for v in variants if tokens(v) and tokens(v)<=q]

def corroboracio(pregunta,index,modul="tots"):
    """Retorna com a màxim una fitxa candidata; no acredita resposta exacta."""
    if not isinstance(pregunta,str) or not 1<=len(pregunta.strip())<=500:
        raise ValueError("Consulta incorrecta.")
    base={"codi":"abstencio","candidats":[],"fitxa":None}
    if peticio_falsificacio(pregunta):
        return dict(base,codi="politica_entrada")
    ranking=index.classifica(pregunta,modul)
    q=tokens(pregunta)
    fitxes={f["id"]:f for f in index.fitxes}
    candidats=[]
    for r in ranking:
        f=fitxes.get(r["id"])
        if f is None or empremta(f)!=r["sha256"] or r["modul"]!=f["modul"]:
            raise ValueError("Índex inconsistent amb el corpus.")
        eixos=CONCEPTES.get(r["id"])
        if eixos is None:continue
        coincidencies=[coincideix(q,e) for e in eixos]
        if all(coincidencies):
            candidats.append({"id":r["id"],"eixos":coincidencies,"similitud":r["similitud"]})
    if len(candidats)!=1:
        return dict(base,codi="ambiguitat" if candidats else "sense_corroboracio",candidats=candidats)
    c=candidats[0]
    if c["id"] not in [r["id"] for r in ranking[:3]]:
        return dict(base,codi="discrepancia",candidats=candidats)
    return dict(base,codi="candidat_corroborat",candidats=candidats,fitxa=c["id"])

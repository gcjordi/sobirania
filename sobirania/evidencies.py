"""Candidats documentals vinculats a una edició. No infereix respostes."""
from .coneixement import cerca, carrega, MODULS, empremta
from .cobertura import carrega_registres
from .registre import carrega_manifest, verifica, digest, IntegritatError

def evidencies(pregunta,modul):
    if modul not in MODULS:
        return {"estat":"sense_corpus_revisat","edicio":None,"sha256_manifest":None,
                "fitxes":[],"preguntes":[]}
    m=carrega_manifest()
    fs=carrega()
    ps=carrega_registres(fs)
    verifica("fitxes",fs,m)
    verifica("preguntes",ps,m)
    per_id={f["id"]:f for f in fs}
    r=cerca(pregunta,modul)
    for f in r["fitxes"]:
        original=per_id.get(f["id"])
        if original is None or original["modul"]!=modul or f!=dict(original,sha256=empremta(original)):
            raise IntegritatError("Candidat documental inconsistent.")
    ids={f["id"] for f in r["fitxes"]}
    if carrega_manifest()!=m:
        raise IntegritatError("Edició modificada durant la consulta.")
    return {"estat":"candidats" if ids else "sense_coincidencies","edicio":m["edicio"],
            "sha256_manifest":digest(m),"fitxes":r["fitxes"],
            "preguntes":[{"id":p["id"],"pregunta":p["pregunta"],"fitxa":p["fitxa"]}
                         for p in ps if p["fitxa"] in ids]}

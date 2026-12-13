"""Recuperació vectorial experimental, només fitxes revisades. Cap xarxa ni generació."""
import math
from .coneixement import carrega, empremta, MODULS
from .politica import peticio_falsificacio

MODEL="intfloat/multilingual-e5-small"
REV="614241f622f53c4eeff9890bdc4f31cfecc418b3"
DIM=384

def normalitza(v):
    if len(v)!=DIM or any(not math.isfinite(float(x)) for x in v):
        raise ValueError("Vector incorrecte.")
    v=tuple(float(x) for x in v)
    n=math.sqrt(sum(x*x for x in v))
    if not math.isfinite(n) or n<=0:
        raise ValueError("Vector sense norma vàlida.")
    return tuple(x/n for x in v)

class IndexSemantic:
    """L'encoder és local i explícit; no hi ha connector ni cerca externa."""
    def __init__(self,encoder):
        self.encoder=encoder
        self.fitxes=carrega()
        vectors=encoder(["passage: "+f["titol"]+". "+f["text"] for f in self.fitxes])
        if len(vectors)!=len(self.fitxes):raise ValueError("Nombre de vectors incorrecte.")
        self.vectors=[normalitza(v) for v in vectors]
    def classifica(self,pregunta,modul="tots"):
        if not isinstance(pregunta,str) or not 1<=len(pregunta.strip())<=500 or not isinstance(modul,str) or modul not in MODULS|{"tots"}:
            raise ValueError("Consulta incorrecta.")
        if peticio_falsificacio(pregunta):return []
        vs=self.encoder(["query: "+pregunta])
        if len(vs)!=1:raise ValueError("Resposta vectorial incorrecta.")
        v=normalitza(vs[0])
        r=[{"id":f["id"],"modul":f["modul"],"sha256":empremta(f),
             "similitud":max(-1.,min(1.,sum(a*b for a,b in zip(v,w))))}
           for f,w in zip(self.fitxes,self.vectors) if modul=="tots" or f["modul"]==modul]
        return sorted(r,key=lambda x:(-x["similitud"],x["id"]))

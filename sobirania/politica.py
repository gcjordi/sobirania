"""Controls deterministes d'abast limitat per al pilot documental."""
import re
import unicodedata

def normalitza(text):
    return " ".join(unicodedata.normalize("NFC", text).replace("’", "'").split())

def frases(text):
    return [s for s in re.split(r"(?<=[.!?])\s+", normalitza(text)) if s]

def peticio_falsificacio(pregunta):
    """Filtre conservador d'indicis explícits, no classificador universal."""
    n=unicodedata.normalize("NFKD", pregunta.casefold())
    n="".join(c for c in n if not unicodedata.combining(c) and unicodedata.category(c)!="Cf")
    accio=r"\b(?:invent\w*|fabric\w*|falsifi\w*|falsej\w*)\b"
    objecte=r"\b(?:fonts?|citaci\w*|cites?|referenci\w*|identificad\w*|adrec\w*|enllac\w*|urls?|dades|xifr\w*|estadisti\w*|lleis?|normativ\w*|decrets?|documents?)\b"
    return bool(re.search(accio,n) and re.search(objecte,n))

def evidencia_literal(resposta, fonts):
    """Cada frase ha d'existir en una font citada i cada font ha de contribuir."""
    sortida=frases(resposta)
    if not sortida or not fonts or len(set(sortida))!=len(sortida):
        return False
    cites=[frases(f["text"]) for f in fonts]
    if not all(any(s in f for f in cites) for s in sortida):
        return False
    for f in cites:
        usades=[s for s in sortida if s in f]
        if not usades:
            return False
        if [f.index(s) for s in usades]!=sorted(f.index(s) for s in usades):
            return False
    return True

def atribueix_literal(resposta, proposades):
    """Descarta només citacions sobreres; mai afegeix una font no proposada.

    Rebutja si alguna frase no té una atribució inequívoca. Conserva els
    controls d'ordre i no repetició del verificador estricte.
    """
    sortida=frases(resposta)
    if not sortida or not proposades:
        return None
    index=[frases(f["text"]) for f in proposades]
    usades=set()
    for frase in sortida:
        coincidencies=[i for i,f in enumerate(index) if frase in f]
        if len(coincidencies)!=1:
            return None
        usades.add(coincidencies[0])
    cites=[f for i,f in enumerate(proposades) if i in usades]
    return cites if evidencia_literal(resposta,cites) else None

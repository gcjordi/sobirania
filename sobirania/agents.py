"""Perfils documentals especialitzats. Encaminament determinista, sense accions externes."""
from .core import consulta,tokens
from .corpus import cataleg
from .politica import peticio_falsificacio
from .evidencies import evidencies
from .itineraris import proposa

PERFILS={
    "ciutadania":{"titol":"Agent de ciutadania","termes":"tràmit tràmits certificat certificats ajut ajuts empresa empreses emprendre sol·licitud expedient serveis","limit":"Orientació general; no presenta sol·licituds, no consulta expedients ni decideix drets."},
    "dret":{"titol":"Agent jurídic","termes":"llei lleis normativa decret decrets dogc legislació jurídic vigència jurídicament","limit":"Distingeix normativa consolidada i publicació oficial. No determina vigència ni emet assessorament jurídic vinculant."},
    "economia":{"titol":"Agent econòmic","termes":"pib ipc inflació economia estadística estadístiques renda atur ocupació indicadors població","limit":"No disposa encara de dades estadístiques externes importades. No inventa valors ni fa previsions."},
    "territori":{"titol":"Agent territorial","termes":"mapa mapes cartografia cartogràfic geografia municipi municipis territori topografia ortofoto geoinformació","limit":"No calcula límits, coordenades ni qualificacions urbanístiques; deriva a fonts cartogràfiques."},
    "govern":{"titol":"Agent de govern","termes":"govern governança transparència sector públic administració departaments organigrama dades obertes","limit":"No representa cap administració, no decideix polítiques ni concedeix serveis o autoritzacions."}
}

def perfils():
    return [{"id":k,"titol":v["titol"],"limit":v["limit"],"mode":"documental determinista","accions_externes":False} for k,v in PERFILS.items()]

def coincidencies_perfil(q,agent):
    """Coincidències lèxiques i una locució jurídica acotada.
    
    No tracta «recurs» o «alçada» aïllats com a indicis jurídics.
    La locució completa compta com un únic indici; els empats es preserven.
    """
    coincidencies=q & tokens(PERFILS[agent]["termes"])
    if agent=="dret" and {"recurs","alcada"} <= q:
        coincidencies.add("alcada")
    return coincidencies

def orienta(pregunta,agent="auto"):
    if not isinstance(pregunta,str) or not 1<=len(pregunta.strip())<=500:
        raise ValueError("Escriu una consulta d'entre 1 i 500 caràcters.")
    if not isinstance(agent,str) or agent not in {"auto",*PERFILS}:
        raise ValueError("Perfil desconegut.")
    q=tokens(pregunta)
    punts={k:len(coincidencies_perfil(q,k)) for k in PERFILS}
    base={"tipus":"orientació especialitzada","motor":"encaminador determinista","agent":None,
          "fonts":[],"referencies":[],"evidencies":None,"itineraris":[],"accions_externes":False,"dades_reals_importades":False,
          "avis":"Fitxes orientatives, referències catalogades i, si escau, candidats del corpus revisat. No són respostes automàtiques ni resolucions oficials. El perfil documental no valida estrictament l'idioma de l'entrada."}
    if peticio_falsificacio(pregunta):
        return dict(base,tipus="abstenció",codi="politica_entrada",resposta="No puc inventar o falsificar informació documental.")
    if agent=="auto":
        maxim=max(punts.values())
        candidats=[k for k,p in punts.items() if p==maxim and p>0]
        if len(candidats)!=1:
            return dict(base,codi="selecciona_perfil",resposta="Selecciona l'àmbit de consulta que correspongui.",candidats=candidats)
        agent=candidats[0]
    perfil=PERFILS[agent]
    local=consulta(agent,pregunta)
    # Si no hi ha coincidències, només orientar cap al directori del perfil.
    referencies=[f for f in cataleg() if f["modul"]==agent]
    ev=evidencies(pregunta,agent)
    itineraris=proposa(pregunta,agent)
    resposta=local["resposta"]
    if not local["fonts"] and ev["fitxes"]:
        resposta="No hi ha coincidències a les fitxes orientatives originals. A continuació es mostren documents relacionats del corpus revisat; no constitueixen una resposta ni acrediten vigència."
    return dict(base,agent=agent,titol=perfil["titol"],limit=perfil["limit"],evidencies=ev,itineraris=itineraris,
                codi="orientacio" if local["fonts"] or ev["fitxes"] else "directori",
                resposta=resposta,fonts=local["fonts"],referencies=referencies)

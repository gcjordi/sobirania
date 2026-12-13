"""Coordinació documental acotada: pla explícit, execució local i agregació no generativa."""
from .agents import PERFILS, orienta, coincidencies_perfil
from .core import tokens
from .politica import peticio_falsificacio
from .evidencies import evidencies
from .registre import IntegritatError
from .itineraris import proposa

MAX_AGENTS=5

def _valida(pregunta,agents):
    if not isinstance(pregunta,str) or not 1<=len(pregunta.strip())<=500:
        raise ValueError("Escriu una consulta d'entre 1 i 500 caràcters.")
    if agents is not None:
        if not isinstance(agents,list) or not 1<=len(agents)<=MAX_AGENTS:
            raise ValueError("Selecciona entre un i cinc perfils.")
        if any(not isinstance(a,str) or a not in PERFILS for a in agents):
            raise ValueError("Perfil desconegut.")
        if len(set(agents))!=len(agents):
            raise ValueError("No es poden repetir perfils.")

def _base():
    return {"tipus":"orientació transversal","motor":"coordinador documental determinista",
            "pla":[],"resultats":[],"resum":{"previstos":0,"amb_fitxes":0,"nomes_directori":0,"errors":0,"amb_corpus_revisat":0},
            "accions_externes":False,"inferencies_llm":0,"dades_reals_importades":False,
            "avis":"Orientació documental, no una anàlisi integral ni una decisió oficial. "
                   "Els candidats revisats indiquen pertinència, no suficiència de resposta; els recursos catalogats no estan ingerits. "
                   "El mode documental no verifica estrictament la llengua de l'entrada."}

def planifica(pregunta,agents=None):
    """Una etapa de planificació sense executar cap perfil."""
    _valida(pregunta,agents)
    base=_base()
    if peticio_falsificacio(pregunta):
        return dict(base,tipus="abstenció",codi="politica_entrada",
                    resposta="No puc inventar o falsificar informació documental.")
    q=tokens(pregunta)
    punts={a:sorted(coincidencies_perfil(q,a)) for a in PERFILS}
    triats=agents if agents is not None else sorted(
        (a for a in PERFILS if punts[a]),key=lambda a:(-len(punts[a]),a))
    if not triats:
        return dict(base,codi="selecciona_perfils",resposta="No he identificat cap àmbit. Selecciona els perfils manualment.")
    pla=[{"ordre":i+1,"agent":a,"titol":PERFILS[a]["titol"],
          "criteri":"selecció manual" if agents is not None else "coincidència lèxica",
          "termes_coincidents":punts[a],"limit":PERFILS[a]["limit"]} for i,a in enumerate(triats)]
    return dict(base,codi="pla_preparat",resposta="Pla documental preparat; encara no s'ha executat.",
                pla=pla,resum=dict(base["resum"],previstos=len(pla)))

def coordina(pregunta,agents=None):
    """Executa cada perfil com a màxim una vegada. Cap bucle ni delegació dinàmica."""
    r=planifica(pregunta,agents)
    if r["codi"]!="pla_preparat":
        return r
    for pas in r["pla"]:
        a=pas["agent"]
        try:
            local=orienta(pregunta,a)
            if (local["agent"]!=a or local["codi"] not in ("orientacio","directori")
                or local["accions_externes"] is not False or local["dades_reals_importades"] is not False
                or any(f["modul"]!=a or f["ingestat"] is not False for f in local["referencies"])):
                raise ValueError("Resultat incompatible amb el perfil.")
            # Comprovació independent de l’edició, l’àmbit i les preguntes vinculades.
            ev=evidencies(pregunta,a)
            if local["evidencies"]!=ev:raise ValueError("Evidències incompatibles.")
            itineraris=proposa(pregunta,a)
            if local["itineraris"]!=itineraris:raise ValueError("Itineraris incompatibles.")
            # Només dades del contracte documental; no executar instruccions del resultat.
            r["resultats"].append({"agent":a,"titol":pas["titol"],"limit":pas["limit"],
                "codi":local["codi"],"resposta":local["resposta"],
                "fonts":local["fonts"],"referencies":local["referencies"],"evidencies":ev,"itineraris":itineraris})
            clau="amb_fitxes" if local["fonts"] or ev["fitxes"] else "nomes_directori"
            if ev["fitxes"]:r["resum"]["amb_corpus_revisat"]+=1
            r["resum"][clau]+=1
        except (ValueError,TypeError,KeyError,OSError,IntegritatError):
            r["resultats"].append({"agent":a,"titol":pas["titol"],"limit":pas["limit"],
                "codi":"error_perfil","resposta":"No s'ha pogut verificar el resultat d'aquest perfil.",
                "fonts":[],"referencies":[],"evidencies":None,"itineraris":[]})
            r["resum"]["errors"]+=1
    s=r["resum"]
    if s["errors"]==s["previstos"]:
        r.update(codi="error",tipus="abstenció",resposta="No s'ha pogut completar cap perfil.")
    elif s["errors"] or s["nomes_directori"]:
        r.update(codi="parcial",resposta="Resultat parcial: alguns àmbits només tenen referències o no s'han pogut completar.")
    else:
        r.update(codi="complet",resposta="Orientació documental dels perfils seleccionats. Cal contrastar-ne les fonts originals.")
    return r

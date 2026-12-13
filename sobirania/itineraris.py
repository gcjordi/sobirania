"""Itineraris metodològics per orientar cap als simuladors existents.
No interpreta imports ni executa cap simulació, no selecciona polítiques.
"""
from .core import tokens
from .politica import peticio_falsificacio

CATaleg={
 "pressupost":{"titol":"Saldo pressupostari anual","termes":"pressupost pressupostari saldo dèficit superàvit ingressos despeses",
   "perfils":("economia","govern"),"seccio":"laboratori",
   "entrades":["PIB nominal en M€","Ingressos anuals en M€","Despeses anuals en M€"],
   "resultat":"Saldo i saldo respecte del PIB.",
   "limit":"No és un pressupost oficial ni una estimació de viabilitat."},
 "plurianual":{"titol":"Comparació plurianual","termes":"creixement plurianual trajectòria evolució inversió pressupostos",
   "perfils":("economia","govern"),"seccio":"laboratori-plurianual",
   "entrades":["Base nominal comuna i població","Taxes de creixement i ingressos sobre PIB","Distribució de despesa i horitzó"],
   "resultat":"Trajectòries A/B, saldo i assignació de despesa.",
   "limit":"Hipòtesis exògenes; no és una previsió."},
 "fiscal":{"titol":"Deute, interessos i inflació","termes":"deute interessos interès inflació fiscal fiscalitat reserves amortització",
   "perfils":("economia","govern"),"seccio":"laboratori-fiscal",
   "entrades":["PIB inicial, despesa primària, deute i reserves","Creixement real, inflació i taxa d'interès","Ingressos sobre PIB, creixement de despesa i horitzó"],
   "resultat":"Trajectòries de deute, reserves, saldo i sensibilitat.",
   "limit":"No modela refinançament, venciments ni sostenibilitat real."},
 "demografia":{"titol":"Demografia i envelliment","termes":"població demografia natalitat mortalitat migració envelliment dependència",
   "perfils":("economia","govern","territori"),"seccio":"laboratori-demografia",
   "entrades":["Població inicial per grup d'edat","Natalitat, mortalitat i migració neta","Horitzó comú dels escenaris"],
   "resultat":"Població, estructura per edat i ràtios de dependència.",
   "limit":"No és una projecció oficial; no té desagregació municipal."},
 "integrat":{"titol":"Demografia, serveis i finances públiques","termes":"salut educació serveis protecció pensions envelliment demografia despesa",
   "perfils":("economia","govern"),"seccio":"laboratori-integrat",
   "entrades":["Hipòtesis fiscals i demogràfiques amb horitzó comú","Cost anual real per persona i grup","Despesa primària inicial coherent amb costos"],
   "resultat":"Trajectòries combinades de població, costos i finances.",
   "limit":"Costos hipotètics, no drets a prestacions ni demanda efectiva."}
}

def proposa(pregunta,perfil):
    if not isinstance(pregunta,str) or not 1<=len(pregunta.strip())<=500:
        raise ValueError("Consulta incorrecta.")
    if not isinstance(perfil,str) or perfil not in ("ciutadania","dret","economia","territori","govern"):
        raise ValueError("Perfil desconegut.")
    if peticio_falsificacio(pregunta):return []
    q=tokens(pregunta)
    r=[]
    for id,f in CATaleg.items():
        if perfil not in f["perfils"]:continue
        termes=sorted(q & tokens(f["termes"]))
        if termes:
            r.append({"id":id,"titol":f["titol"],"seccio":f["seccio"],
                      "criteri":"coincidència lèxica","termes_coincidents":termes,
                      "entrades":list(f["entrades"]),"resultat_esperat":f["resultat"],
                      "limit":f["limit"],"dades_oficials":False,"executat":False})
    return sorted(r,key=lambda x:(-len(x["termes_coincidents"]),x["id"]))[:3]

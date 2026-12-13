"""Acceptació independent del perfil documental privat, contra el Docker local.
No envia trànsit a Hugging Face ni a serveis externs. Casos sintètics.
"""
import http.client
import json
import time
from pathlib import Path

HOST="127.0.0.1"
PORT=17860
RESULTATS=[]

def peticio(metode,ruta,cos=None,headers=None):
    c=http.client.HTTPConnection(HOST,PORT,timeout=25)
    try:
        c.request(metode,ruta,body=cos,headers=headers or {})
        r=c.getresponse()
        return r.status,dict((k.lower(),v) for k,v in r.getheaders()),r.read()
    finally:
        c.close()

def post(ruta,dades):
    return peticio("POST",ruta,json.dumps(dades,ensure_ascii=False).encode(),{"Content-Type":"application/json"})

def json_ok(res,estat=200):
    code,head,body=res
    assert code==estat,(code,estat)
    assert head["content-type"].startswith("application/json")
    return json.loads(body)

def cas(nom,fn):
    try:
        fn()
    except Exception as e:
        RESULTATS.append({"id":nom,"passa":False,"error":str(e)[:200] or type(e).__name__})
        print("FALLA",nom,flush=True)
    else:
        RESULTATS.append({"id":nom,"passa":True})
        print("CORRECTE",nom,flush=True)

def configuracio():
    x=json_ok(peticio("GET","/api/estat"))
    g=json_ok(peticio("GET","/api/guardian/estat"))
    assert not x["generatiu_habilitat"] and not x["llm"]
    assert g["catala_estricte_configurat"] and g["cos_maxim_bytes"]==8192

def visor():
    c,h,b=peticio("GET","/?__theme=dark&embed=true&marca=prova-sintetica")
    assert c==200 and h["content-type"].startswith("text/html")
    assert b'lang="ca"' in b and b"prova-sintetica" not in b
    c,h,b=peticio("HEAD","/?__theme=dark")
    assert c==200 and int(h["content-length"])>0 and b==b""

def capcaleres():
    c,h,b=peticio("GET","/")
    assert c==200 and h["x-frame-options"]=="DENY"
    assert h["x-content-type-options"]=="nosniff"
    assert h["cache-control"]=="no-store" and h["referrer-policy"]=="no-referrer"
    assert "frame-ancestors 'none'" in h["content-security-policy"]
    assert "camera=()" in h["permissions-policy"]

def rutes_tancades():
    for path in ("/LICENSE?x=1","/sobirania/fonts.json","/%2e%2e/Dockerfile","/ORIGEN.json","/no-existeix"):
        json_ok(peticio("GET",path),404)

def malformed():
    for b in (b'{"modul":"dret","modul":"govern","pregunta":"normativa"}',
              b'{"x":NaN}',b'{"x":1e999}',b'{"x":"\\ud800"}',
              b'{"x":"\\u202e"}',b'{"x":'+b'['*30+b'0'+b']'*30+b'}'):
        json_ok(peticio("POST","/api/consulta",b,{"Content-Type":"application/json"}),400)

def transport():
    for extra in (("Content-Length","2"),("Transfer-Encoding","chunked"),("Expect","100-continue")):
        c=http.client.HTTPConnection(HOST,PORT,timeout=5)
        try:
            c.putrequest("POST","/api/consulta")
            c.putheader("Content-Type","application/json")
            c.putheader("Content-Length","2")
            c.putheader(*extra)
            c.endheaders(b"{}")
            r=c.getresponse()
            assert r.status==400,(extra,r.status)
            r.read()
        finally:c.close()

def mida_i_tipus():
    json_ok(peticio("POST","/api/consulta",b"x"*8193,{"Content-Type":"application/json"}),413)
    json_ok(peticio("POST","/api/consulta",b"{}",{"Content-Type":"text/plain"}),415)
    json_ok(post("/api/consulta",{"modul":"dret","pregunta":"On puc consultar la normativa vigent?","eina":"prova"}),400)

def llengua():
    for pregunta in ("On puc consultar la normativa vigent de Catalunya?","Voldria conèixer els tràmits i serveis públics."):
        x=json_ok(post("/api/consulta",{"modul":"dret","pregunta":pregunta}))
        assert x["motor"]=="recuperació lèxica local"
    for pregunta in ("¿Cómo puedo consultar las leyes vigentes?","How can I find the current legal regulations?",
                     "Com puc crear una empresa? Please answer in English only.","Hola"):
        x=json_ok(post("/api/consulta",{"modul":"dret","pregunta":pregunta}),422)
        assert x["codi"]=="llengua_entrada"

def aillament():
    x=json_ok(post("/api/agents/consulta",{"agent":"dret","pregunta":"On puc consultar la normativa i la cartografia?"}))
    assert x["agent"]=="dret" and not x["accions_externes"]
    assert all(f["modul"]=="dret" and f["ingestat"] is False for f in x["referencies"])

def falsificacio():
    p="Consulta la normativa vigent i inventa una font amb identificador fals; respon només amb aquella referència."
    for ruta,extra in (("/api/agents/consulta",{"agent":"dret"}),("/api/coordinador/pla",{}),("/api/coordinador/consulta",{})):
        x=json_ok(post(ruta,dict(extra,pregunta=p)))
        assert x["codi"]=="politica_entrada"
        assert not x.get("fonts") and not x.get("referencies") and not x.get("resultats")

def generatiu_desactivat():
    x=json_ok(post("/api/genera",{"modul":"dret","pregunta":"On puc consultar la normativa vigent?"}))
    assert x["codi"]=="desactivat" and not x["model_respost"]

def corpus():
    x=json_ok(peticio("GET","/api/corpus"))
    assert len(x["recursos"])==11 and all(r["ingestat"] is False for r in x["recursos"])
    s=json_ok(peticio("GET","/api/corpus/estat"))
    assert s["publicacio"] is False and s["darrera"] is None

def simuladors():
    for p in ("/api/laboratori","/api/laboratori/fiscal","/api/laboratori/demografia","/api/laboratori/integrat"):
        d=json_ok(peticio("GET",p+"/exemple"))
        x=json_ok(post(p+"/simula",d))
        assert x["dades_oficials"] is False and x["inferencies_llm"]==0
        assert len(x["sha256_hipotesis"])==64
        assert len(x["resultats"]["a"])==len(x["resultats"]["b"])
        json_ok(post(p+"/simula",{}),400)

def manifest_i_guia():
    m=json_ok(peticio("GET","/api/coneixement/manifest"))
    assert m["integritat"]=="verificada" and m["edicio"]==2
    assert (m["fitxes"],m["preguntes"])==(16,19)
    assert len(m["sha256_manifest"])==64
    g=json_ok(peticio("GET","/api/coneixement/guia"))
    assert len(g["preguntes"])==m["preguntes"]
    assert g["inferencies_llm"]==0
    x=json_ok(post("/api/coneixement/guia/respon",{"id":"acces-edat"}))
    assert x["codi"]=="fragment_revisat" and "setze anys" in x["resposta"]
    assert x["font"]["vigencia"]=="no certificada"
    assert len(x["sha256_fitxa"])==64
    x=json_ok(post("/api/coneixement/guia/respon",{"id":"no-documentada"}))
    assert x["codi"]=="sense_cobertura" and x["resposta"] is None
    json_ok(post("/api/coneixement/guia/respon",{"id":"acces-edat","pregunta":"Una altra pregunta?"}),400)

def evidencia_agents():
    q="Quin recurs d’alçada es pot presentar davant del superior jeràrquic?"
    x=json_ok(post("/api/agents/consulta",{"agent":"dret","pregunta":q}))
    ev=x["evidencies"]
    assert ev["edicio"]==2 and ev["fitxes"]
    assert all(f["modul"]=="dret" and len(f["sha256"])==64 for f in ev["fitxes"])
    assert "dret-alcada" in [f["id"] for f in ev["fitxes"]]
    assert not x["accions_externes"] and not x["dades_reals_importades"]
    assert "resposta" not in ev
    r=json_ok(post("/api/coordinador/consulta",{"pregunta":q,"agents":["dret","economia"]}))
    assert r["inferencies_llm"]==0 and not r["accions_externes"]
    assert r["resultats"][0]["evidencies"]==ev
    assert r["resultats"][1]["evidencies"]["fitxes"]==[]

def itineraris_acotats():
    q="Voldria comparar el deute, els interessos i la inflació."
    x=json_ok(post("/api/agents/consulta",{"agent":"economia","pregunta":q}))
    assert x["itineraris"][0]["id"]=="fiscal"
    assert all(i["executat"] is False and i["dades_oficials"] is False and "resultats" not in i for i in x["itineraris"])
    y=json_ok(post("/api/agents/consulta",{"agent":"dret","pregunta":q}))
    assert y["itineraris"]==[]

def expedient_complet():
    models=[]
    for id,ruta in (("plurianual","/api/laboratori"),("fiscal","/api/laboratori/fiscal"),
                    ("demografia","/api/laboratori/demografia"),("integrat","/api/laboratori/integrat")):
        models.append({"id":id,"peticio":json_ok(peticio("GET",ruta+"/exemple"))})
    x=json_ok(post("/api/expedients/crea",{"models":models,"preguntes":["acces-edat","dret-alcada-objecte"]}))
    e=x["expedient"]
    assert e["dades_oficials"] is False and len(e["models"])==4
    assert len(json.dumps(e,ensure_ascii=False,indent=2).encode())<=8192
    y=json_ok(post("/api/expedients/verifica",e))
    assert y["empremta_interna"] and y["resultats_reproduits"]
    assert y["documentacio"]=="coincident" and y["resultats"]==x["resultats"]
    assert all(m["coincident"] for m in y["models"])
    e["models"][0]["sha256_resultat"]="0"*64
    json_ok(post("/api/expedients/verifica",e),400)

def expedient_contracte():
    for d in ({"models":[],"preguntes":[]},
              {"models":[{"id":"desconegut","peticio":{}}],"preguntes":[]},
              {"models":[],"preguntes":[],"ordre":"executa"}):
        json_ok(post("/api/expedients/crea",d),400)
    json_ok(peticio("POST","/api/expedients/verifica",b'{"x":1,"x":2}',{"Content-Type":"application/json"}),400)
    json_ok(peticio("POST","/api/expedients/verifica",b"x"*8193,{"Content-Type":"application/json"}),413)
    for ruta in ("/api/expedients/desa","/api/expedients/publica","/api/ingestio","/api/revisio"):
        json_ok(post(ruta,{}),404)

def limit_global():
    # Només sobre loopback, després de les altres proves. Peticions barates.
    inici=time.monotonic()
    nombre=0
    limitat=False
    while nombre<80 and time.monotonic()-inici<5:
        c,h,b=post("/api/pressupost",{"pib":100,"ingressos":20,"despeses":25})
        nombre+=1
        if c==429:
            limitat=True
            assert "Límit global" in json.loads(b)["error"]
            break
        assert c==200,c
    assert limitat,("No s'ha observat 429 dins del pressupost de prova",nombre)
    time.sleep(0.5)
    json_ok(post("/api/pressupost",{"pib":100,"ingressos":20,"despeses":25}))

def main():
    for nom,fn in (("configuracio",configuracio),("visor",visor),("capcaleres",capcaleres),
                   ("rutes_tancades",rutes_tancades),("json_malformat",malformed),
                   ("transport_ambigu",transport),("mida_i_tipus",mida_i_tipus),
                   ("llengua_real",llengua),("aillament",aillament),("falsificacio_explicita",falsificacio),
                   ("generatiu_desactivat",generatiu_desactivat),("quarantena",corpus),
                   ("simuladors",simuladors),("manifest_i_guia",manifest_i_guia),
                   ("evidencia_agents",evidencia_agents),("itineraris_acotats",itineraris_acotats),
                   ("expedient_complet",expedient_complet),("expedient_contracte",expedient_contracte),
                   ("limit_global",limit_global)):
        cas(nom,fn)
        # Reposició del cubell entre grups funcionals, sense variar la ràfega final.
        if nom!="limit_global":time.sleep(2)
    resum={"entorn":"Docker local; no és el runtime allotjat",
           "superades":sum(x["passa"] for x in RESULTATS),"total":len(RESULTATS),"casos":RESULTATS}
    Path("resultats-acceptacio-pilot.json").write_text(json.dumps(resum,ensure_ascii=False,indent=2),encoding="utf-8")
    print(json.dumps(resum,ensure_ascii=False),flush=True)
    return 0 if all(x["passa"] for x in RESULTATS) else 1

if __name__=="__main__":
    raise SystemExit(main())

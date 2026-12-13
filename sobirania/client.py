"""Client experimental de l'API documental, exclusivament loopback."""
import hashlib
import http.client
import json
import math
from pathlib import Path
from .guardian import decodifica, MAX_COS

MAX_RESPOSTA=2*1024*1024
_RAW=Path(__file__).with_name("contracte.json").read_bytes()
_CAT=json.loads(_RAW)
_SHA=hashlib.sha256(_RAW).hexdigest()
_OPS={(o["metode"],o["ruta"]):o for o in _CAT["operacions"]}

class ErrorClient(RuntimeError):
    def __init__(self,missatge,estat=None):
        super().__init__(missatge)
        self.estat=estat

def _parelles(parelles):
    d={}
    for k,v in parelles:
        if k in d:raise ValueError("Clau duplicada.")
        d[k]=v
    return d

def _constant(v):
    raise ValueError("Constant no finita.")

def _json(raw):
    x=json.loads(raw.decode("utf-8"),object_pairs_hook=_parelles,parse_constant=_constant)
    pila=[(x,0)]
    n=0
    while pila:
        v,d=pila.pop()
        n+=1
        if n>100000 or d>32:raise ValueError("Resposta massa complexa.")
        if isinstance(v,dict):pila.extend((y,d+1) for y in v.values())
        elif isinstance(v,list):pila.extend((y,d+1) for y in v)
        elif type(v) is float and not math.isfinite(v):raise ValueError("Nombre no finit.")
    if not isinstance(x,(dict,list)):raise ValueError("Resposta JSON no admesa.")
    return x

class Client:
    """No admet adreces remotes, proxies, redireccions, credencials ni inferència."""
    def __init__(self,port=8000,*,temps=15):
        if type(port) is not int or not 1<=port<=65535:
            raise ValueError("Port local no vàlid.")
        if type(temps) not in (int,float) or not 1<=temps<=30:
            raise ValueError("Temps d'inactivitat fora de rang.")
        self._port=port
        self._temps=temps
        self._compatible=False

    def _peticio(self,metode,ruta,cos=None):
        connexio=http.client.HTTPConnection("127.0.0.1",self._port,timeout=self._temps)
        try:
            headers={"Accept":"application/json","Connection":"close"}
            if cos is not None:headers["Content-Type"]="application/json"
            connexio.request(metode,ruta,body=cos,headers=headers)
            r=connexio.getresponse()
            if r.status!=200:
                self._compatible=False
                raise ErrorClient("El servidor ha rebutjat la petició.",r.status)
            if r.headers.get_content_type()!="application/json":
                raise ErrorClient("Tipus de resposta no admès.")
            raw=r.read(MAX_RESPOSTA+1)
            if len(raw)>MAX_RESPOSTA:raise ErrorClient("Resposta massa gran.")
            return _json(raw)
        except ErrorClient:
            self._compatible=False
            raise
        except (OSError,http.client.HTTPException,ValueError,UnicodeError,RecursionError) as e:
            self._compatible=False
            raise ErrorClient("No s'ha pogut verificar la resposta local.") from None
        finally:
            connexio.close()

    def descobreix(self):
        self._compatible=False
        x=self._peticio("GET","/api/contracte")
        try:
            # L'empremta i el catàleg han de coincidir amb la còpia local confiada.
            # No s'obtenen rutes noves de la resposta del servidor.
            if x["sha256_contracte"]!=_SHA or x["contracte"]!=_CAT:
                raise ValueError()
            p=x["perfil"]
            if (p["catala_estricte"] is not True or p["generatiu_configurat"] is not False
                or p["accions_externes"] is not False or p["autoritat_administrativa"] is not False):
                raise ValueError()
            if type(x["limits"]["cos_maxim_bytes"]) is not int or x["limits"]["cos_maxim_bytes"]!=MAX_COS:
                raise ValueError()
        except (ValueError,TypeError,KeyError):
            raise ErrorClient("Contracte o perfil documental incompatible.") from None
        self._compatible=True
        return x

    def executa(self,metode,ruta,dades=None):
        if not isinstance(metode,str) or not isinstance(ruta,str):
            raise ValueError("Operació incorrecta.")
        op=_OPS.get((metode,ruta))
        if not op or op.get("experimental") or ruta=="/api/genera":
            raise ValueError("Operació no admesa pel client documental.")
        if ruta=="/api/contracte":
            if dades is not None:raise ValueError("La descoberta no admet cos.")
            return self.descobreix()
        if not self._compatible:raise ErrorClient("Cal descobrir un contracte compatible.")
        if metode=="GET":
            if dades is not None:raise ValueError("GET no admet cos.")
            return self._peticio(metode,ruta)
        if not isinstance(dades,dict) or not set(op["obligatoris"])<=set(dades)<=set(op["obligatoris"])|set(op["opcionals"]):
            raise ValueError("Camps de primer nivell incorrectes.")
        raw=json.dumps(dades,ensure_ascii=False,allow_nan=False,separators=(",",":")).encode()
        # Mateixa comprovació de frontera que el nucli abans d'enviar el cos.
        decodifica(raw)
        return self._peticio(metode,ruta,raw)

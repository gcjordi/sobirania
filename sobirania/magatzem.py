"""Magatzem local de captures en quarantena, sense xarxa des de l'API web."""
import argparse
import json
import os
import re
from datetime import datetime, timezone, timedelta
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.error import HTTPError, URLError
from xml.etree.ElementTree import ParseError
from .idescat import captura, verifica_directori, data_iso, descarrega, CACHE

NOM=re.compile(r"idescat-\d{8}T\d{12}Z")
MAX_CAPTURES=1000

def ara_utc():
    return datetime.now(timezone.utc)

def llegir_estat(arrel):
    p=arrel/"darrer-intent.json"
    if not p.exists():
        return None
    if p.is_symlink() or not p.is_file() or p.stat().st_size>4096:
        raise ValueError("Registre d'intents no admès.")
    x=json.loads(p.read_text(encoding="utf-8"))
    if set(x)!={"instant","resultat"} or x["resultat"] not in (
        "iniciat","correcte","servei_no_disponible","error_http","error_connexio","error_validacio"):
        raise ValueError("Registre d'intents invàlid.")
    data_iso(x["instant"])
    return x

def desa_estat(arrel,ara,resultat):
    nom=None
    try:
        with NamedTemporaryFile(mode="w",encoding="utf-8",dir=arrel,delete=False) as f:
            nom=f.name
            json.dump({"instant":ara.isoformat(),"resultat":resultat},f)
            f.flush()
            os.fsync(f.fileno())
        os.replace(nom,arrel/"darrer-intent.json")
    finally:
        if nom and os.path.exists(nom):
            os.unlink(nom)

def inventari(arrel,*,ara=None):
    """Només metadades verificades; cap xifra, camí local o document en quarantena."""
    ara=ara or ara_utc()
    arrel=Path(arrel)
    if not arrel.exists():
        return {"estat":"sense_captura","captures_valides":0,"captures_invalides":0,"darrera":None}
    if not arrel.is_dir() or arrel.is_symlink():
        raise ValueError("Magatzem no admès.")
    valides=[]
    invalides=0
    n=0
    for p in arrel.iterdir():
        n+=1
        if n>MAX_CAPTURES+10:
            raise ValueError("Límit del magatzem superat.")
        if not NOM.fullmatch(p.name):
            continue
        try:
            if p.is_symlink() or not p.is_dir():
                raise ValueError("Captura no admesa.")
            for f,limit in (("original.xml",262144),("manifest.json",16384)):
                q=p/f
                if q.is_symlink() or not q.is_file() or q.stat().st_size>limit:
                    raise ValueError("Fitxer no admès.")
            m=verifica_directori(p)
            t=data_iso(m["recuperat_utc"])
            if t>ara:
                raise ValueError("Captura futura.")
            valides.append((t,m))
        except (OSError,ValueError,TypeError,KeyError,ParseError):
            invalides+=1
    darrera=None
    estat="sense_captura"
    if valides:
        t,m=max(valides,key=lambda x:x[0])
        estat="captura_recent" if ara-t<CACHE else "captura_antiga"
        darrera={k:m[k] for k in ("font","url","recuperat_utc","sha256","bytes","indicadors")}
        darrera["edat_hores"]=round((ara-t).total_seconds()/3600,2)
    elif invalides:
        estat="captures_invalides"
    return {"estat":estat,"captures_valides":len(valides),"captures_invalides":invalides,
            "darrera":darrera}

def estat_local(arrel=None,*,ara=None):
    """Punt de lectura per a la web; mai no inicia una descàrrega."""
    arrel=arrel if arrel is not None else os.environ.get("SOBIRANIA_MAGATZEM")
    if not arrel:
        return {"estat":"no_configurat","captures_valides":0,"captures_invalides":0,"darrera":None,
                "darrer_intent":None,"publicacio":False}
    try:
        x=inventari(arrel,ara=ara)
        x["darrer_intent"]=llegir_estat(Path(arrel))
        x["publicacio"]=False
        return x
    except (OSError,ValueError,TypeError,KeyError,ParseError):
        return {"estat":"error_magatzem","captures_valides":0,"captures_invalides":0,
                "darrera":None,"darrer_intent":None,"publicacio":False}

def actualitza(arrel,*,obte=descarrega,ara=None):
    """Operació local explícita; un intent com a màxim cada 24 h per magatzem."""
    ara=ara or ara_utc()
    if ara.utcoffset()!=timedelta(0):
        raise ValueError("Cal una data UTC.")
    arrel=Path(arrel)
    arrel.mkdir(parents=True,exist_ok=True)
    if arrel.is_symlink():
        raise ValueError("Magatzem no admès.")
    bloqueig=arrel/".actualitzacio.lock"
    try:
        fd=os.open(bloqueig,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600)
    except FileExistsError:
        return {"resultat":"ocupat","estat_local":estat_local(arrel,ara=ara)}
    os.close(fd)
    try:
        estat=inventari(arrel,ara=ara)
        intent=llegir_estat(arrel)
        if estat["estat"]=="captura_recent":
            resultat="reutilitzada"
        elif intent and ara-data_iso(intent["instant"])<CACHE:
            resultat="interval_minim"
        elif estat["captures_valides"]+estat["captures_invalides"]>=MAX_CAPTURES:
            resultat="limit_magatzem"
        else:
            # Persisteix l'intent abans de fer xarxa: també limita després d'una fallada.
            desa_estat(arrel,ara,"iniciat")
            dest=arrel/ara.strftime("idescat-%Y%m%dT%H%M%S%fZ")
            try:
                captura(dest,obte=obte,ara=ara)
                resultat="correcte"
            except HTTPError as e:
                resultat="servei_no_disponible" if e.code in (429,503) else "error_http"
            except (URLError,TimeoutError):
                resultat="error_connexio"
            except (OSError,ValueError,TypeError,KeyError,ParseError):
                resultat="error_validacio"
            desa_estat(arrel,ara,resultat)
        return {"resultat":resultat,"estat_local":estat_local(arrel,ara=ara)}
    finally:
        bloqueig.unlink()

def main():
    parser=argparse.ArgumentParser(description="Magatzem local d'instantànies en quarantena")
    parser.add_argument("--directori",required=True,type=Path)
    parser.add_argument("--actualitza",action="store_true")
    parser.add_argument("--accepto-condicions",action="store_true")
    args=parser.parse_args()
    if args.actualitza and not args.accepto_condicions:
        parser.error("Cal revisar i acceptar les condicions abans de fer xarxa.")
    x=actualitza(args.directori) if args.actualitza else estat_local(args.directori)
    print(json.dumps(x,ensure_ascii=False,indent=2))
    if args.actualitza and x["resultat"] not in ("correcte","reutilitzada"):
        raise SystemExit(1)

if __name__=="__main__":
    main()

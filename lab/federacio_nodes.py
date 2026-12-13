"""Laboratori multinode Docker, no distribuïble. Configuració efímera i tancada."""
import argparse
import json
import os
import shutil
import socket
import tempfile
from pathlib import Path
from sobirania import confianca,identitat,intercanvi,recepcio,registre
from sobirania.generatiu import objecte_sense_duplicats
from lab.federacio_mtls import (certificats,context,empremta_cert,comprova_peer,
                               envia,rep,sobre,TIMEOUT)

D=Path("/node")
R=Path("/estat")
PORT=18760

def prepara(root):
    os.umask(0o077)
    with tempfile.TemporaryDirectory() as t:
        d=Path(t);certificats(d)
        doc=d/"documental";id=identitat.genera(doc)
        for n in ("emissor","receptor","altre","estat"):
            (root/n).mkdir(mode=0o700)
        for n in ("emissor","receptor","altre"):
            for p in ("ca.pem",n+".pem",n+".key"):
                shutil.copyfile(d/p,root/n/p)
        a,b,c=root/"emissor",root/"receptor",root/"altre"
        shutil.copyfile(doc/"privada.pem",a/"privada.pem")
        for p in (a,c):
            (p/"pin.txt").write_text(empremta_cert(d,"receptor"))
        (b/"pin.txt").write_text(empremta_cert(d,"emissor"))
        (b/"id.txt").write_text(id)
        confianca.autoritza(root/"estat",(doc/"publica.der").read_bytes(),id)
        x=intercanvi.crea();z=identitat.signa(x,a/"privada.pem")
        (a/"paquet.json").write_bytes(intercanvi.bytes_json(x))
        (a/"signatura.json").write_text(json.dumps(z))
        # L'altre client només rep el paquet signat, no la clau documental.
        for p in ("paquet.json","signatura.json"):
            shutil.copyfile(a/p,c/p)

def imprimeix(x):
    print("RESULTAT "+json.dumps(x,ensure_ascii=False,sort_keys=True),flush=True)

def receptor():
    fase="inici"
    try:
        c=context(D,"receptor",True)
        with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as listener:
            listener.bind(("0.0.0.0",PORT));listener.listen(1);listener.settimeout(TIMEOUT+10)
            print("PREPARAT",flush=True)
            fase="connexio"
            raw,_=listener.accept()
            with raw:
                raw.settimeout(TIMEOUT)
                fase="tls"
                with c.wrap_socket(raw,server_side=True) as s:
                    fase="pin_client";comprova_peer(s,(D/"pin.txt").read_text())
                    fase="trama"
                    z=json.loads(rep(s).decode("utf-8"),object_pairs_hook=objecte_sense_duplicats)
                    intercanvi.claus(z,{"paquet","signatura"})
                    fase="identitat_documental"
                    if not isinstance(z["signatura"],dict) or z["signatura"].get("id_clau")!=(D/"id.txt").read_text():
                        raise ValueError("Identitat no vinculada.")
                    fase="recepcio"
                    x=intercanvi.llegeix(intercanvi.bytes_json(z["paquet"]))
                    r=recepcio.recepcio(R,x,z["signatura"])
                    assert not r["observacio_registrada"] and not r["importat"] and not r["publicat"]
                    v={"correcte":True,"tls":s.version(),"estat":r["estat_recepcio"],
                       "elegible":r["elegible_registre"],"importat":False,"publicat":False}
                    envia(s,json.dumps(v).encode());imprimeix(v);return 0
    except (OSError,ValueError,TypeError,KeyError,RecursionError,registre.IntegritatError) as e:
        imprimeix({"correcte":False,"fase":fase,"tipus":type(e).__name__});return 2

def emissor(mode):
    try:
        nom="altre" if mode=="altre" else None if mode=="sense_certificat" else "emissor"
        c=context(D,nom)
        x=intercanvi.llegeix((D/"paquet.json").read_bytes())
        z=json.loads((D/"signatura.json").read_text())
        if mode=="alterada":z["signatura"]="00"*64
        with socket.create_connection(("receptor",PORT),timeout=TIMEOUT) as raw:
            # La CA efímera anterior emet el nom localhost. El nom de xarxa
            # Docker només serveix per resoldre l'adreça; es fixa també el DER.
            with c.wrap_socket(raw,server_hostname="localhost") as s:
                comprova_peer(s,(D/"pin.txt").read_text())
                envia(s,sobre(x,z))
                v=json.loads(rep(s));imprimeix(v);return 0
    except (OSError,ValueError,TypeError,RecursionError) as e:
        imprimeix({"correcte":False,"tipus":type(e).__name__});return 2

def operador(mode):
    id=(D/"id.txt").read_text()
    if mode=="revoca":confianca.revoca(R,id);return 0
    # Fitxers lliurats explícitament a l'operador després de la primera prova.
    x=intercanvi.llegeix(Path("/paquet.json").read_bytes())
    z=json.loads(Path("/signatura.json").read_text())
    r=recepcio.recepcio(R,x,z,confirma=x["sha256_paquet"])
    assert r["observacio_registrada"] and not r["importat"] and not r["publicat"]
    return 0

def main():
    p=argparse.ArgumentParser()
    p.add_argument("accio",choices=["prepara","receptor","emissor","operador"])
    p.add_argument("mode",nargs="?",default="normal")
    a=p.parse_args()
    if a.accio=="prepara":prepara(Path("/dades"));return 0
    if a.accio=="receptor":return receptor()
    if a.accio=="emissor":return emissor(a.mode)
    return operador(a.mode)

if __name__=="__main__":
    raise SystemExit(main())

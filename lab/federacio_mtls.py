"""Laboratori efímer de dos nodes: TLS 1.3 mutu i inspecció documental.
Només loopback. No és un servei ni forma part del paquet de distribució.
"""
import hashlib
import json
import multiprocessing as mp
import os
import socket
import ssl
import struct
import tempfile
from pathlib import Path
from sobirania import confianca,identitat,intercanvi,recepcio,registre
from sobirania.generatiu import objecte_sense_duplicats

MAX_FRAME=intercanvi.MAX_BYTES+4096
TIMEOUT=8

def context(d,nom,servidor=False):
    c=ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER if servidor else ssl.PROTOCOL_TLS_CLIENT)
    c.minimum_version=ssl.TLSVersion.TLSv1_3
    c.maximum_version=ssl.TLSVersion.TLSv1_3
    c.verify_mode=ssl.CERT_REQUIRED
    c.load_verify_locations(cafile=str(d/"ca.pem"))
    if nom is not None:
        c.load_cert_chain(str(d/(nom+".pem")),str(d/(nom+".key")))
    if not servidor:c.check_hostname=True
    return c

def empremta_cert(d,nom):
    return hashlib.sha256(ssl.PEM_cert_to_DER_cert((d/(nom+".pem")).read_text())).hexdigest()

def comprova_peer(s,esperada):
    b=s.getpeercert(binary_form=True)
    if not b or hashlib.sha256(b).hexdigest()!=esperada:
        raise ValueError("Certificat de node no autoritzat.")

def exactes(s,n):
    out=bytearray()
    while len(out)<n:
        b=s.recv(min(65536,n-len(out)))
        if not b:raise ValueError("Trama incompleta.")
        out.extend(b)
    return bytes(out)

def envia(s,raw):
    if not 1<=len(raw)<=MAX_FRAME:raise ValueError("Mida no admesa.")
    s.sendall(struct.pack("!I",len(raw))+raw)

def rep(s):
    n=struct.unpack("!I",exactes(s,4))[0]
    if not 1<=n<=MAX_FRAME:raise ValueError("Mida no admesa.")
    return exactes(s,n)

def sobre(x,z):
    return json.dumps({"paquet":x,"signatura":z},ensure_ascii=False,allow_nan=False,
                      sort_keys=True,separators=(",",":")).encode()

def receptor(pipe,d,ruta_registre,pin_client,id_documental):
    fase="inici"
    try:
        c=context(d,"receptor",True)
        with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as listener:
            listener.bind(("127.0.0.1",0));listener.listen(1);listener.settimeout(TIMEOUT)
            pipe.send({"port":listener.getsockname()[1]})
            fase="connexio"
            raw,_=listener.accept()
            with raw:
                raw.settimeout(TIMEOUT)
                fase="tls"
                with c.wrap_socket(raw,server_side=True) as s:
                    fase="pin_client"
                    comprova_peer(s,pin_client)
                    fase="trama"
                    z=json.loads(rep(s).decode("utf-8"),object_pairs_hook=objecte_sense_duplicats)
                    intercanvi.claus(z,{"paquet","signatura"})
                    fase="identitat_documental"
                    if not isinstance(z["signatura"],dict) or z["signatura"].get("id_clau")!=id_documental:
                        raise ValueError("Identitat documental no vinculada.")
                    fase="recepcio"
                    x=intercanvi.llegeix(intercanvi.bytes_json(z["paquet"]))
                    r=recepcio.recepcio(ruta_registre,x,z["signatura"])
                    assert not r["observacio_registrada"] and not r["importat"] and not r["publicat"]
                    resposta={"estat":r["estat_recepcio"],"elegible":r["elegible_registre"],
                              "observacio_registrada":False,"importat":False,"publicat":False}
                    envia(s,json.dumps(resposta).encode())
                    pipe.send({"correcte":True,"tls":s.version(),"resposta":resposta})
    except (OSError,ValueError,TypeError,KeyError,RecursionError,registre.IntegritatError) as e:
        pipe.send({"correcte":False,"fase":fase,"tipus":type(e).__name__})
    finally:pipe.close()

def transaccio(d,ruta_registre,id_doc,raw,*,nom="emissor",pin_servidor=None,mida_falsa=False):
    ctx=mp.get_context("spawn")
    parent,child=ctx.Pipe(duplex=False)
    p=ctx.Process(target=receptor,args=(child,d,ruta_registre,empremta_cert(d,"emissor"),id_doc))
    p.start();child.close()
    resposta=None;error_client=None
    try:
        if not parent.poll(TIMEOUT):raise RuntimeError("Receptor no preparat.")
        inicial=parent.recv()
        if "port" not in inicial:raise RuntimeError("Receptor no iniciat.")
        try:
            c=context(d,nom)
            with socket.create_connection(("127.0.0.1",inicial["port"]),timeout=TIMEOUT) as sock:
                with c.wrap_socket(sock,server_hostname="localhost") as s:
                    comprova_peer(s,pin_servidor or empremta_cert(d,"receptor"))
                    if mida_falsa:s.sendall(struct.pack("!I",MAX_FRAME+1))
                    else:envia(s,raw)
                    resposta=json.loads(rep(s))
        except (OSError,ValueError) as e:error_client=type(e).__name__
        if not parent.poll(TIMEOUT+2):raise RuntimeError("Receptor sense resultat.")
        resultat=parent.recv()
        p.join(TIMEOUT)
        if p.exitcode!=0:raise RuntimeError("Procés receptor no finalitzat correctament.")
        return {"receptor":resultat,"resposta":resposta,"error_client":error_client}
    finally:
        parent.close()
        if p.is_alive():p.terminate()
        p.join()

def certificats(d):
    # CA i certificats de vida curta, exclusivament en directori temporal.
    o=identitat.ordre
    o("req","-new","-x509","-newkey","ed25519","-nodes","-days","1",
      "-subj","/CN=SobiranIA laboratori","-keyout",d/"ca.key","-out",d/"ca.pem",
      "-addext","basicConstraints=critical,CA:TRUE","-addext","keyUsage=critical,keyCertSign,cRLSign")
    for n,eku,serial in (("receptor","serverAuth",1),("emissor","clientAuth",2),("altre","clientAuth",3)):
        ext=d/(n+".ext")
        ext.write_text("basicConstraints=critical,CA:FALSE\nkeyUsage=critical,digitalSignature\n"
                       +"extendedKeyUsage="+eku+"\nsubjectAltName=DNS:localhost\n")
        o("req","-new","-newkey","ed25519","-nodes","-subj","/CN="+n,
          "-keyout",d/(n+".key"),"-out",d/(n+".csr"))
        o("x509","-req","-in",d/(n+".csr"),"-CA",d/"ca.pem","-CAkey",d/"ca.key",
          "-set_serial",str(serial),"-days","1","-extfile",ext,"-out",d/(n+".pem"))

def main():
    os.umask(0o077)
    resultats=[]
    def cas(nom,cond):
        if not cond:raise AssertionError(nom)
        resultats.append(nom)
        print("SUPERAT:",nom,flush=True)
    with tempfile.TemporaryDirectory(prefix="sobirania-mtls-") as t:
        d=Path(t);certificats(d)
        emissor=d/"emissor-doc";altre=d/"altre-doc"
        id_doc=identitat.genera(emissor);id_altre=identitat.genera(altre)
        r=d/"registre-receptor";confianca.inicia(r)
        confianca.autoritza(r,(emissor/"publica.der").read_bytes(),id_doc)
        confianca.autoritza(r,(altre/"publica.der").read_bytes(),id_altre)
        x=intercanvi.crea();z=identitat.signa(x,emissor/"privada.pem")
        raw=sobre(x,z)
        def prova(**kw):return transaccio(d,r,id_doc,raw,**kw)
        a=prova()
        cas("mtls_tls13_i_signatura",a["receptor"].get("tls")=="TLSv1.3" and a["resposta"]==a["receptor"]["resposta"]
            and a["resposta"]["estat"]=="primera_observacio")
        cas("inspeccio_sense_persistencia",not (r/(id_doc+recepcio.SUFIX)).exists())
        a=prova(nom=None)
        cas("sense_certificat_client",not a["receptor"]["correcte"] and a["receptor"]["fase"]=="tls")
        a=prova(nom="altre")
        cas("certificat_CA_valid_pero_no_fixat",not a["receptor"]["correcte"] and a["receptor"]["fase"]=="pin_client")
        a=prova(pin_servidor="0"*64)
        cas("servidor_no_fixat",a["error_client"] is not None and not a["receptor"]["correcte"])
        a=prova(mida_falsa=True)
        cas("trama_excessiva",not a["receptor"]["correcte"] and a["receptor"]["fase"]=="trama")
        a=transaccio(d,r,id_doc,sobre(x,dict(z,signatura="00"*64)))
        cas("signatura_alterada",not a["receptor"]["correcte"] and a["receptor"]["fase"]=="recepcio")
        a=transaccio(d,r,id_doc,sobre(x,identitat.signa(x,altre/"privada.pem")))
        cas("clau_documental_aliena_autoritzada",not a["receptor"]["correcte"] and a["receptor"]["fase"]=="identitat_documental")
        cas("errors_sense_persistencia",not (r/(id_doc+recepcio.SUFIX)).exists())
        # Confirmació local explícita de l'operador del laboratori, no via TLS.
        assert recepcio.recepcio(r,x,z,confirma=x["sha256_paquet"])["observacio_registrada"]
        a=prova()
        cas("repeticio_detectada",a["resposta"]["estat"]=="repeticio" and not a["resposta"]["elegible"])
        confianca.revoca(r,id_doc)
        a=prova()
        cas("revocacio_documental",not a["receptor"]["correcte"] and a["receptor"]["fase"]=="recepcio")
        print(json.dumps({"grups_superats":len(resultats),"grups":resultats,
                          "transport":"TLSv1.3 mTLS loopback","processos_independents":True,
                          "claus_efimeres":True,"publicat":False,"importat":False},ensure_ascii=False))
    return 0

if __name__=="__main__":
    raise SystemExit(main())

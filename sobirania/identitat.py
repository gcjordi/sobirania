"""Signatures documentals Ed25519 fora de línia; cap confiança automàtica."""
import argparse
import hashlib
import json
import os
import re
import stat
import subprocess
import tempfile
from pathlib import Path
from . import intercanvi,registre
from .generatiu import objecte_sense_duplicats

OPENSSL="/usr/bin/openssl"
PREFIX=bytes.fromhex("302a300506032b6570032100")
FORMAT="sobirania-signatura-1"
DOMINI=b"SobiranIA/corpus/Ed25519/v1\x00"
MAX_CLAU=4096
MAX_SIGNATURA=2048

def ordre(*args):
    # Executable fix, sense shell ni configuració OpenSSL heretada.
    r=subprocess.run([OPENSSL,*map(str,args)],stdin=subprocess.DEVNULL,
                     stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=10,
                     env={"PATH":"/usr/bin:/bin","OPENSSL_CONF":"/dev/null","LANG":"C"})
    if r.returncode:raise ValueError("Operació criptogràfica no acceptada.")
    return r.stdout

def llegeix(path,limit,privada=False):
    fd=os.open(path,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK)
    with os.fdopen(fd,"rb") as h:
        s=os.fstat(h.fileno())
        if not stat.S_ISREG(s.st_mode) or (privada and (s.st_uid!=os.getuid() or s.st_mode&0o077)):
            raise ValueError("Fitxer o permisos no admesos.")
        b=h.read(limit+1)
    if not 1<=len(b)<=limit:raise ValueError("Mida no admesa.")
    return b

def escriu(path,b,mode=0o600):
    fd=os.open(path,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,mode)
    with os.fdopen(fd,"wb") as h:h.write(b)

def id_clau(pub):
    if not isinstance(pub,bytes) or len(pub)!=44 or not pub.startswith(PREFIX):
        raise ValueError("Cal una clau pública Ed25519 DER SPKI.")
    return hashlib.sha256(pub).hexdigest()

def genera(directori):
    d=Path(directori)
    d.mkdir(mode=0o700,parents=False,exist_ok=False)
    privada=ordre("genpkey","-algorithm","ED25519")
    escriu(d/"privada.pem",privada)
    pub=ordre("pkey","-in",d/"privada.pem","-pubout","-outform","DER")
    ident=id_clau(pub)
    escriu(d/"publica.der",pub)
    return ident

def missatge(meta):
    return DOMINI+json.dumps(meta,sort_keys=True,separators=(",",":"),ensure_ascii=True,allow_nan=False).encode("ascii")

def metadades(paquet,pub):
    intercanvi.valida(paquet)
    return {"format":FORMAT,"algorisme":"Ed25519","id_clau":id_clau(pub),
            "sha256_paquet":paquet["sha256_paquet"]}

def signa(paquet,privada):
    b=llegeix(privada,MAX_CLAU,privada=True)
    with tempfile.TemporaryDirectory(prefix="sobirania-signa-") as tmp:
        d=Path(tmp);k=d/"k.pem";m=d/"m";s=d/"s"
        escriu(k,b)
        pub=ordre("pkey","-in",k,"-pubout","-outform","DER")
        meta=metadades(paquet,pub)
        escriu(m,missatge(meta))
        ordre("pkeyutl","-sign","-rawin","-inkey",k,"-in",m,"-out",s)
        sig=llegeix(s,64)
        if len(sig)!=64:raise ValueError("Signatura incorrecta.")
    return dict(meta,signatura=sig.hex())

def verifica(paquet,signatura,pub):
    meta=metadades(paquet,pub)
    intercanvi.claus(signatura,set(meta)|{"signatura"})
    if any(signatura[k]!=v for k,v in meta.items()):
        raise ValueError("Metadades de signatura discrepants.")
    sig=signatura["signatura"]
    if not isinstance(sig,str) or not re.fullmatch(r"[a-f0-9]{128}",sig):
        raise ValueError("Signatura no admesa.")
    with tempfile.TemporaryDirectory(prefix="sobirania-verifica-") as tmp:
        d=Path(tmp);k=d/"pub.der";m=d/"m";s=d/"s"
        escriu(k,pub);escriu(m,missatge(meta));escriu(s,bytes.fromhex(sig))
        ordre("pkeyutl","-verify","-rawin","-pubin","-keyform","DER","-inkey",k,"-in",m,"-sigfile",s)
    return {"signatura_valida":True,"id_clau":meta["id_clau"],
            "sha256_paquet":meta["sha256_paquet"],"clau_confiada_per_operador":False,
            "identitat_institucional_acreditada":False,"importat":False,"publicat":False,
            "avis":"Signatura vàlida respecte de la clau pública aportada. No acredita la identitat del titular, confiança, vigència o aprovació editorial."}

def main():
    p=argparse.ArgumentParser(description="Identitat criptogràfica local de SobiranIA")
    sub=p.add_subparsers(dest="accio",required=True)
    g=sub.add_parser("genera");g.add_argument("directori")
    s=sub.add_parser("signa");s.add_argument("paquet");s.add_argument("privada");s.add_argument("sortida")
    v=sub.add_parser("verifica");v.add_argument("paquet");v.add_argument("signatura");v.add_argument("publica")
    a=p.parse_args()
    try:
        if a.accio=="genera":
            r={"id_clau":genera(a.directori),"clau_local":True}
        else:
            x=intercanvi.llegeix(llegeix(a.paquet,intercanvi.MAX_BYTES))
            if a.accio=="signa":
                z=signa(x,a.privada)
                escriu(a.sortida,(json.dumps(z,sort_keys=True)+"\n").encode())
                r={"id_clau":z["id_clau"],"sha256_paquet":z["sha256_paquet"],"signat":True}
            else:
                z=json.loads(llegeix(a.signatura,MAX_SIGNATURA).decode("utf-8"),object_pairs_hook=objecte_sense_duplicats)
                r=verifica(x,z,llegeix(a.publica,44))
        print(json.dumps(r,ensure_ascii=False,indent=2));return 0
    except (OSError,ValueError,TypeError,registre.IntegritatError,RecursionError,subprocess.TimeoutExpired):
        print("Operació d'identitat no acceptada.");return 1

if __name__=="__main__":
    raise SystemExit(main())

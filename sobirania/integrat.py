"""Integració comptable de demografia, serveis i fiscalitat, amb hipòtesis fictícies."""
import hashlib
import json
from decimal import Decimal, localcontext
from . import demografia, fiscal
from .laboratori import numero, claus, q, s, serialitza

METODE="integrat-serveis-1"
GRUPS=demografia.GRUPS
SECTORS=("salut","educacio","proteccio_social")
HIP={"salut_eur_per_grup","educacio_eur_per_jove","proteccio_eur_per_gran"}
MILIO=Decimal(1000000)

def costos(grups,hip):
    """Proxies de despesa real anual, no demanda efectiva de serveis."""
    return {"salut":q(sum(Decimal(grups[g])*hip["salut_eur_per_grup"][g] for g in GRUPS)/MILIO),
            "educacio":q(Decimal(grups["0_14"])*hip["educacio_eur_per_jove"]/MILIO),
            "proteccio_social":q(Decimal(grups["65_79"]+grups["80_mes"])*hip["proteccio_eur_per_gran"]/MILIO)}

def normalitza(data):
    claus(data,{"demografia","fiscal","serveis"})
    db,dn,dh=demografia.normalitza(data["demografia"])
    fb,fn,fh=fiscal.normalitza(data["fiscal"])
    if dn!=fn:
        raise ValueError("Els horitzons dels dos models han de coincidir (1–15 anys).")
    h=data["serveis"]
    claus(h,HIP)
    claus(h["salut_eur_per_grup"],set(GRUPS))
    serveis={"salut_eur_per_grup":{g:numero(h["salut_eur_per_grup"][g],0,100000) for g in GRUPS},
             "educacio_eur_per_jove":numero(h["educacio_eur_per_jove"],0,100000),
             "proteccio_eur_per_gran":numero(h["proteccio_eur_per_gran"],0,100000)}
    inicial=costos(db,serveis)
    residual=fb["despesa_primaria"]-sum(inicial.values())
    if residual<0:
        raise ValueError("El cost inicial dels serveis supera la despesa primària inicial.")
    return db,dn,dh,fb,fh,serveis,residual

def trajectoria(db,n,dh,fb,fh,serveis,residual):
    demo=demografia.trajectoria(db,n,dh)
    real=[]
    detalls=[]
    altres=residual
    for t,d in enumerate(demo):
        if t:
            altres=q(altres*(1+fh["creixement_despesa_real"]/100))
        c=costos(d["grups"],serveis)
        total=sum(c.values())+altres
        real.append(total)
        detalls.append({"costos_serveis_reals_meur":{k:s(v) for k,v in c.items()},
                        "altres_despeses_reals_meur":s(altres),
                        "total_serveis_reals_meur":s(sum(c.values())),
                        "despesa_primaria_real_meur":s(total)})
    fisc=fiscal.trajectoria(fb,n,fh,despesa_real_anual=real)
    return [{"any":t,"demografia":d,"serveis":c,"fiscal":f} for t,(d,c,f) in enumerate(zip(demo,detalls,fisc))]

def simula_integrat(data):
    with localcontext() as ctx:
        ctx.prec=40
        db,n,dh,fb,fh,serveis,residual=normalitza(data)
        entrades=serialitza({"anys":n,"base_demografica":db,"base_fiscal":fb,"hipotesis_demografiques":dh,
                             "hipotesis_fiscals":fh,"serveis":serveis})
        material={"metode":METODE,"entrades":entrades}
        digest=hashlib.sha256(json.dumps(material,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()).hexdigest()
        resultats={k:trajectoria(db,n,dh[k],fb,fh[k],serveis,residual) for k in ("a","b")}
        a,b=(resultats[k][-1] for k in ("a","b"))
        dif={"poblacio_total":b["demografia"]["poblacio_total"]-a["demografia"]["poblacio_total"],
             "serveis":{k:s(Decimal(b["serveis"]["costos_serveis_reals_meur"][k])-Decimal(a["serveis"]["costos_serveis_reals_meur"][k])) for k in SECTORS},
             "fiscal":fiscal.diferencia(a["fiscal"],b["fiscal"],fiscal.METRIQUES)}
        return {"tipus":"simulació fictícia","metode":METODE,"dades_oficials":False,"inferencies_llm":0,
                "sha256_hipotesis":digest,"entrades":entrades,"peticio_reproduible":json.loads(json.dumps(data,allow_nan=False)),
                "altres_despeses_inicials_meur":s(residual),"resultats":resultats,"diferencia_final_b_menys_a":dif,
                "avis":"Escenari comptable fictici, no previsió ni estimació de necessitats efectives. Costos anuals reals per persona constants, comuns a A i B; població a final d'any com a aproximació. Educació usa 0–14 i protecció social 65+ com a proxies, no elegibilitat ni cobertura. Les altres despeses creixen a la taxa real fiscal. El PIB és exogen i no depèn causalment de la demografia. No s'infereixen places, personal, prestacions, qualitat, solvència ni recomanacions. Es mantenen les limitacions dels models demogràfic i fiscal."}

def exemple_integrat():
    d=demografia.exemple_demografia()
    f=fiscal.exemple_fiscal()
    d["anys"]=f["anys"]
    return {"demografia":d,"fiscal":f,"serveis":{"salut_eur_per_grup":{"0_14":1000,"15_64":1500,"65_79":3000,"80_mes":6000},
            "educacio_eur_per_jove":5000,"proteccio_eur_per_gran":8000}}

"""Simulació plurianual fictícia, determinista i sense dades externes."""
import hashlib
import json
from decimal import Decimal, ROUND_HALF_UP, localcontext

METODE="pressupost-plurianual-1"
CATEGORIES=("salut","educacio","proteccio_social","infraestructures","altres")
CENT=Decimal("0.01")
BASE={"pib","poblacio","ingressos","despeses"}
HIPOTESIS={"creixement_pib","creixement_poblacio","pressio_ingressos","creixement_despeses","repartiment"}

def numero(v,mi,ma):
    if type(v) not in (int,float):
        raise ValueError("Cal un valor numèric.")
    d=Decimal(str(v))
    if not d.is_finite() or not Decimal(str(mi))<=d<=Decimal(str(ma)):
        raise ValueError("Valor fora del rang admès.")
    if d != d.quantize(CENT,rounding=ROUND_HALF_UP):
        raise ValueError("Màxim de dos decimals.")
    return d

def claus(obj,esperades):
    if not isinstance(obj,dict) or set(obj)!=esperades:
        raise ValueError("Camps de l'escenari incorrectes.")

def q(d):
    return d.quantize(CENT,rounding=ROUND_HALF_UP)

def s(d):
    # Decimal fix de dos dígits: no confondre valors mostrats amb flotants.
    return format(q(d),".2f")

def normalitza(data):
    claus(data,{"base","anys","escenaris"})
    b=data["base"]
    claus(b,BASE)
    base={"pib":numero(b["pib"],1,10000000),
          "poblacio":numero(b["poblacio"],1000,100000000),
          "ingressos":numero(b["ingressos"],0,10000000),
          "despeses":numero(b["despeses"],0,10000000)}
    if base["poblacio"]!=base["poblacio"].to_integral_value():
        raise ValueError("La població inicial ha de ser entera.")
    anys=data["anys"]
    if type(anys) is not int or not 1<=anys<=15:
        raise ValueError("Horitzó d'entre un i quinze anys.")
    esc=data["escenaris"]
    claus(esc,{"a","b"})
    hip={}
    for k,h in esc.items():
        claus(h,HIPOTESIS)
        r=h["repartiment"]
        claus(r,set(CATEGORIES))
        r={c:numero(r[c],0,100) for c in CATEGORIES}
        if sum(r.values())!=100:
            raise ValueError("El repartiment de despesa ha de sumar 100%.")
        hip[k]={"creixement_pib":numero(h["creixement_pib"],-20,20),
                "creixement_poblacio":numero(h["creixement_poblacio"],-10,10),
                "pressio_ingressos":numero(h["pressio_ingressos"],0,100),
                "creixement_despeses":numero(h["creixement_despeses"],-20,20),
                "repartiment":r}
    return base,anys,hip

def repartiment(despeses,r):
    # Distribució en cèntims de M€: mètode de les restes majors.
    unitats=int(despeses*100)
    ideals={c:Decimal(unitats)*r[c]/100 for c in CATEGORIES}
    parts={c:int(ideals[c]) for c in CATEGORIES}
    sobrants=unitats-sum(parts.values())
    ordre=sorted(CATEGORIES,key=lambda c:(-(ideals[c]-parts[c]),CATEGORIES.index(c)))
    for c in ordre[:sobrants]:
        parts[c]+=1
    return {c:s(Decimal(parts[c])/100) for c in CATEGORIES}

def fila(any_,pib,pop,ing,des,acumulat,assignacio):
    saldo=ing-des
    return {"any":any_,"pib_meur":s(pib),"poblacio":int(pop),"ingressos_meur":s(ing),
            "despeses_meur":s(des),"saldo_meur":s(saldo),"saldo_pib_pct":s(saldo/pib*100),
            "saldo_acumulat_meur":s(acumulat),
            "pib_per_habitant_eur":s(pib*1000000/pop),
            "despesa_per_habitant_eur":s(des*1000000/pop),
            "assignacio_meur":assignacio}

def trajectoria(b,anys,h):
    pib,pop,ing,des=(b[k] for k in ("pib","poblacio","ingressos","despeses"))
    acumulat=Decimal(0)
    # Any zero comú: sense assignar una composició de despesa no introduïda.
    files=[fila(0,pib,pop,ing,des,acumulat,None)]
    for n in range(1,anys+1):
        pib=q(pib*(1+h["creixement_pib"]/100))
        pop=(pop*(1+h["creixement_poblacio"]/100)).quantize(Decimal(1),rounding=ROUND_HALF_UP)
        if pib<=0 or pop<=0:
            raise ValueError("PIB o població no positius en la trajectòria.")
        ing=q(pib*h["pressio_ingressos"]/100)
        des=q(des*(1+h["creixement_despeses"]/100))
        acumulat+=ing-des
        files.append(fila(n,pib,pop,ing,des,acumulat,repartiment(des,h["repartiment"])))
    return files

def serialitza(x):
    if isinstance(x,Decimal): return s(x)
    if isinstance(x,dict): return {k:serialitza(v) for k,v in x.items()}
    return x

def simula(data):
    with localcontext() as ctx:
        ctx.prec=40
        base,anys,hip=normalitza(data)
        entrades=serialitza({"base":base,"anys":anys,"escenaris":hip})
        material={"metode":METODE,"entrades":entrades}
        digest=hashlib.sha256(json.dumps(material,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()).hexdigest()
        resultats={k:trajectoria(base,anys,hip[k]) for k in ("a","b")}
        a,b=(resultats[k][-1] for k in ("a","b"))
        diferencia={k:s(Decimal(str(b[k]))-Decimal(str(a[k]))) for k in (
            "pib_meur","poblacio","ingressos_meur","despeses_meur","saldo_meur","saldo_pib_pct",
            "saldo_acumulat_meur","pib_per_habitant_eur","despesa_per_habitant_eur")}
        return {"tipus":"simulació fictícia","metode":METODE,"sha256_hipotesis":digest,
                "entrades":entrades,"resultats":resultats,"diferencia_final_b_menys_a":diferencia,
                "dades_oficials":False,"inferencies_llm":0,
                "avis":"Escenaris ficticis, no previsions. PIB i despesa nominals; sense inflació separada, deute, interessos, comportament fiscal ni causalitat. El saldo acumulat exclou l'any zero i no és deute públic."}

def exemple():
    return {"base":{"pib":320000,"poblacio":8000000,"ingressos":85000,"despeses":82000},"anys":5,
            "escenaris":{"a":{"creixement_pib":3,"creixement_poblacio":0.5,"pressio_ingressos":27,
                        "creixement_despeses":3,"repartiment":{"salut":25,"educacio":20,"proteccio_social":25,"infraestructures":10,"altres":20}},
                        "b":{"creixement_pib":2,"creixement_poblacio":1,"pressio_ingressos":26,
                        "creixement_despeses":4,"repartiment":{"salut":28,"educacio":20,"proteccio_social":27,"infraestructures":8,"altres":17}}}}

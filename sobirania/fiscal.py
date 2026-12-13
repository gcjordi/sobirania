"""Model fiscal comptable, fictici i sense connexions externes."""
import hashlib
import json
from decimal import Decimal, localcontext
from .laboratori import numero, claus, q, s, serialitza

METODE="fiscal-real-1"
RANGS={"creixement_real":(-20,20),"inflacio":(-5,20),
       "creixement_despesa_real":(-20,20),"ingressos_pib":(0,100),
       "interes":(0,25)}
BASE={"pib","despesa_primaria","deute","reserves"}
METRIQUES=("pib_nominal_meur","pib_real_meur","deute_meur","reserves_meur",
           "deute_pib_pct","interessos_meur","saldo_meur","saldo_primari_meur",
           "despesa_primaria_real_meur")

def normalitza(data):
    claus(data,{"base","anys","escenaris"})
    claus(data["base"],BASE)
    b={k:numero(data["base"][k],100 if k=="pib" else 0,10000000) for k in sorted(BASE)}
    n=data["anys"]
    if type(n) is not int or not 1<=n<=15:
        raise ValueError("Horitzó d'entre un i quinze anys.")
    claus(data["escenaris"],{"a","b"})
    hip={}
    for k in ("a","b"):
        h=data["escenaris"][k]
        claus(h,set(RANGS))
        hip[k]={v:numero(h[v],*limits) for v,limits in RANGS.items()}
    return b,n,hip

def trajectoria(b,n,h,*,despesa_real_anual=None):
    # Ús intern del model integrat; el mètode fiscal-real-1 conserva el comportament.
    if despesa_real_anual is not None and (len(despesa_real_anual)!=n+1 or despesa_real_anual[0]!=b['despesa_primaria'] or any(not isinstance(v,Decimal) or not v.is_finite() or v<0 or v!=q(v) for v in despesa_real_anual)):
        raise ValueError('Trajectòria de despesa real incompatible.')
    pib_real=b["pib"]
    despesa_real=b["despesa_primaria"]
    deute=b["deute"]
    reserves=b["reserves"]
    preus=Decimal(1)
    # Any zero: existències i nivells inicials, no fluxos anuals inventats.
    files=[{"any":0,"pib_nominal_meur":s(pib_real),"pib_real_meur":s(pib_real),
            "index_preus":s(100*preus),"despesa_primaria_real_meur":s(despesa_real),
            "despesa_primaria_meur":s(despesa_real),"deute_meur":s(deute),
            "reserves_meur":s(reserves),"deute_pib_pct":s(100*deute/pib_real),
            "ingressos_meur":None,"interessos_meur":None,"saldo_primari_meur":None,
            "saldo_meur":None,"nou_deute_meur":None,"amortitzacio_meur":None,
            "us_reserves_meur":None,"aportacio_reserves_meur":None}]
    for t in range(1,n+1):
        preus*=1+h["inflacio"]/100
        pib_real=q(pib_real*(1+h["creixement_real"]/100))
        despesa_real=(q(despesa_real*(1+h["creixement_despesa_real"]/100)) if despesa_real_anual is None else despesa_real_anual[t])
        pib=q(pib_real*preus)
        dp=q(despesa_real*preus)
        if pib<=0:
            raise ValueError("PIB nominal no positiu.")
        ingressos=q(pib*h["ingressos_pib"]/100)
        interessos=q(deute*h["interes"]/100)
        primari=ingressos-dp
        saldo=primari-interessos
        nou=amortitzacio=us=aportacio=Decimal(0)
        if saldo<0:
            us=min(reserves,-saldo)
            nou=-saldo-us
            reserves-=us
            deute+=nou
        else:
            amortitzacio=min(deute,saldo)
            aportacio=saldo-amortitzacio
            deute-=amortitzacio
            reserves+=aportacio
        files.append({"any":t,"pib_nominal_meur":s(pib),"pib_real_meur":s(pib_real),
            "index_preus":s(100*preus),"despesa_primaria_real_meur":s(despesa_real),
            "despesa_primaria_meur":s(dp),"ingressos_meur":s(ingressos),
            "interessos_meur":s(interessos),"saldo_primari_meur":s(primari),
            "saldo_meur":s(saldo),"deute_meur":s(deute),"reserves_meur":s(reserves),
            "deute_pib_pct":s(100*deute/pib),"nou_deute_meur":s(nou),
            "amortitzacio_meur":s(amortitzacio),"us_reserves_meur":s(us),
            "aportacio_reserves_meur":s(aportacio)})
    return files

def diferencia(a,b,metriques):
    return {k:s(Decimal(b[k])-Decimal(a[k])) for k in metriques}

def sensibilitat(b,n,h,central):
    # Variació unilateral d'un punt percentual, no distribució probabilística.
    sortida=[]
    for k,(mi,ma) in RANGS.items():
        for canvi in (-1,1):
            v=h[k]+canvi
            if not mi<=v<=ma:
                sortida.append({"parametre":k,"canvi_pp":canvi,"estat":"fora_de_rang","diferencies":None})
                continue
            alt=trajectoria(b,n,dict(h,**{k:v}))[-1]
            sortida.append({"parametre":k,"canvi_pp":canvi,"estat":"calculat",
                            "valor_alternatiu_pct":s(v),
                            "diferencies":diferencia(central,alt,("deute_meur","deute_pib_pct","saldo_meur","pib_real_meur","reserves_meur"))})
    return sortida

def simula_fiscal(data):
    with localcontext() as ctx:
        ctx.prec=40
        b,n,h=normalitza(data)
        entrades=serialitza({"base":b,"anys":n,"escenaris":h})
        # Entrada numèrica original validada per poder reproduir la petició.
        reproduccio=json.loads(json.dumps(data,allow_nan=False))
        material={"metode":METODE,"entrades":entrades}
        digest=hashlib.sha256(json.dumps(material,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()).hexdigest()
        resultats={k:trajectoria(b,n,h[k]) for k in ("a","b")}
        finals={k:resultats[k][-1] for k in resultats}
        return {"tipus":"simulació fictícia","metode":METODE,"dades_oficials":False,
                "inferencies_llm":0,"sha256_hipotesis":digest,"entrades":entrades,
                "peticio_reproduible":reproduccio,"resultats":resultats,
                "diferencia_final_b_menys_a":diferencia(finals["a"],finals["b"],METRIQUES),
                "sensibilitat":{k:sensibilitat(b,n,h[k],finals[k]) for k in finals},
                "avis":"Escenari comptable fictici, no previsió. Inflació comuna com a deflactor simplificat; interessos sobre el deute inicial de cada any. No modela venciments, refinançament, rendiment de reserves, ajustos estoc-flux, resposta de l'economia ni sostenibilitat real del deute. La sensibilitat no és una probabilitat ni una recomanació."}

def exemple_fiscal():
    return {"base":{"pib":320000,"despesa_primaria":80000,"deute":100000,"reserves":5000},
            "anys":5,"escenaris":{
            "a":{"creixement_real":2,"inflacio":2,"creixement_despesa_real":2,"ingressos_pib":27,"interes":3},
            "b":{"creixement_real":1,"inflacio":3,"creixement_despesa_real":3,"ingressos_pib":26,"interes":5}}}

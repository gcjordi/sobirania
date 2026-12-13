"""Model demogràfic agregat fictici; no és una projecció oficial."""
import hashlib
import json
from decimal import Decimal, ROUND_HALF_UP, localcontext
from .laboratori import numero, claus, s, serialitza

METODE="demografia-grups-1"
GRUPS=("0_14","15_64","65_79","80_mes")
AMPLADES=(15,50,15)
HIP={"natalitat_mil","mortalitat_mil","migracio_neta"}

def enter(v,mi,ma):
    if type(v) is not int or not mi<=v<=ma:
        raise ValueError("Cal un nombre enter dins del rang admès.")
    return v

def arrodoneix(d):
    return int(d.quantize(Decimal(1),rounding=ROUND_HALF_UP))

def normalitza(data):
    claus(data,{"base","anys","escenaris"})
    claus(data["base"],set(GRUPS))
    b={k:enter(data["base"][k],0,100000000) for k in GRUPS}
    if not 1<=sum(b.values())<=100000000:
        raise ValueError("Població total inicial entre 1 i 100 milions.")
    n=enter(data["anys"],1,30)
    claus(data["escenaris"],{"a","b"})
    hip={}
    for k in ("a","b"):
        h=data["escenaris"][k]
        claus(h,HIP)
        claus(h["mortalitat_mil"],set(GRUPS))
        claus(h["migracio_neta"],set(GRUPS))
        hip[k]={"natalitat_mil":numero(h["natalitat_mil"],0,100),
            "mortalitat_mil":{g:numero(h["mortalitat_mil"][g],0,1000) for g in GRUPS},
            "migracio_neta":{g:enter(h["migracio_neta"][g],-1000000,1000000) for g in GRUPS}}
    return b,n,hip

def ratio(num,den):
    return s(Decimal(num)*100/den) if den else None

def fila(t,p,naixements=None,morts=None,migracio=None,transicions=None,canvi=None):
    total=sum(p.values())
    majors=p["65_79"]+p["80_mes"]
    actius=p["15_64"]
    return {"any":t,"grups":dict(p),"poblacio_total":total,
            "nascuts":naixements,"defuncions":sum(morts.values()) if morts is not None else None,
            "defuncions_per_grup":morts,"migracio_neta":sum(migracio.values()) if migracio is not None else None,
            "migracio_per_grup":migracio,"transicions":transicions,"canvi_total":canvi,
            "percentatge_65_mes":ratio(majors,total),
            "percentatge_80_mes":ratio(p["80_mes"],total),
            "dependencia_jove":ratio(p["0_14"],actius),
            "dependencia_gran":ratio(majors,actius),
            "dependencia_total":ratio(p["0_14"]+majors,actius)}

def trajectoria(base,n,h):
    p=dict(base)
    files=[fila(0,p)]
    for t in range(1,n+1):
        anterior=sum(p.values())
        naixements=arrodoneix(Decimal(anterior)*h["natalitat_mil"]/1000)
        morts={g:arrodoneix(Decimal(p[g])*h["mortalitat_mil"][g]/1000) for g in GRUPS}
        supervivents={g:p[g]-morts[g] for g in GRUPS}
        # Flux simultani: no permetre que una persona salti dos grups en un any.
        mov={GRUPS[i]:arrodoneix(Decimal(supervivents[GRUPS[i]])/a) for i,a in enumerate(AMPLADES)}
        seg=dict(supervivents)
        for i,g in enumerate(GRUPS[:-1]):
            seg[g]-=mov[g]
            seg[GRUPS[i+1]]+=mov[g]
        seg["0_14"]+=naixements
        for g in GRUPS:
            seg[g]+=h["migracio_neta"][g]
            if seg[g]<0:
                raise ValueError("La migració neta deixa un grup amb població negativa.")
        canvi=naixements-sum(morts.values())+sum(h["migracio_neta"].values())
        if sum(seg.values())!=anterior+canvi:
            raise ValueError("Incoherència demogràfica.")
        p=seg
        files.append(fila(t,p,naixements,morts,dict(h["migracio_neta"]),mov,canvi))
    return files

def simula_demografia(data):
    with localcontext() as ctx:
        ctx.prec=40
        b,n,h=normalitza(data)
        entrades=serialitza({"base":b,"anys":n,"escenaris":h})
        material={"metode":METODE,"entrades":entrades}
        digest=hashlib.sha256(json.dumps(material,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()).hexdigest()
        resultats={k:trajectoria(b,n,h[k]) for k in ("a","b")}
        a,z=(resultats[k][-1] for k in ("a","b"))
        dif={"poblacio_total":z["poblacio_total"]-a["poblacio_total"],
             "grups":{g:z["grups"][g]-a["grups"][g] for g in GRUPS}}
        for k in ("percentatge_65_mes","percentatge_80_mes","dependencia_jove","dependencia_gran","dependencia_total"):
            dif[k]=None if a[k] is None or z[k] is None else s(Decimal(z[k])-Decimal(a[k]))
        return {"tipus":"simulació fictícia","metode":METODE,"dades_oficials":False,"inferencies_llm":0,
                "sha256_hipotesis":digest,"entrades":entrades,"peticio_reproduible":json.loads(json.dumps(data,allow_nan=False)),
                "resultats":resultats,"diferencia_final_b_menys_a":dif,
                "avis":"Escenari fictici, no projecció oficial. Natalitat bruta sobre la població inicial de cada any; mortalitat agregada per grup; migració neta anual constant. Envelliment aproximat amb distribució uniforme dins de cada grup tancat. No modela edat simple, sexe, fecunditat específica, mortalitat infantil dels nascuts durant l'any ni comportament migratori. Les ràtios de dependència són demogràfiques, no laborals."}

def exemple_demografia():
    return {"base":{"0_14":1200000,"15_64":5200000,"65_79":1100000,"80_mes":500000},"anys":10,
            "escenaris":{
                "a":{"natalitat_mil":8,"mortalitat_mil":{"0_14":0.5,"15_64":2,"65_79":18,"80_mes":90},
                     "migracio_neta":{"0_14":8000,"15_64":35000,"65_79":2000,"80_mes":0}},
                "b":{"natalitat_mil":6,"mortalitat_mil":{"0_14":0.5,"15_64":2,"65_79":18,"80_mes":90},
                     "migracio_neta":{"0_14":2000,"15_64":12000,"65_79":1000,"80_mes":0}}}}

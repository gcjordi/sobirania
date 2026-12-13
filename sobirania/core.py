"""Recuperació lèxica local i càlcul determinista; sense inferència generativa."""
import json, re, unicodedata, math
from pathlib import Path
from decimal import Decimal, ROUND_HALF_UP

MODULS = {'ciutadania':'Ciutadania','govern':'Govern','dret':'Dret','economia':'Economia','democracia':'Democràcia','territori':'Territori','internacional':'Internacional','memoria':'Memòria','seguretat':'Seguretat','laboratori':'Laboratori'}
FONTS = json.loads(Path(__file__).with_name('fonts.json').read_text(encoding='utf-8'))
STOP = set('el la els les un una uns unes de del dels al als a en i o amb per com que es se em meu meva hi puc vull quins quines quin quina que què consulta consultar explica sobre d l'.split())

def tokens(text):
    n = ''.join(c for c in unicodedata.normalize('NFD', text.casefold()) if unicodedata.category(c) != 'Mn')
    return set(re.findall(r'[a-z0-9]+', n)) - STOP

def consulta(modul, pregunta):
    if modul not in MODULS or modul == 'laboratori':
        raise ValueError('Selecciona un mòdul de consulta vàlid.')
    if not isinstance(pregunta,str) or not 1 <= len(pregunta.strip()) <= 500:
        raise ValueError('Escriu una consulta d’entre 1 i 500 caràcters.')
    q = tokens(pregunta)
    matches = []
    for f in FONTS:
        if f['modul'] != modul: continue
        score = 3*len(q & tokens(f['termes'])) + len(q & tokens(f['titol']))
        if score: matches.append((score, f))
    matches.sort(key=lambda t:(-t[0],t[1]['id']))
    return {'tipus':'orientació documental','motor':'recuperació lèxica local', 'resposta':'He localitzat aquestes fitxes orientatives. Consulta les fonts originals per verificar la informació.' if matches else 'No he trobat una fitxa prou relacionada. Reformula la consulta en català o consulta el directori de fonts.', 'fonts':[{k:f[k] for k in ('id','titol','text','url')} for _,f in matches[:3]], 'avis':'Fitxes redactades per al prototip; no s’han consultat en directe les fonts. No és una resposta generada per un model de llenguatge.'}

def pressupost(pib, ingressos, despeses):
    vals = [pib,ingressos,despeses]
    if any(type(v) not in (int,float) or not math.isfinite(v) or not 0 <= v <= 1000000 for v in vals) or pib == 0:
        raise ValueError('Introdueix imports vàlids entre 0 i 1.000.000; el PIB ha de ser superior a zero.')
    p,i,d = map(lambda v:Decimal(str(v)),vals)
    saldo = i-d
    return {'tipus':'simulació fictícia','unitat':'milions d’euros','saldo':float(saldo),'saldo_pib':float((saldo/p*100).quantize(Decimal('.01'),rounding=ROUND_HALF_UP)), 'avis':'Escenari introduït per l’usuari; no és una previsió ni una estimació oficial.'}

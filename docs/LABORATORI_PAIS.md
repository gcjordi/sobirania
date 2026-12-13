# Laboratori de País v0.4.0

Primer simulador plurianual determinista; no és encara un bessó digital calibrat. Compara dos escenaris amb punt de partida comú i horitzó d'1 a 15 anys. Tots els valors d'exemple són ficticis, no estimacions de Catalunya. No es recupera informació externa, no es fa inferència generativa i no es desen les consultes al servidor.

## Model (pressupost-plurianual-1)

Imports nominals en milions d'euros. A cada any t posterior a zero:
- PIB(t) = PIB(t-1) × (1 + creixement nominal/100).
- Població(t) = població(t-1) × (1 + creixement demogràfic/100), arrodonida a persones.
- Ingressos(t) = PIB(t) × proporció d'ingressos/100. Inclou qualsevol ingrés hipotètic, no només impostos.
- Despesa(t) = despesa(t-1) × (1 + creixement nominal de despesa/100).
- Saldo(t) = ingressos(t) − despesa(t).
- Saldo acumulat: suma de saldos dels anys 1 a t; exclou l'any zero. No és deute ni tresoreria.
- Magnituds per habitant en euros: import en M€ × 1.000.000 / població.
- Repartiment en salut, educació, protecció social, infraestructures i altres, amb percentatges introduïts per l'usuari que sumen 100. Assignació exacta a cèntims de M€ pel mètode de restes majors, amb ordre fix de desempat. L'any zero no té repartiment.

Decimal amb precisió 40, arrodoniment comercial a dos decimals cada any per magnituds monetàries. Les diferències B−A es calculen sobre els valors mostrats de l'últim any; per a saldo/PIB són punts percentuals. L'API retorna decimals com a cadenes, no floats. Empremta SHA-256 del mètode i de les entrades normalitzades, no signatura ni certificació. Exportació JSON inclou hipòtesis, trajectòries i advertiments, no dades oficials.

Limitacions: taxes constants exògenes; no hi ha inflació separada, distribució demogràfica per edat, deute, interessos, comportament fiscal, multiplicadors ni causalitat. El PIB nominal per habitant no és renda disponible. No s'optimitzen ni es recomanen polítiques públiques. L'assignació és comptable, no un model de serveis o resultats socials.

## API i interfície

GET /api/laboratori/exemple retorna hipòtesis fictícies modificables. POST /api/laboratori/simula accepta el mateix esquema complet, rebutja camps inesperats, taxes fora de rang, booleans, valors no finits i repartiments que no sumin 100. La interfície permet editar, comparar, veure l'evolució anual i exportar JSON. Es conserva el simulador anual anterior. Proves de fórmules, identitats, arrodoniment, reproduïbilitat, límits i HTTP; queda pendent validació visual en navegador i calibració amb dades oficials.

## Ampliació v0.4.1

Vegeu [FISCAL.md](FISCAL.md): model comptable independent amb deute, reserves, interessos, inflació i sensibilitat. El mètode pressupost-plurianual-1 no ha canviat.

## Ampliació v0.4.2

Vegeu [DEMOGRAFIA.md](DEMOGRAFIA.md): model demogràfic agregat independent amb fluxos anuals i dependència per edat. No modifica els mètodes previs.

## Ampliació v0.4.3

[Model integrat de demografia, serveis i fiscalitat](INTEGRAT.md). Costos hipotètics per grup i substitució comptable de la trajectòria de despesa primària; no és un model causal ni un bessó digital calibrat.

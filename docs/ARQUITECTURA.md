# Arquitectura i itinerari

## Decisió inicial

S'ha triat Python amb biblioteca estàndard i HTML/CSS/JavaScript natius per reduir dependències, permetre proves locals i evitar consum de serveis externs. No compromet la futura migració a FastAPI o React. Les rutes JSON separen interfície i nucli.

Flux actual: navegador → servidor HTTP → validació d'entrada → recuperador lèxic o motor pressupostari → resposta estructurada. No hi ha agents autònoms ni execució d'eines externes.

## Evolució prevista

1. Fundació: repositori, llicència, governança, integració contínua.
2. Core generatiu: comparar models amb suport en català (inclosa la família Salamandra), adapter d'inferència local, avaluació de qualitat i detecció d'idioma amb política de fallada segura. No assumir que cap model compleix el requisit només perquè el prompt sigui en català.
3. Corpus: connectors de només lectura, verificació de llicències, procedència, dates i versions; recuperació híbrida, citacions i rebuig quan no hi hagi evidència suficient.
4. Mòduls: ampliar Ciutadania, Dret, Economia i Memòria amb proves de cada domini.
5. Laboratori: càlcul determinista, hipòtesis editables, unitats explícites i escenaris reproduïbles.
6. Seguretat: proves cognitives, adversàries, lingüístiques, de càrrega i privacitat; integracions opcionals amb CiberIA, CyberPulse i AIgraphStudio.
7. Distribució: GitHub com a font de veritat, Space públic després de les proves i imatge Docker portable.
8. Federació: nodes independents amb controls d'accés i interoperabilitat.

## Criteris de sortida de la fase generativa

Avaluar llengua en entrades i sortides (incloent textos curts, noms propis i atacs), fidelitat de citacions, abstenció, temps d'inferència i memòria. No anunciar un nivell de compliment sense evidència de proves. Els resultats han de distingir explícitament dades vigents, anàlisi, propostes i simulacions.

## Actualització v0.2.0

S'ha incorporat l'adaptador generatiu opcional: recuperació lèxica → control d'idioma → inferència HTTP local → validació estructural, de referències i d'idioma → síntesi experimental o abstenció. No s'ha mesurat encara la qualitat del model real.

## Interoperabilitat en desenvolupament

[Contracte experimental 1.0](INTEROPERABILITAT.md): descoberta JSON de les operacions existents, sense accions externes ni exposició pública.

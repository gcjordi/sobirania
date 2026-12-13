# Acta de transferència privada RC.3

Data: 13/12/2026. L'operador ha autoritzat explícitament la substitució privada del PILOT per 0.8.0-rc.3, commit GitHub be64fe3bfd99358646d98d03a4845191155b8f28, mantenint CPU Basic, accés privat, generatiu desactivat i dades sintètiques. No autoritza una release estable ni l'exposició pública.

## Evidències de transferència

- [Preflight RC.3](PREFLIGHT_RC_080_3.md): 9/9 workflows superats; Trivy de la imatge reconstruïda CI: zero CRITICAL/HIGH/MEDIUM/LOW/UNKNOWN, 41 components SBOM, 39 paquets OS; cobertura OS/Python sense exclusions. 361 proves del nucli, Guardian 19/19.
- [Preparació de transferència 49155769344](https://github.com/gcjordi/sobirania/actions/runs/49155769344): success, paquet públic reconstruït i SHA-256 ZIP intern 4cb41fc3e7c5807efd36711049cd2634d4dd82cca382ad230a445286b766d852. Verificació independent de 83 OID i 82 entrades SHA-256 del manifest abans d'escriure; totes coincidents.
- [Commit HF f255df7e615af276300690abb4a4c7043befd2c6](https://huggingface.co/spaces/gcjordi/SobiranIA-PILOT/commit/f255df7e615af276300690abb4a4c7043befd2c6). Escriptura atòmica amb parentCommit 64cd64503f5b2b949f90c684d15d0df033cbc787; 11 fitxers font actualitzats, 2 nous i 2 metadades, cap eliminació.
- Comprovació posterior de l'arbre complet: 81/81 OID de fitxers font coincidents amb el commit GitHub fixat; ORIGEN.json a9aa132f3c72e1e5c40dd4bfa70065e80ce2b886; MANIFEST.json bcda5b4c371bdb5f4bca0b6ef3ae039e46063be2; .gitattributes preservat a6344aac8c09253b3b630fb776ae94478aa0275b. Total 84 fitxers, zero discrepàncies.
- Metadades HF: HEAD esperat, private, Docker, CPU Basic actual i sol·licitada, RUNNING_BUILDING observat després de l'escriptura. Sense canvi de hardware, visibilitat, secrets o configuració d'accés. El Dockerfile defineix SOBIRANIA_GENERATIU=0, usuari 10001, runtime sense instal·ladors Python importables. Les variables efectives de l'allotjament no es dedueixen només del Dockerfile.
- Reversió: preservar el contingut del commit HF 64cd64503f5b2b949f90c684d15d0df033cbc787 (RC.2) i, en cas de regressió, restaurar-lo mitjançant nou commit amb parent guardat, retirant únicament els dos fitxers nous de la RC.3 i comprovant tots els OID. No reescriure historial ni obrir el Space per resoldre problemes.

## Acceptació i límits

El resultat d'auditoria correspon a la imatge reconstruïda a GitHub Actions, no a la reconstrucció de Hugging Face ni al builder complet; APK continua actualitzable i no s'acredita absència de bytes en capes històriques. No s'ha verificat la llista efectiva d'accés ni el tractament de registres del proveïdor. No es declara absència absoluta de vulnerabilitats.

Després de l'arrencada, comprovar en sessió autenticada la versió 0.8.0-rc.3 i repetir la consulta documental sintètica «On puc consultar la normativa vigent de Catalunya?» a Dret, amb les fonts esperades i generatiu desactivat. La captura anterior de RC.2 no substitueix aquesta comprovació. Resta acceptació funcional allotjada completa, revisió humana d'accessibilitat, jurídica independent, privacitat/operació i verificació administrativa de permisos a tercers. Es mantenen rulesets d'historial i tags, i autonomia delegada per commits fast-forward propis. Cap release estable ni exposició pública autoritzada.

Document posterior al commit candidat, no modifica el paquet transferit.

## Confirmació operativa parcial — 13/12/2026

Metadades HF verificades després de la reconstrucció i després de la prova de l'operador: RUNNING, Docker, private, CPU Basic actual i sol·licitada, commit f255df7e615af276300690abb4a4c7043befd2c6. L'operador aporta una captura autenticada del mòdul Dret amb la consulta «On puc consultar la normativa vigent de Catalunya?», el resultat d'orientació documental amb DOGC i Portal Jurídic de Catalunya, generatiu no habilitat i control lingüístic estricte configurat. Es confirma la consulta documental real i la càrrega de la interfície. El número de versió no és visible a la captura; la correspondència del commit es comprova per API, no per la capçalera del visor. No es publica la captura. No s'extrapola l'evidència a la resta de fluxos, ni a l'escaneig de la imatge allotjada, ni a les revisions humanes, jurídiques i administratives pendents.

## Segona prova funcional allotjada — 13/12/2026

Captura aportada per l'operador de la Guia de preguntes documentades: pregunta «A partir de quina edat es pot exercir el dret d'accés?», resposta esperada del corpus «Es pot exercir a partir dels setze anys. Cal considerar els límits previstos legalment.», font Llei 19/2014, article 18, revisió 2026-12-13 i vigència no certificada. Avís explícit que els fragments són dels resums propis revisats i no acrediten vigència ni aplicabilitat jurídica. B1 superat per captura; no equival a revisió jurídica independent. Metadades HF: f255df7e615af276300690abb4a4c7043befd2c6, RUNNING, private, Docker, CPU Basic actual i sol·licitada. No es publica la captura. La resta de fluxos allotjats no es presumeixen superats.

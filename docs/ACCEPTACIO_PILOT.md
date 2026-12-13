# Acceptació del pilot privat — v0.5.1

El 13/12/2026, gcjordi/SobiranIA-PILOT consta RUNNING, privat, Docker, CPU Basic sol·licitada i activa. Commit de distribució HF 2b5079dd6e8ca53d24da0dee4e41a248ce135f97; commit font GitHub 2d32ddef470777be091f68099bd11cde62f54648. Comparació dels OID Git dels 17 fitxers de sobirania/, Dockerfile, tres fitxers web, README, LICENSE, requirements i dos fitxers ignore: 26/26 coincidents. No s'ha verificat el contingut de cada documentació restant. CI del nucli 49127353063 i Docker 49127353064 superades.

## Acceptació en navegador

Workflow navegador.yml, Playwright 1.66.0 en Chromium, entorn local Docker amb la mateixa font del pilot. Prova les amplades 1440 i 390 píxels, consultes en català i rebuig d'anglès, agents, coordinador, simuladors i exportacions JSON, invalidació de l'exportació quan canvien les hipòtesis i absència de peticions externes. Captures temporals sense dades personals, només dades fictícies. No és una auditoria WCAG ni una inspecció visual humana. No requereix credencials Hugging Face ni desplega res.

## Acceptació allotjada pendent

El connector permet consultar estat i fitxers del Space però no les rutes HTTP autenticades d'un Space Docker privat. No s'ha obert el Space públicament per evitar aquesta limitació. Amb una sessió autenticada de l'operador, obrir https://huggingface.co/spaces/gcjordi/SobiranIA-PILOT i comprovar que el visor carrega, la versió és 0.5.1, la consulta catalana funciona i un escenari fictici dona resultats. Si el visor falla, documentar el missatge i comprovar l'accés directe autenticat. La verificació local no confirma el proxy, iframe, TLS o runtime allotjat. No copiar tokens als fitxers ni a la conversa. Mantenir privat fins a una decisió explícita i una revisió de seguretat addicional.

Pendents també: revisió de dependències, validació adversària del generatiu (desactivat), connexió Idescat i calibració de dades.

## Incidència del visor v0.5.1

Captura aportada per l'operador el 13/12/2026: RUNNING però resposta JSON «Recurs no trobat.». El servidor comparava la ruta HTTP amb la cadena completa, inclosos eventuals paràmetres del visor. Aquesta és una causa reproduïble i probable; la captura no mostra l'URL interna exacta. v0.5.2 separa la ruta literal dels paràmetres GET/HEAD, manté les rutes tancades i no reflecteix ni desa la cadena de consulta. S'afegeixen quatre proves HTTP i es modifica l'entrada Chromium per reproduir una URL amb paràmetres ficticis. L'acceptació allotjada continuarà pendent fins a una comprovació autenticada de l'operador.

## Verificació posterior — v0.5.2

L'operador ha confirmat visualment el 13/12/2026 que el visor allotjat mostra la interfície v0.5.2 i el menú de mòduls. L'estat del Space és RUNNING, privat, CPU Basic activa. Commit HF 93272a8bdd0c6e725c64fc25815b5c2f2c80fff5, font GitHub 08ff25810ab805fb05efa61fbdbeb535f5eedbc7. Proves de nucli 49128132303, Docker 49128132376 i Chromium 49128132317: superades. La captura acredita càrrega del visor i menú; no acredita tots els fluxos interactius allotjats.

El laboratori real 49128132293 ha obtingut 12/12 proves lingüístiques, 12/13 casos del sistema (4/5 consultes positives), 0/2 abstencions adversàries sense filtre. Porta global no superada. El motor generatiu continua desactivat; no s'han rebaixat els criteris.

S'incorpora lab/acceptacio_pilot.py i el workflow acceptacio-pilot.yml, amb 14 grups de proves HTTP de regressió sobre el contenidor local. Inclou rutes tancades, capçaleres, validació estructural, transport ambigu, català, aïllament, falsificació explícita en agents/coordinador, quarantena, simulació i limitació global. La prova de càrrega és estrictament local, acotada a 80 peticions o 5 segons, no una prova DDoS ni un test sobre el Space. El workflow només s'executa manualment o si es modifica la pròpia bateria; no es desplega codi nou. No és una auditoria externa o certificació.

La bateria d'acceptació de seguretat 49128563991 i la regressió 49128564096 han superat les proves. La v0.6.0 és una nova revisió de desenvolupament; el pilot allotjat conserva v0.5.2 fins que se'n validi la distribució.

La v0.6.0 ha superat nucli 49128923530, Docker 49128923561 i navegador 49128923796. Distribució HF 6322f852432847fefb40e103d4753249ccd64d30 des del commit dff7e100cf628264a15325821f7887609a29adbb. L'acceptació funcional autenticada de la nova versió continua pendent.

## Incidència v0.6.1 i revisió v0.6.2

Nucli 49130111176 i Docker 49130111274 superats; navegador 49130111174 ha completat els fluxos funcionals però ha fallat l'amplada mòbil (390, 532). La revisió v0.6.2 acota el selector, els elements del grid i altres controls a l'amplada disponible. La prova conserva el mateix límit, incorpora diagnòstic si falla i comprova les noves fitxes. El pilot roman v0.6.0 fins a acceptació del canvi.

La v0.6.2 ha superat nucli 49130551487 i navegador Docker/Chromium 49130551451 amb el criteri d'amplada original. S'ha transferit a HF (commit 1bc6eb28b2cf7e3d0e90aa3e1fe455e2626544db) des de GitHub 463a014407739a99ff06f07a9eb3e6e12e88357e. L'acceptació funcional autenticada allotjada no s'ha repetit. v0.6.3 incorpora registre documental; no es distribueix fins que superi validació.

La v0.6.3 ha superat nucli 49131048201, Docker 49131048200 i Chromium 49131048168. Distribució HF f826bc4f71e04eb873bfe722949e1561849b630c des de GitHub 36394450e2d5c2f3d814a704c57e8014c8b9cac3. La nova eina d'ingestió és exclusiva de manteniment local i laboratori; no es desplega al pilot.

El connector corregit ha superat nucli 49131824801 i Chromium 49131825001. El pilot continua v0.6.3, sense connector BOE ni eina de revisió local desplegats.

Knowledge Lifecycle ha superat nucli 49132179286 i Chromium 49132179313. v0.6.4 integra candidats del corpus revisat a agents i coordinador, amb selecció manual de preguntes de guia. El pilot v0.6.3 es manté fins a validar la nova versió. No es repeteixen peticions externes en aquesta revisió.

La v0.6.4 ha superat nucli 49132489110 i Chromium 49132489097. Distribució HF 1c1328b0677a0fd6e3cba116f8682ef2f7521367, des de GitHub 8f6119d2af6e7ce71f05244846e339442d18bc83. La v0.6.5 introdueix l'edició documental 2 i queda pendent de validació abans de distribuir.

La v0.6.5 ha superat nucli 49132942521 i Chromium 49132942683. Distribució HF 4df988f2793988e6fc11409517f89ced6f9569df des de GitHub 529a7c2cb5742d0b127a0ff9fde4c3610a83dafc. La v0.6.6 afegeix itineraris i es manté en desenvolupament fins a acceptació.

La v0.6.6 ha superat nucli 49133327083 i Chromium 49133327094. Distribució HF a170f5199424233a3071a276156f8250fbf5dccb des de GitHub 472fa0d841091c69b5f03bec52ba35122d19e499. La v0.6.7 incorpora expedients compactes i queda pendent de validació.

La v0.6.7 ha superat nucli 49133812060, Docker 49133812052 i Chromium 49133812040. Distribució HF ce8a496628dbfdcb8a50f0225a2e3938517cdb1f des de GitHub 059129a8d7fc815ca0b6e28b2ce36a9875491a67. La verificació local posterior és una eina de distribució de codi obert; no modifica el pilot ni els formats HTTP.

El verificador local ha superat nucli 49134216520 i navegador 49134216547. Pilot v0.6.7: commit HF ce8a496628dbfdcb8a50f0225a2e3938517cdb1f. La nova bateria de seguretat afegeix cinc grups HTTP, manté les catorze comprovacions anteriors i conserva la ràfega local acotada. No modifica el runtime ni activa serveis. [LLANCAMENT.md](LLANCAMENT.md) defineix les portes de consolidació.

Consolidació: nucli 49134524051 i seguretat HTTP 49134524057 (19 grups) superats. Els 32 fitxers operatius i de distribució examinats del Space v0.6.7 coincideixen en identificador Git amb el commit font 059129a8d7fc815ca0b6e28b2ce36a9875491a67. La comprovació de fitxers no acredita el runtime efectiu. Auditoria de dependències iniciada.

Auditoria completa 49135369571: 90 components SBOM, 254 troballes, 56 altes i cap crítica; porta no superada. Actualització candidata de glibc, OpenSSL i zstd. Nova acceptació HTTP, Docker, navegador i escaneig pendents. No es distribueix la imatge candidata fins a disposar de resultats i revisar el risc residual.

La correcció del contenidor ha superat nucli 49135826674, Docker 49135826672, Chromium 49135826753 i Guardian 49135826604. Auditoria 49135826666: 198 troballes, 47 altes sense fix indicat, 0 crítiques. Es prova una base Bookworm només al laboratori, sense modificar el Dockerfile operatiu ni el Space. La porta de dependències continua bloquejada.

Nucli 49136320971 superat. Laboratori Bookworm 49136320953 fallit abans de construir; cap resultat de seguretat comparable. Es corregeix la generació i es fixa la base observada. Pilot v0.6.7 intacte.

Bookworm 49136609184: Guardian 19/19, 349 troballes, 69 altes i 2 crítiques. Es descarta. Nucli 49136608670 superat. Es manté Trixie corregit com a candidat no distribuït. Nova comprovació local de confinament i superfície residual, sense xarxa externa; pilot v0.6.7 anterior intacte.

49137389066 i 49137389038 superats. Guardian local sense xarxa externa: 19/19; confinament verificat, inventari 18 paquets. Candidat Trixie amb retirada condicionada de mount; noves proves Docker, Guardian, navegador i Trivy pendents. No es distribueix al pilot.

Retirada de mount: nucli 49137907102, Docker 49137907104, Guardian 49137907083 i Chromium 49137907092 superats. Auditoria 49137907113: 192 troballes, 43 altes i cap crítica; porta no superada. Es manté el candidat i s'incorpora la primera revisió d'accessibilitat, sense distribuir al pilot.

Nucli 49138366048 superat; Chromium 49138366026 fallit al focus de taula. Correcció explícita del focus i regressió reforçada. Nota tècnica de privacitat i SECURITY.md incorporats, més comprovacions de galetes i emmagatzematge del navegador. Canal privat no verificat. No es distribueix al pilot.

Nucli 49138748874 i Chromium 49138747911 superats; correcció del focus i proves de privacitat validades en els fluxos locals. Nou registre històric de les 43 troballes altes i comparació automatitzada. No s'accepta el risc residual ni es modifica el Space.

Cinquè escaneig 49139388190: 192 troballes, 43 altes i 0 crítiques, comparació sense canvis; nucli 49139388090 superat. Es prepara 0.7.0-rc.1, paquet verificable, proves del mateix commit i protocol privat. No es desplega.

0.7.0-rc.1 (5332af16f3cd4006e483164a19e7b4d9aabdd291): nucli 306/306, Docker, Chromium, Guardian 19/19 i paquet 64 fitxers verificats superats; auditoria 49139942148 no superada (43 altes). Es conserva el candidat i s'inicia 0.8.0-dev.1, contracte de descoberta experimental. No es desplega al pilot.

0.8.0-dev.1: nucli 49140743573, Docker 49140743618, Chromium 49140743774, Guardian 49140743694 i paquet 49140743623 superats. Auditoria 49140743628 no superada. 0.8.0-dev.2 incorpora client experimental local, sense canvis de rutes ni desplegament al pilot. Validació pendent.

0.8.0-dev.2: nucli 49141151458, Docker 49141151480, Guardian 49141151450, Chromium 49141151459 i paquet 49141151462 superats; auditoria 49141151545 no superada. 0.8.0-dev.3 incorpora intercanvi documental fora de línia, verificació i comparació sense importació. Pilot intacte.

0.8.0-dev.3: nucli 49141579978, Docker 49141580017, Guardian 49141579989, Chromium 49141580055 i paquet 49141580104 superats. Auditoria 49141580040 no superada. 0.8.0-dev.4 incorpora signatures Ed25519 CLI locals i proves amb claus efímeres. No es desplega ni es generen claus de producció.

0.8.0-dev.4: nucli 49142378240, Docker 49142378239, Guardian 49142378298, Chromium 49142378188 i paquet 49142378209 superats; auditoria 49142378245 no superada. 0.8.0-dev.5 incorpora registre local de confiança i revocació, buit per defecte i sense claus de producció. Pilot intacte.

0.8.0-dev.5: nucli 49142751047, Docker 49142751166, Guardian 49142751098, Chromium 49142751205 i paquet 49142751168 superats; auditoria 49142751226 no superada. 0.8.0-dev.6 incorpora recepció monotònica local amb confirmació i proves de concurrència; no es desplega.

0.8.0-dev.6: nucli 49143199443, Docker 49143199455, Guardian 49143199433, Chromium 49143199429 i paquet 49143199476 superats; auditoria 49143199457 no superada. Laboratori mTLS separat, sense canvi de versió ni desplegament al pilot. Validació pendent.

Laboratori mTLS 49143633788: 11/11 grups superats, nucli 49143633798 correcte. Es prepara validació amb contenidors separats i xarxa interna, sense canvis en el pilot ni la distribució. Pendent.

Laboratori multinode 49143996152: 6/6 transaccions, inspecció sense persistència, xarxa interna, zero ports publicats, claus segregades; nucli 49143996132 superat. Candidat 0.8.0-rc.1 en validació integral sobre un commit nou. Pilot intacte.

Candidat 0.8.0-rc.1 cb2a5d9988ef560a3308b1949895b18d4a50a999: set de vuit workflows superats, 361 proves del nucli i 78 fitxers verificats; auditoria 49144397497 bloquejada, 43 altes, zero crítiques, cap canvi. Contrast oficial Debian de les onze CVE registrat. Cap acceptació de risc ni actualització del pilot.

Inventari aplicabilitat 49145228988 i nucli 49145229025 superats. Nova prova del perfil documental amb restriccions d'auditoria Python i Guardian sobre loopback, pendent. No es desplega cap canvi.

Confinament 49146495455 i nucli 49146495428 superats: 19/19 grups Guardian, 11/11 sondes sintètiques sys.audit, zero denegacions durant la bateria i 715 mostres sense biblioteques objectiu observades. [Artefacte](https://github.com/gcjordi/sobirania/actions/runs/49146495455/artifacts/16690046771). No és una sandbox ni un control desplegat. [Expedient de decisió](DECISIO_RC_080.md): disposició individual oberta de les onze CVE, condicions d'una eventual actualització privada i bloquejos operatius. No es modifica la porta ni s'accepta risc.

Laboratori Alpine 49149500870 i nucli 49149501116 superats: 19/19 grups Guardian i 0 HIGH/CRITICAL (42 components). Es prepara 0.8.0-rc.2 amb base Alpine i auditoria APK. Pilot 0.6.7 intacte; no hi ha acceptació autenticada nova.

## RC.3 — acceptació parcial

[Preflight](https://github.com/gcjordi/sobirania/blob/baf5677fbf7b7df84d45fa28bfda2d9e112eac20/docs/PREFLIGHT_RC_080_3.md) i [acta de transferència](https://github.com/gcjordi/sobirania/blob/baf5677fbf7b7df84d45fa28bfda2d9e112eac20/docs/TRANSFERENCIA_PRIVADA_RC3.md): 9/9 workflows, 361 proves de nucli, Guardian 19/19, consulta documental allotjada confirmada per l'operador. Resten pendents els altres fluxos allotjats, accessibilitat humana completa, revisió jurídica independent i controls del proveïdor. La captura no mostra el número de versió; el commit del Space es verifica via API.

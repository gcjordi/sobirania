# Seguretat i límits

Aquesta versió és un prototip local, no un servei institucional. Per defecte escolta només a l'adreça de bucle local. No desa consultes; els proveïdors d'allotjament o servidors intermedis poden tenir els seus propis registres.

Controls actuals: llista tancada de rutes i mòduls, límit de cos JSON, validació numèrica, cap execució de consultes, cap HTML generat a partir de text d'usuari, cap recurs web extern carregat automàticament, cap dependència Python externa.

Pendents abans d'un pilot públic: servidor de producció amb límits de concurrència i temps d'espera, limitació de peticions, TLS, revisió de capçaleres compatible amb l'allotjament, proves de càrrega i auditoria de dependències i desplegament. No utilitzar dades personals, credencials o informació classificada. No hi ha garantia de disponibilitat ni de qualitat de la informació. Els enllaços externs es mostren com a referències, no com a proves d'una consulta en directe.

El futur motor generatiu haurà de tractar qualsevol document recuperat com a dada no fiable, separar instruccions de contingut, evitar eines amb permisos d'escriptura i validar les respostes. Els mecanismes de seguretat cognitiva no es consideren integrats en aquesta versió.

## Actualització v0.2.0

Adaptador generatiu opcional desactivat per defecte; vegeu MOTOR_GENERATIU.md. Els controls no substitueixen una auditoria adversària amb pesos reals. El mode documental no valida encara la llengua de les consultes.

## SobiranIA Guardian v0.5.0

Frontera HTTP: cos màxim 8192 bytes, UTF-8 estricte, rebuig de claus JSON duplicades i valors no finits, profunditat 12 i màxim 1024 nodes després de parsejar, rebuig de controls Unicode en valors de text, llista tancada de camps a les rutes documentals i pressupost bàsic. Una sola capçalera Content-Length; no s'admet Transfer-Encoding ni Expect. El servidor tanca la connexió després de respondre, limita globalment a 16 connexions actives i aplica timeout d'inactivitat del socket de 10 s. En saturació retorna 503 amb cos buit. No és un límit de temps global de petició ni un rate limiter per client; un client lent encara pot ocupar connexions. Les simulacions són acotades però no hi ha protecció DDoS ni servidor de producció. El CSP continua prohibint emmarcar la pàgina; caldrà provar la compatibilitat amb l'allotjament pilot.

Control lingüístic: SOBIRANIA_CATALA_ESTRICTE=1 aplica Lingua a les quatre rutes documentals abans d'executar-les; si la llengua no s'acredita, 422; detector absent, erroni o ocupat, 503. Reutilitza el detector probabilístic existent; pot fallar amb textos curts, mixtos o amb noms propis. El mode generatiu manté els seus controls originals i es conserva desactivat. El mode local sense variable manté compatibilitat amb consultes curtes. El Dockerfile activa el control documental estricte per defecte, instal·la Lingua 2.2.0 i executa com a UID 10001. La imatge base encara usa una etiqueta mutable i la dependència no té hashes de distribució; falta auditar la cadena de subministrament. La prova Docker usa sistema de fitxers de només lectura, sense capabilities i sense nous privilegis. No s'ha desplegat públicament.

Pendents: proves reals de Docker i del detector, prova visual, auditoria adversària independent (incloses les dues abstencions del model sense filtre), limitació per client, límit absolut de temps, proxy TLS, revisió de dependències i desplegament. No utilitzar informació sensible.

## Revisió v0.5.1

La prova Docker 49127066352 de v0.5.0 va superar execució no root, sistema de fitxers de només lectura, capabilities eliminades, no-new-privileges, català/anglès en quatre rutes i laboratori integrat. v0.5.1 fixa el digest observat de la base Python, afegeix un cubell global de 32 peticions POST amb recàrrega de 4/s i un 429 en saturació. És compartit per instància, no per usuari; pot limitar usuaris legítims i no protegeix de DDoS ni de connexions lentes. No confia en capçaleres d'IP reenviades. Només en SPACE_ID=gcjordi/SobiranIA-PILOT es permet emmarcat des de https://huggingface.co; la resta conserva DENY. El canvi requereix comprovar el visor allotjat. No afirma que les restriccions de docker run del laboratori siguin idèntiques al runtime de Hugging Face.

## Consolidació v0.6.7

El pilot documental inclou ara manifest del corpus, guia tancada, agents amb candidats revisats, itineraris no executats i expedients compactes. La bateria HTTP local s'amplia de 14 a 19 grups per cobrir les noves superfícies. No és una auditoria externa; s'executa exclusivament contra Docker en bucle local. Límits i controls de transport es mantenen. El verificador local no afegeix rutes HTTP. Les rutes d'ingestió, revisió i publicació continuen inexistents. Vegeu [LLANCAMENT.md](LLANCAMENT.md) per les portes pendents abans d'exposició pública.

La bateria ampliada ha superat 19/19 grups (49134524057), sobre Docker local. La nova [auditoria de dependències](DEPENDENCIES.md) inventaria i escaneja una reconstrucció, sense tocar el pilot.

Auditoria 49135369571: porta de dependències no superada. S'han identificat actualitzacions de sis paquets per a nou troballes altes; s'apliquen a una imatge candidata, amb mínims de versió verificats durant la construcció i nou escaneig. No s'han resolt encara les troballes sense correcció indicada. El pilot segueix privat, sense canvi de runtime.

El laboratori de superfície efectiva verifica la bateria Guardian amb el contenidor completament desconnectat de la xarxa externa, i recull evidències de confinament i inventari dels paquets residuals. Les simulacions de purga no executen canvis. Vegeu DEPENDENCIES.md. No s'afirma que el proveïdor allotjat imposi els mateixos controls.

Confinament local 49137389066: verificats UID no root, capabilities buides, no-new-privileges, seccomp, arrel només lectura i network none; Guardian 19/19. La retirada candidata del paquet mount només s'executa en construcció si APT acredita una única purga no essencial. No s'atribueix aquest confinament al Space.

## Candidat 0.8.0-rc.2

Base Alpine fixada per digest, instal·lació de Lingua 2.2.0 només des de wheels, UID 10001, motor generatiu desactivat. El laboratori de la base ha superat Guardian i l'escaneig de dependències sense troballes HIGH/CRITICAL. Revalidació del candidat pendent; no és garantia del runtime allotjat. Les condicions de xarxa, disponibilitat, càrrega i TLS del proveïdor s'han de validar per separat.

## RC.3: runtime mínim

[Notes del candidat](RC_080_3.md). La variant multi-stage del laboratori 49155060062 ha superat Guardian 19/19 i Trivy (41 components, zero troballes). Pip només s'actualitza al builder; el runtime desinstal·la pip i retira ensurepip, copia Lingua verificat amb hashes i conserva metadades. Inventari via importlib.metadata, cobertura OS/Python sense exclusions. Resultats de la imatge reconstruïda del candidat pendents; no es modifica el llindar HIGH/CRITICAL ni s'accepta risc. La RC.2 privada continua allotjada i no s'autoritza cap actualització ni obertura automàtica del Space. Resten les portes humanes, jurídiques i operatives.

## RC.5 — excepció acotada del visor

La política de v0.5.1 es conserva per defecte (DENY i frame-ancestors 'none'). Només els dos identificadors exactes de servidor gcjordi/SobiranIA-PILOT i gcjordi/SobiranIA permeten frame-ancestors https://huggingface.co. No es confia en capçaleres ni paràmetres de petició, no s'admeten comodins ni altres orígens. No és un control d'autenticació ni modifica la visibilitat del Space. [Notes RC.5](RC_080_5.md). Validació pendent.

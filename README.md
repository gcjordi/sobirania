---
title: SobiranIA
emoji: 🧠
colorFrom: blue
colorTo: yellow
sdk: docker
app_port: 7860
pinned: false
license: agpl-3.0
---
# SobiranIA · v0.8.0-rc.5

**Primera pre-release tècnica publicada el 13/12/2026:** [v0.8.0-rc.5 — Technical Preview](https://github.com/gcjordi/sobirania/releases/tag/v0.8.0-rc.5), immutable, commit `ccf74f5581bfaa3c154c5df60b8739b6fc29cf67`. El paquet original i el checksum estan disponibles als assets de la release. RC.5 corregeix el bloqueig del visor dels dos Spaces i ha superat les nou validacions de CI (373 proves unitàries), amb acceptació funcional dins l'abast documentat. La [demostració pública SobiranIA](https://huggingface.co/spaces/gcjordi/SobiranIA) està oberta (visibilitat i runtime verificats per API); PILOT continua privat. No és una release estable ni un servei de producció. El transport mTLS només s'ha provat al laboratori, exclòs de la distribució operativa.

[Descarrega el paquet verificat](https://github.com/gcjordi/sobirania/releases/download/v0.8.0-rc.5/sobirania-v0.8.0-rc.5.zip) · [SHA256SUMS](https://github.com/gcjordi/sobirania/releases/download/v0.8.0-rc.5/SHA256SUMS.txt) · [Notes i limitacions](https://github.com/gcjordi/sobirania/blob/b446e44962c56a3160b1183a57c08433ac03f3a1/docs/NOTES_PRERELEASE_RC5.md).

Infraestructura cognitiva oberta per explorar el disseny de la República Catalana digital. Iniciativa cívica independent, sense autoritat administrativa ni afiliació institucional implícita.

## Què funciona ara

- Interfície web adaptable en català, deu àmbits de navegació.
- Nou mòduls amb recuperació lèxica de dotze fitxes orientatives locals (separades de les setze fitxes del corpus normatiu revisat) i enllaços a les fonts originals.
- Laboratori amb simulació pressupostària determinista (imports en milions d'euros).
- API JSON, sense comptes, persistència de consultes ni telemetria pròpia.
- Execució local amb Python 3.11 o posterior, sense dependències externes.

Inclou un adaptador generatiu local experimental, desactivat per defecte. S'ha provat amb Salamandra real: 13/13 casos inicials del sistema complet i 12/12 lingüístics, però 0/2 abstencions adversàries sense filtre; la porta global encara no s'ha superat. Les fitxes són textos originals de caràcter orientatiu, no còpies de les fonts ni dades actualitzades en directe. Els enllaços no s'han verificat en aquesta execució. La interfície i els textos propis són en català, i el mode documental pot activar el control probabilístic estricte de llengua amb SOBIRANIA_CATALA_ESTRICTE=1 (activat per defecte en Docker). Les fonts externes poden oferir altres llengües. No és un servei preparat per a exposició pública a gran escala.

## Motor generatiu opcional

Consulta [la guia de configuració i validació](docs/MOTOR_GENERATIU.md). El mode documental continua sense dependències externes. La síntesi requereix un servidor llama.cpp local i el detector de llengua opcional; els pesos no es distribueixen amb el codi.

## Execució local

Descomprimeix el paquet, obre una terminal dins de la carpeta i executa:

```sh
python -m sobirania.server
```

Obre http://127.0.0.1:8000. Per aturar el servidor, prem Ctrl+C.

## Docker

```sh
docker build -t sobirania:0.8.0-rc.5 .
docker run --rm -p 127.0.0.1:8000:7860 sobirania:0.8.0-rc.5
```

El Dockerfile està preparat per a proves de pilot, amb Lingua, usuari no root i motor generatiu desactivat. La validació Docker es fa en un workflow específic; no implica desplegament públic. Abans d'exposar-lo públicament cal aplicar els controls de `docs/SEGURETAT.md`.

## Proves

```sh
python -m unittest discover -s tests -v
```

## API

- `GET /api/estat`: versió, mòduls i estat real del motor.
- `GET /api/fonts`: directori.
- `POST /api/genera`: síntesi experimental (mateix cos que la consulta documental).
- `POST /api/consulta`: `{"modul":"ciutadania","pregunta":"Com puc crear una empresa?"}`.
- `POST /api/pressupost`: `{"pib":320000,"ingressos":85000,"despeses":82000}`.

## Llicència

GNU AGPL-3.0, versió 3 exclusivament (AGPL-3.0-only). Vegeu `LICENSE`. La llicència del codi no implica cap dret de reutilització del contingut de tercers enllaçat. El text jurídic original de la llicència es conserva en anglès.

Vegeu també `docs/PRINCIPIS.md`, `docs/ARQUITECTURA.md` i `docs/SEGURETAT.md`.

## Corpus documental

[Catàleg inicial i política d'ingestió](docs/CORPUS.md). L'API GET /api/corpus exposa onze referències oficials documentades, encara sense ingestió de dades ni indexació.

El [connector estadístic experimental](docs/CONNECTOR_IDESCAT.md) permet captures locals en quarantena; el motor generatiu conserva els controls de v0.2.5 i roman desactivat per defecte.

El magatzem local de captures en quarantena permet consultar l'estat a GET /api/corpus/estat. La primera petició real va retornar HTTP 503; no hi ha dades oficials importades. L'accés extern és manual.

## Agents documentals

Cinc perfils deterministes amb encaminament automàtic o selecció explícita. GET /api/agents i POST /api/agents/consulta. Vegeu [AGENTS.md](docs/AGENTS.md). No són agents autònoms ni executen tràmits.

## Coordinador transversal

[Planificació i execució documental](docs/COORDINADOR.md) de fins a cinc perfils per consulta. No genera conclusions noves ni executa accions externes.

## Laboratori de País

[Comparador plurianual fictici](docs/LABORATORI_PAIS.md): PIB nominal, població, ingressos, despesa, saldo i assignació sectorial; exportació JSON. GET /api/laboratori/exemple i POST /api/laboratori/simula. No és un bessó digital calibrat.

[Model fiscal i sensibilitat](docs/FISCAL.md): GET /api/laboratori/fiscal/exemple i POST /api/laboratori/fiscal/simula. Escenaris ficticis, sense dades externes ni recomanacions.

[Model demogràfic](docs/DEMOGRAFIA.md): GET /api/laboratori/demografia/exemple i POST /api/laboratori/demografia/simula. Quatre grups d'edat, natalitat, mortalitat, migració neta i dependència. Escenaris ficticis, no projeccions oficials.

[Model integrat](docs/INTEGRAT.md): demografia, costos hipotètics de serveis i fiscalitat, GET /api/laboratori/integrat/exemple i POST /api/laboratori/integrat/simula. No és una estimació de demanda efectiva.

## Guardian

Controls de frontera HTTP, concurrència acotada i mode documental estricte configurable. GET /api/guardian/estat. Vegeu [SEGURETAT.md](docs/SEGURETAT.md) per als límits i controls pendents. El mode local sense variable continua sense dependències; el contenidor inclou Lingua.

## Pilot privat

Els dos Spaces SobiranIA-PILOT (privat) i [SobiranIA (demostració pública)](https://huggingface.co/spaces/gcjordi/SobiranIA) tenen la RC.5 desplegada a Hugging Face amb CPU Basic, sense GPU ni motor generatiu habilitat. Acceptació funcional prevista i prova de fum completades; limitació lingüística residual documentada. GitHub és la font de veritat. Vegeu [entorns](https://github.com/gcjordi/sobirania/blob/b446e44962c56a3160b1183a57c08433ac03f3a1/docs/ENTORNS_SOBIRANIA.md), [acta RC.5](https://github.com/gcjordi/sobirania/blob/b446e44962c56a3160b1183a57c08433ac03f3a1/docs/TRANSFERENCIA_PRIVADA_RC5.md) i [decisió d'exposició](https://github.com/gcjordi/sobirania/blob/b446e44962c56a3160b1183a57c08433ac03f3a1/docs/DECISIO_EXPOSICIO_RC5.md). Les revisions independents, la informació de privacitat i les garanties operatives del proveïdor continuen pendents. És una demostració pública experimental, no un servei institucional ni de producció.

La revisió v0.5.2 corregeix l'encaminament GET/HEAD quan l'URL del visor conté paràmetres. Els paràmetres no es processen ni es registren; es conserva la llista tancada de rutes.

[Corpus revisat](docs/CORPUS.md): setze resums normatius propis amb referències a articles, consulta local i empremta de contingut. No substitueix assessorament ni verifica vigència en directe.

[Guia de cobertura explícita](docs/COBERTURA.md): dinou preguntes seleccionables, fragments literals dels resums i control d'integritat. Sense interpretació de text lliure ni inferència.

[Registre d'edicions](docs/REGISTRE.md): manifest de fitxes i preguntes, verificació d'integritat i propostes locals de revisió no publicades automàticament.

[Ingestió documental experimental](https://github.com/gcjordi/sobirania/blob/baf5677fbf7b7df84d45fa28bfda2d9e112eac20/docs/INGESTIO.md): connector de metadades BOE i quarantena SQLite local. No s'integra al servidor ni es publica contingut automàticament.

[Cua de revisió documental](https://github.com/gcjordi/sobirania/blob/baf5677fbf7b7df84d45fa28bfda2d9e112eac20/docs/REVISIO_DOCUMENTAL.md): informe local de fitxes i preguntes potencialment afectades per metadades externes, sense alterar el corpus ni certificar vigència.

Els perfils documentals i el coordinador poden presentar candidats del corpus revisat amb preguntes documentades vinculades. No es resolen automàticament preguntes lliures.

Edició documental 2: 16 fitxes i 19 preguntes, incloses quatre fitxes de l'àmbit jurídic sobre resolucions, notificacions i recursos administratius. No és una verificació de vigència ni assessorament per a casos concrets.

[Itineraris de simulació](docs/ITINERARIS.md): connexió metodològica dels agents amb els cinc simuladors existents, sense execució automàtica ni inferència d'hipòtesis.

[Expedients d'estudi](docs/EXPEDIENTS.md): exportació compacta i reproducció dels quatre comparadors, amb referències documentals i sense persistència al servidor.

[Verificació local d'expedients](docs/EXPEDIENTS.md#verificació-independent-fora-de-línia): eina de línia d'ordres sense servidor, compte ni dependències de tercers.

[Portes de llançament](docs/LLANCAMENT.md): criteris d'acceptació del candidat documental i computacional. El pilot es manté privat; els motors generatius i semàntics continuen fora de l'abast operatiu.

[Auditoria de dependències](docs/DEPENDENCIES.md): inventari efectiu, SBOM CycloneDX i escaneig de vulnerabilitats de la imatge reconstruïda. No desplega cap canvi al Space.

[Accessibilitat](docs/ACCESSIBILITAT.md): navegació per teclat, estructura de taules i proves automatitzades parcials del candidat. No és una declaració de conformitat.

[Privacitat i transparència — responsable i contacte](https://github.com/gcjordi/sobirania/blob/b446e44962c56a3160b1183a57c08433ac03f3a1/docs/AVIS_PRIVACITAT.md) · [Nota tècnica de privacitat](docs/PRIVACITAT.md) · [Comunicació responsable de vulnerabilitats](SECURITY.md). La demostració allotjada està oberta; la informació no acredita compliment jurídic.

[Registre de risc residual](docs/RISC_RESIDUAL.md): evidència històrica i comparació de troballes de seguretat. No implica acceptació de risc.

[Paquet candidat verificable](docs/DISTRIBUCIO.md): manifest SHA-256, verificació contra commit font i procediment de reversió. No és un desplegament automàtic.

[Contracte d'API experimental](docs/INTEROPERABILITAT.md): GET `/api/contracte`, catàleg JSON versionat. El candidat 0.7.0-rc.1 resta identificat al commit 5332af16f3cd4006e483164a19e7b4d9aabdd291. Aquest és un antecedent històric; la distribució actual correspon a la pre-release RC.5.

[Client Python local](docs/INTEROPERABILITAT.md#client-python-local): descoberta compatible, consulta documental i expedients via loopback, sense dependències noves. No és un client per a l'Space allotjat.

[Intercanvi documental fora de línia](docs/INTERCANVI.md): exportació, verificació i comparació d'edicions, sense importació ni publicació automàtiques.

[Identitat criptogràfica experimental](docs/IDENTITAT.md): signatures Ed25519 locals amb OpenSSL, sense confiança automàtica ni importació.

[Registre local de confiança i revocació](docs/CONFIANCA.md): autorització explícita per empremta, verificació restringida i revocació persistent; no és una PKI ni una federació desplegada.

[Recepció documental monotònica](docs/RECEPCIO.md): detecció de repeticions, regressions i conflictes per clau, amb confirmació explícita i estat persistent local.

[Notes de la versió candidata 0.8.0-rc.1](docs/RC_080.md) · [Laboratoris de federació](docs/FEDERACIO_LAB.md). La validació del commit candidat és independent de l'evidència històrica.

[Expedient de decisió del candidat 0.8.0-rc.1](docs/DECISIO_RC_080.md): evidències, riscos oberts i condicions d'acceptació privada. Document posterior al commit candidat; no modifica el paquet ja verificat.

[Nou candidat 0.8.0-rc.2 i migració de base](docs/RC_080_2.md) · [Contrast editorial de l'edició 2](docs/REVISIO_EDITORIAL_ED2.md).

[Notes RC.3 i runtime mínim](docs/RC_080_3.md).

[Notes de correcció RC.4](docs/RC_080_4.md).

[Notes de correcció del visor RC.5](docs/RC_080_5.md).


## Obertura pública executada — 13/12/2026

El titular confirma el canvi de visibilitat autoritzat. Contrast API Hugging Face: SobiranIA public, RUNNING, Docker, CPU Basic actual/sol·licitada, commit 5ccf739338f51036b9a77cc576a9d3deeca8c204 intacte. SobiranIA-PILOT private, RUNNING, Docker, CPU Basic, commit 966b1c6a915dd3a2ed77fb163a5f38c0c32ce28a intacte. Release GitHub v0.8.0-rc.5 publicada, prerelease=true, immutable=true. [Demo pública](https://huggingface.co/spaces/gcjordi/SobiranIA). No s'han contractat recursos nous ni modificat el codi. La verificació HTTP anònima del visor i /api/estat amb l'eina web ha fallat per impossibilitat d'accés de l'eina, no és evidència d'una fallada del servei; resta la comprovació funcional en un navegador sense sessió. No s'ha provat l'accés anònim al PILOT. Es manté l'abast de demostració experimental amb dades fictícies, sense casos reals, generatiu desactivat segons configuració validada anteriorment, garanties contractuals no verificades i revisions independents no realitzades. No és release estable ni servei de producció.

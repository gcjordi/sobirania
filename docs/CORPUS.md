# Corpus Nacional Obert de Coneixement — fase 0

Catàleg de referències verificades documentalment el 13 de desembre de 2026. No s'han descarregat dades, no s'han creat embeddings i no s'han incorporat les notes noves al recuperador. Les dotze fitxes orientatives existents continuen separades. L'API GET /api/corpus exposa les metadades; no fa peticions externes.

## Primers recursos

- [Idescat: dades obertes](https://www.idescat.cat/dades/obertes/).
- [Idescat: API de taules](https://www.idescat.cat/dev/api/taules/).
- [Idescat: API d'indicadors](https://www.idescat.cat/dev/api/indicadors/).

Les notes són resums propis de la documentació, no còpies de les dades. La llicència del codi no s'estén als recursos externs. La pàgina de condicions és un punt de partida i no una autorització de reutilització de tots els conjunts.

## Properes portes d'ingestió

1. Revisió específica de drets, condicions i atribució de cada conjunt; exclusió de microdades i informació personal.
2. Descàrrega controlada amb origen fix, límits de mida i temps, validació de formats i sense credencials.
3. Manifest per instantània amb data de recuperació, versió, URL, SHA-256, llicència i transformacions; metadades de període, unitat i territori.
4. Validació de qualitat i llengua, revisions de vigència, aprovació explícita de l'entrada al recuperador.
5. Separació de dades oficials, notes orientatives, propostes institucionals i escenaris ficticis.

No s'ha habilitat una ingestió automàtica ni s'han contractat recursos.

## Connector experimental v0.3.0

Vegeu [CONNECTOR_IDESCAT.md](CONNECTOR_IDESCAT.md). S'ha implementat la captura local en quarantena de dos indicadors agregats i la verificació del manifest. Encara no hi ha ingestió activa al recuperador ni publicació de dades. El workflow inicial comprova el contracte real una vegada, sense publicar l'XML.

## Magatzem local v0.3.1

El connector incorpora inventari de captures, verificació local, limitació d'intents i metadades d'estat accessibles des de la web. Cap captura real ha estat confirmada. La quarantena es manté i no s'exposen els valors ni es fan servir al recuperador. Vegeu CONNECTOR_IDESCAT.md.

## Ampliació v0.3.2

Vuit referències addicionals consultades documentalment el 13/12/2026: Portal Jurídic, DOGC, cercador de tràmits, Canal Empresa, catàleg ZIP de tràmits, geoinformació ICGC, Referencial Topogràfic Territorial i registre del sector públic. Total: onze referències. S'han verificat pàgines de descripció, no fitxers ni dades. Els enllaços de condicions generals són pistes per revisar, no autoritzacions específiques; en el DOGC encara falta localitzar l'avís particular. La pàgina RTT declara CC BY 4.0; la llicència concreta de cada descàrrega s'haurà de comprovar. No s'ingereixen anuncis, notificacions, expedients ni registres personals. Cap nova referència passa al motor generatiu.

## Corpus revisat v0.6.0

Sis resums propis en català sobre els articles 16–18 i 20 de la Llei 19/2014 i 12 i 14 de la Llei 39/2015. Contrast documental el 13/12/2026 amb https://www.boe.es/eli/es-ct/l/2014/12/29/19 i https://boe.es/eli/es/l/2015/10/01/39. No es copia text literal ni s'importen documents o registres. Les normes són disposicions legals; l'article 13 del text refós de la LPI les exclou de propietat intel·lectual, però aquesta exclusió no s'estén a qualsevol contingut del portal. Són resums de l'equip de desenvolupament, no una revisió jurídica independent. No es certifica vigència. La font pot canviar i està en castellà; les fitxes són en català. La revisió i els canvis queden versionats a GitHub.

GET /api/coneixement/estat i POST /api/coneixement/cerca. Validador tancat d'esquema, estat, referència de norma i article, empremta de cada registre, recuperació lèxica amb un mínim de dues coincidències, abstenció sense fitxes i filtre heurístic de falsificació. L'empremta és un identificador de contingut, no una signatura ni prova independent d'autenticitat. No és un cercador semàntic ni un procés d'ingestió genèric. Les captures externes i el LLM continuen separats. No hi ha actualització automàtica de vigència. L'accés al corpus revisat és un formulari independent; els agents anteriors no canvien.

[Guia de cobertura explícita](COBERTURA.md): nou preguntes seleccionables vinculades a fragments dels sis resums revisats, amb empremta i abstenció per identificador desconegut. No hi ha nous documents importats.

## Ampliació v0.6.2

Sis fitxes addicionals contrastades el 13/12/2026 amb el BOE consolidat: Llei 19/2014 arts. 26, 33 i 37 (requisits, termini de resolució i cost), i Llei 39/2015 arts. 13, 28.2 i 53.1 (drets generals, documents existents i seguiment). Fonts: https://www.boe.es/buscar/act.php?id=BOE-A-2015-470 i https://www.boe.es/buscar/act.php?id=BOE-A-2015-10565 . Resums parcials originals, no assessorament ni certificació de vigència; el règim jurídic actual no equival a normes d'una república hipotètica. Total dotze fitxes revisades, quinze preguntes de guia i onze referències catalogades. Cap document extern ni dada estadística importats.

## Registre d'edicions v0.6.3

Primera edició registrada amb 12 fitxes i 15 preguntes. No canvia cap contingut jurídic. Vegeu [REGISTRE.md](REGISTRE.md). Les revisions proposades no entren al motor fins a validar i incorporar explícitament un nou manifest.

## Ingestió de metadades

[INGESTIO.md](https://github.com/gcjordi/sobirania/blob/baf5677fbf7b7df84d45fa28bfda2d9e112eac20/docs/INGESTIO.md): prevalidació BOE de les dues normes ja catalogades, magatzem SQLite local en quarantena, integritat i detecció de duplicats. No altera l'edició registrada ni importa text legal al motor.

## Edició 2 — v0.6.5

Quatre fitxes pròpies i quatre preguntes de Dret, contrastades el 13/12/2026 amb https://www.boe.es/buscar/act.php?id=BOE-A-2015-10565 (arts. 21.1, 40.2, 121 i 123). Resums parcials, no resolucions oficials, no assessorament jurídic per a casos individuals. No s'infereixen terminis ni vies de recurs d'un expedient concret. Total: 16 fitxes i 19 preguntes; s'han preservat els 27 registres de l'edició 1 amb les mateixes empremtes i s'han afegit 8 registres. El manifest passa a l'edició 2. Revisió editorial de desenvolupament, no revisió jurídica independent. El selector documental admet Dret. No s'han importat estadístiques ni captures oficials noves.

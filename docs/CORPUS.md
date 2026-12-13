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

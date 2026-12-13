# Expedient de tancament tècnic i decisió de llançament

13/12/2026. Candidat validat i desplegat privadament: 0.8.0-rc.3, font be64fe3bfd99358646d98d03a4845191155b8f28, Space f255df7e615af276300690abb4a4c7043befd2c6. No s'ha publicat una release estable.

## Evidències disponibles
- [Preflight](https://github.com/gcjordi/sobirania/blob/baf5677fbf7b7df84d45fa28bfda2d9e112eac20/docs/PREFLIGHT_RC_080_3.md): 9 workflows, 361 tests, Guardian 19/19, zero troballes en reconstrucció CI; no és l'escaneig del runtime allotjat.
- [Acceptació parcial](https://github.com/gcjordi/sobirania/blob/baf5677fbf7b7df84d45fa28bfda2d9e112eac20/docs/TRANSFERENCIA_PRIVADA_RC3.md): consulta documental autenticada, privat, CPU Basic, generatiu desactivat segons visor, 81/81 fitxers font coincidents.
- [Paquet original](https://github.com/gcjordi/sobirania/actions/runs/49155435944/artifacts/16693426752) (caducable). Verificació independent del ZIP intern i manifest, 83 fitxers, 82 SHA-256, hash 4cb41fc3e7c5807efd36711049cd2634d4dd82cca382ad230a445286b766d852. [Auditoria](https://github.com/gcjordi/sobirania/actions/runs/49155436062/artifacts/16694095284) contrastada amb el commit, zero troballes OS/Python.
- Governança: rulesets 29428334 i 29428359 actius; commits fast-forward propis delegats; auto-merge desactivat. No s'han verificat tots els permisos administratius.

## Decisions pendents i criteris d'acceptació
| Porta | Acció | Responsable |
|---|---|---|
| Administració | Revisar Collaborators/invitacions, claus de desplegament i Apps amb write; conservar connector autoritzat i cap tercer amb write no autoritzat. Revisar aprovació de CI externa, token read-only i creació/aprovació de PR per Actions. | Titular |
| Allotjament | Verificar fluxos de guia, agent, simuladors i expedients amb dades fictícies en sessió autenticada; controls de proveïdor, accés i registres. | Titular i assistència tècnica |
| Accessibilitat | Revisió humana de teclat, contrast, zoom i lector de pantalla. | Revisor humà |
| Editorial | Validació independent de 16 fitxes i 19 preguntes; vigència i interpretació. | Revisor jurídic competent |
| Privacitat | Identificar responsable, contacte, tractaments i condicions efectives del proveïdor abans d'exposició. | Titular amb assessorament |
| Distribució | Tancar documentació, identificar commit final, repetir CI i paquet; autoritzar i publicar release immutable només quan es compleixin les portes aplicables. | Titular i assistència tècnica |
| Exposició | Autorització diferenciada de visibilitat pública i abast. | Titular |

No se substitueix cap evidència per una declaració de compliment. La publicitat del codi font no equival a la publicació d'un servei. No hi ha motor generatiu operatiu ni funcions administratives oficials. No incrementar costos ni canviar el Space.

## Proposta de text de release (esborrany no publicable encara)
SobiranIA: infraestructura cívica independent de codi obert, amb recuperació documental local en català, agents deterministes, simulacions hipotètiques i eines de verificació d'expedients. El perfil documental no executa inferència generativa. No és una administració pública ni una font de certificació jurídica. Les dades de simulació són fictícies; les fonts i els límits es documenten. La distribució final requerirà un commit i manifest propis, evidència CI actualitzada i acord de l'operador.

La correcció dels enllaços documentals a main i aquest expedient són preparació de llançament, no canvis a RC.3 allotjada. El ZIP de referència es conserva exactament.

## Tancament de la fase d'empaquetatge

Commit 780c817dccc4c62fa792fce25cfd5f83e705563e: [nucli 49156631458](https://github.com/gcjordi/sobirania/actions/runs/49156631458), 364/364 proves incloses les tres noves d'enllaços, manifest corpus intacte. [Paquet 49156631502](https://github.com/gcjordi/sobirania/actions/runs/49156631502), 83 fitxers, dues construccions idèntiques, verificació de destinacions relatives Markdown simples superada. SHA-256 ZIP intern 82891a7a70f7430cd350574d776261600a661352f454be4a504f81b1616db548. [Artefacte](https://github.com/gcjordi/sobirania/actions/runs/49156631502/artifacts/16693409755), SHA-256 ZIP exterior d446202328c4e7ee5d05aa38b6ed1d2ba5d00da183bfd7ac5c1e006164cde415. Aquest paquet posterior té el mateix identificador RC.3 però commit i hash diferents: no substituir-lo pel paquet allotjat ni confondre'ls. Comparació dels arbres Git complets amb be64fe3bfd99358646d98d03a4845191155b8f28: 44/44 fitxers operatius (sobirania/, web/, Dockerfile, .dockerignore, requirements-generatiu.txt) idèntics, cap alta operativa. Els 9 workflows i l'auditoria zero troballes pertanyen al commit candidat original; les dues proves noves pertanyen al commit documental posterior. No equival a escaneig actualitzat de la imatge allotjada.

Es congela l'abast funcional. No es creen versions o laboratoris addicionals només per mantenir activitat. La propera porta és l'acceptació administrativa i operativa i la revisió independent. [Protocol de verificació final](VERIFICACIO_FINAL.md). No s'autoritza cap tag, release ni publicació del Space.

## Seguiment de la porta administrativa

A1, A2 i A5 registrats a [VERIFICACIO_FINAL.md](VERIFICACIO_FINAL.md) i [GITHUB_HARDENING.md](GITHUB_HARDENING.md), amb distinció entre captura, confirmació del titular i metadades API. Resta A3/A4. PILOT RC.3 privat CPU Basic RUNNING, mateix commit f255df7e615af276300690abb4a4c7043befd2c6. No s'altera el candidat, no es crea release ni es modifica exposició. No es declara superada la porta administrativa completa ni les revisions independents.

Actualització administrativa: A3 superat (zero deploy keys). A4 parcial: l'inventari del compte no acredita permisos efectius sobre el repositori. No publicar inventaris privats del compte ni modificar accessos sense comprovar dependències. Es mantenen les portes d'acceptació i exposició pendents.

## Decisió de governança d'integracions

A4: el titular prefereix conservar els accessos actuals de les eines autoritzades al seu compte per al desenvolupament propi. Aquesta decisió no concedeix permisos a altres usuaris de les mateixes eines. Resta el risc inherent de les instal·lacions amb escriptura i de la seguretat del proveïdor; no s'han verificat tots els permisos ni la separació interna de comptes. Vegeu [GITHUB_HARDENING.md](GITHUB_HARDENING.md). Cap revocació, ampliació de permisos, canvi del PILOT o autorització pública. S'atura la revisió manual repetitiva d'Apps i es passa a les comprovacions operatives B i independents C, sense declarar-les superades.

## Acceptació del ZIP i B1

[Acceptació ZIP 49160296415](https://github.com/gcjordi/sobirania/actions/runs/49160296415): success, paquet original RC.3 verificat i reconstruït a partir de la distribució sola, E2E a 320 px superat. Nucli 49160296562 superat. [Acta RC.3](TRANSFERENCIA_PRIVADA_RC3.md): B1 verificat en HF per captura, guia del corpus revisat amb resposta, font i avisos esperats. Resta B2–B4 allotjats, B5 parcial i revisions independents C. Cap canvi operatiu ni d'accés. No es crea release ni es modifica la visibilitat.

B2: recuperació documental amb perfil explícit confirmada a HF. Incidència UX registrada a TRANSFERENCIA_PRIVADA_RC3.md; la selecció automàtica demana àmbit manual i el missatge de les fitxes orientatives no distingeix prou bé el resultat del corpus revisat. Es preserva l'abstenció i no s'afirma que totes les consultes es resolguin automàticament. La incidència es manté oberta per a decisió de llançament. Cap canvi al runtime, permisos o visibilitat. B3/B4/B5 i revisions independents encara no completats.

B3: execució i presentació del simulador fiscal allotjat acreditades per captures; exportació disponible però fitxer no inspeccionat. Es distingeix la prova de càlcul de les dades reals i de les altres funcionalitats validades en CI. B4 pendent, B5 parcial i C pendents. Incidència UX B2 oberta. Cap canvi del runtime ni permisos, ni autorització de release o exposició.

B4: exportació compacta aportada pel titular i reproducció independent local superada amb el paquet original verificat; detecció d'inconsistències en dues variants manipulades. No es dona per verificada la reimportació per la UI allotjada, sense evidència d'aquesta acció. B5 parcial, revisions humanes/jurídiques/privacitat pendents i incidència de claredat B2 oberta. Cap canvi operatiu ni d'accés; no es publica release o Space.

## Decisió de llançament consolidada

Vegeu [DECISIO_LLANCAMENT_RC3.md](DECISIO_LLANCAMENT_RC3.md): estat de portes, contrast del proveïdor i preguntes preparades, separació de distribució de codi i exposició del servei. No és autorització ni certificació. Cap canvi funcional ni d'accés.

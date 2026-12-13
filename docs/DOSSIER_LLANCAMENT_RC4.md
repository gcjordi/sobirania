# Dossier final de llançament — SobiranIA RC.4

13/12/2026. **Preparació, no autorització de publicació ni certificació.** Document de tancament operatiu del candidat fixat e597bf4edfa8d9564454c0897f9b4721df3b2d1b. No inicia una altra fase de desenvolupament. No altera les portes establertes a LLANCAMENT.md.

## Estat verificat

- Font GitHub pública; main protegida, integració pròpia fast-forward delegada.
- RC.4: nou workflows superats, 369 proves, Guardian 19/19, 41 components SBOM i zero troballes en l'escaneig CI (no escaneig HF ni garantia absoluta); manifest del corpus edició 2 intacte.
- PILOT 1fdc960cb517d08786b83887f913f721954baf00 i SobiranIA b885f5ae46b5986d4200f4a510c47c4bfc644e04. 85/85 fitxers idèntics, ambdós private, Docker, CPU Basic, RUNNING; transferència seqüencial autoritzada completada.
- B2 resolta en la consulta provada al PILOT RC.4. B1, B3 (càlcul i visualització fiscal), B4 (exportació i verificació) acreditades al PILOT RC.3. Les proves CI RC.4 cobreixen els fluxos. No extrapolar al segon Space ni a tota consulta. Descàrrega fiscal allotjada no inspeccionada.
- [Acta RC.4](TRANSFERENCIA_PRIVADA_RC4.md), [preflight](PREFLIGHT_RC_080_4.md). Nucli posterior 49164667555 success. Cap release a l'API; la llista de refs de tags ha retornat 404, no s'afirma absència exhaustiva de tags.

## A. Última prova de fum de SobiranIA (no PILOT)

Obrir https://huggingface.co/spaces/gcjordi/SobiranIA i verificar a la part superior v0.8.0-rc.4, generatiu desactivat. En el nucli documental, mòdul Dret, consultar «On puc consultar la normativa vigent?». Comprovar que es mostren fitxes orientatives i fonts, sense errors ni afirmació d'autoritat. Una captura amb resultat i nom del Space és suficient per acreditar aquest cas; si el número de versió no és visible, contrastar HEAD via API. No repetir B1–B4 del PILOT. La prova no substitueix verificació del proveïdor. Resultat: pendent.

## B. Control d'operació B5

| Control | Evidència / disposició | Estat |
|---|---|---|
| Visibilitat i maquinari dels dos Spaces | API private, CPU Basic | Confirmat |
| Runtime | API RUNNING | Confirmat |
| Generatiu | Dockerfile desactivat; comprovar visor efectiu del segon Space | Parcial |
| Accessos humans, Secrets i Variables | Revisar Settings dels dos entorns sense copiar valors ni modificar autoritzacions; no són accessibles via connector | Pendent |
| Proxy/TLS, limitació i registres | Revisar condicions efectives del servei; CI no acredita controls de proxy ni retenció | Pendent |
| Operador, drets, contacte, ubicació i contracte | Titular i assessorament competent, resposta del proveïdor si cal | Pendent |

No introduir dades personals ni confidencials. Cap ampliació de recursos. CPU Basic pot adormir-se per inactivitat; no és SLA. No publicar el PILOT. Si s'autoritza obertura posterior, comprovar accés anònim al Space públic i absència d'accés no autoritzat al PILOT; no confondre protected amb private.

## C. Acta independent d'accessibilitat

Candidat i entorn: ______. Revisor/a i data: ______. Dispositiu, navegador, sistema, lector i versió: ______. Cada fila s'omple amb conforme/no conforme/no provat, evidència i incidència; no s'aprova automàticament.

| Prova humana | Criteri | Resultat/evidència |
|---|---|---|
| Teclat sense ratolí | Salt, ordre focus, tots els controls, sense trampes | Pendent |
| Focus | Visible en cada control i taula, no ocult per superposicions | Pendent |
| Lector de pantalla | Noms, rols, estats, regions, avisos dinàmics i taules amb capçaleres | Pendent |
| Contrast | Text, controls, focus, errors, estats; mesura i criteri documentats | Pendent |
| Zoom i reflow | Zoom 200/400%, 320 px CSS; taules desplaçables i contingut accessible | Pendent |
| Fluxos i errors | Consulta, guia, agents, simulació, expedient i entrada invàlida | Pendent |

Les proves Chromium automatitzades no substitueixen auditoria WCAG. Vegeu ACCESSIBILITAT.md. No declarar conformitat fins a revisió competent.

## D. Acta editorial independent (edició 2)

Revisor/a jurídic competent: ______. Data: ______. Edició/manifest 6e3e97711d31f6ead41d4e97af2f43413b37fcf7f1dd02cf1fa1a4d9bded49d9. Font exacta: [fitxes](https://github.com/gcjordi/sobirania/blob/e597bf4edfa8d9564454c0897f9b4721df3b2d1b/sobirania/fitxes_revisades.json), [preguntes](https://github.com/gcjordi/sobirania/blob/e597bf4edfa8d9564454c0897f9b4721df3b2d1b/sobirania/cobertura.json). Contrast assistit anterior: REVISIO_EDITORIAL_ED2.md. El revisor ha de verificar cada resum, vigència, omissions, excepcions i adequació de cada fragment; si cal correcció, generar una nova edició amb manifest, no editar silenciosament l'edició 2.

| Fitxa / font de contrast | Preguntes vinculades | Validació independent |
|---|---|---|
| transparencia-acces — [Llei 19/2014, art. 18](https://www.boe.es/buscar/act.php?id=BOE-A-2015-470#a18) | acces-titulars; acces-motivacio; acces-edat | Pendent |
| transparencia-limits — [Llei 19/2014, art. 20](https://www.boe.es/buscar/act.php?id=BOE-A-2015-470#a20) | limits-fonament | Pendent |
| transparencia-reutilitzacio — [Llei 19/2014, art. 16–17](https://www.boe.es/buscar/act.php?id=BOE-A-2015-470#a16) | reutilitzacio-finalitat; reutilitzacio-atribucio | Pendent |
| administracio-electronica — [Llei 39/2015, art. 14.1–3](https://www.boe.es/buscar/act.php?id=BOE-A-2015-10565#a14) | canal-eleccio | Pendent |
| administracio-obligats — [Llei 39/2015, art. 14.2](https://www.boe.es/buscar/act.php?id=BOE-A-2015-10565#a14) | canal-obligats | Pendent |
| administracio-assistencia — [Llei 39/2015, art. 12](https://www.boe.es/buscar/act.php?id=BOE-A-2015-10565#a12) | assistencia-dret | Pendent |
| transparencia-sollicitud — [Llei 19/2014, art. 26](https://www.boe.es/buscar/act.php?id=BOE-A-2015-470#a26) | sollicitud-requisits | Pendent |
| transparencia-termini — [Llei 19/2014, art. 33](https://www.boe.es/buscar/act.php?id=BOE-A-2015-470#a33) | acces-termini-resolucio | Pendent |
| transparencia-cost — [Llei 19/2014, art. 37](https://www.boe.es/buscar/act.php?id=BOE-A-2015-470#a37) | acces-cost | Pendent |
| administracio-drets — [Llei 39/2015, art. 13](https://www.boe.es/buscar/act.php?id=BOE-A-2015-10565#a13) | drets-generals | Pendent |
| administracio-documents — [Llei 39/2015, art. 28.2](https://www.boe.es/buscar/act.php?id=BOE-A-2015-10565#a28) | documents-existents | Pendent |
| administracio-seguiment — [Llei 39/2015, art. 53.1](https://www.boe.es/buscar/act.php?id=BOE-A-2015-10565#a53) | seguiment-procediment | Pendent |
| dret-resolucio — [Llei 39/2015, art. 21.1](https://www.boe.es/buscar/act.php?id=BOE-A-2015-10565#a21) | dret-resolucio-obligacio | Pendent |
| dret-notificacio — [Llei 39/2015, art. 40.2](https://www.boe.es/buscar/act.php?id=BOE-A-2015-10565#a40) | dret-notificacio-contingut | Pendent |
| dret-alcada — [Llei 39/2015, art. 121](https://www.boe.es/buscar/act.php?id=BOE-A-2015-10565#a121) | dret-alcada-objecte | Pendent |
| dret-reposicio — [Llei 39/2015, art. 123](https://www.boe.es/buscar/act.php?id=BOE-A-2015-10565#a123) | dret-reposicio-objecte | Pendent |

16 fitxes, 19 preguntes. Per a cada pregunta registrar adequació del fragment, font oficial i observació. No és dictamen jurídic ni revisió independent completada.

## E. Privacitat i proveïdor

Vegeu PRIVACITAT.md i DECISIO_LLANCAMENT_RC3.md. Contacte de privacitat verificat a https://huggingface.co/privacy. Esborrany de consulta disponible allà; no enviat. Cal aclarir tractament i retenció de cossos HTTP, IP i logs, ubicació, transferències, condicions contractuals/DPA aplicables, subencarregats i controls d'incidències. Titular ha d'identificar responsable/contacte del servei, finalitats i informació a usuaris. No pressuposem DPA, residència UE, absència de logs, o que calgui contractar un pla addicional. Cap credencial a la consulta. No s'ha obtingut aprovació jurídica.

## F. Release — esborrany preparat, no publicat

La proposta immediata és una **pre-release tècnica v0.8.0-rc.4** del codi font, no estable, només si el titular autoritza explícitament aquest abast i les portes aplicables. La publicació del servei és una decisió separada. No canviar el tag al HEAD documental posterior: la font del candidat és e597bf4edfa8d9564454c0897f9b4721df3b2d1b. No substituir les portes existents unilateralment.

Títol proposat: SobiranIA v0.8.0-rc.4 — candidat tècnic documental i computacional.

Text: Infraestructura cívica independent i de codi obert (AGPL-3.0). Recuperació documental local en català, cinc perfils deterministes, coordinació transversal, simulacions hipotètiques i expedients reproduïbles. RC.4 corregeix l'encaminament i el missatge dels agents. Motor generatiu experimental desactivat; no és un servei institucional, assessorament jurídic, previsió econòmica ni sistema generatiu validat. Les revisions independents i l'acceptació operativa pública continuen pendents. No introduïu dades personals. Les proves de CI i del PILOT acrediten els casos provats, no seguretat absoluta ni conformitat jurídica.

Paquet font: [artefacte CI 16696696497](https://github.com/gcjordi/sobirania/actions/runs/49163243134/artifacts/16696696497) (temporal; caducitat indicada 20/12/2026 21:01 UTC). SHA-256 exterior 297d01e054f61c39dfd4e9569d3ee81450995ccda77ba34b5baa6df9ffd7a1ef; ZIP interior 773d9cf7a5c9f67f1d113a63fb45510cd742596a73cd9f875bd029d9215b8a74, 84 fitxers, manifest intern, autoritzacio_publica=false i risc_acceptat=false (evidència del candidat privat, no declaració d'autorització futura). No reescriure aquests artefactes. Si caduquen, reproduir amb lab/distribucio.py i verificar hash. Adjuntar ZIP i checksum, evidències i notes a l'esborrany de release abans de publicar: https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository. No prometre que un ZIP de font automàtic sigui el paquet verificat. Els connectors disponibles no exposen accions de creació de release ni canvi de visibilitat; quan s'autoritzin i es compleixin portes, usar UI titular o un mecanisme explícitament aprovat. No preparar un workflow d'escriptura automàtica per esquivar aquesta limitació.

**Decisió actual:** congelar RC.4. Completar prova de fum i B5, revisions C/D/E, acordar abast i publicació; no ampliar funcions, no crear tag, release ni modificar visibilitat. Les comprovacions que exigeixen accés autenticat, revisió humana independent o resposta del proveïdor no es poden donar per superades per l'assistent.

## Actualització posterior: RC.5

La prova de fum de RC.4 al segon Space va revelar un bloqueig del visor; es prepara RC.5 amb excepció CSP exacta dels dos identificadors, mantenint les altres proteccions. [Preflight RC.5](PREFLIGHT_RC_080_5.md) i [acta RC.5](TRANSFERENCIA_PRIVADA_RC5.md): 373 proves i nou workflows superats, validació visual PILOT i promoció privada seqüencial executada. La font i el paquet RC.4 d'aquest dossier són històrics; no s'han d'utilitzar per publicar RC.5. Prova del visor i consulta de fum de SobiranIA pendents, B5 i revisions independents pendents. No es modifica l'autorització pública ni es crea release.

Acceptació de fum del segon Space RC.5 superada per captura; vegeu [acta RC.5](TRANSFERENCIA_PRIVADA_RC5.md). Limitació lingüística residual registrada. No cal repetir l'acceptació funcional prevista. Les portes B5 i de revisió independent continuen obertes. La proposta de release ha d'identificar el candidat RC.5 exacte, no RC.4.

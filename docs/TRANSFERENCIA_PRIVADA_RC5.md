# Promoció privada seqüencial RC.5 — fase PILOT

13/12/2026. El titular autoritza expressament la promoció privada de 0.8.0-rc.5, commit font ccf74f5581bfaa3c154c5df60b8739b6fc29cf67, primer al PILOT i després a SobiranIA un cop validat, amb CPU Basic, generatiu desactivat i dades fictícies. No autoritza publicació del servei ni release estable.

- [Preflight RC.5](PREFLIGHT_RC_080_5.md): nou workflows superats, 373 proves, Guardian 19/19, auditoria CI zero troballes totes severitats; no és auditoria de la imatge allotjada.
- [Preparació 49165633806](https://github.com/gcjordi/sobirania/actions/runs/49165633806) superada, job 151244381623, paquet SHA-256 6f0449452eb02ed2f76107198e68cad01cd5c9703c6bbacd549326642980ac8e. Comprovació independent de 85 OID i 84 entrades SHA-256 del manifest abans d'escriure.
- PILOT: [commit 966b1c6a915dd3a2ed77fb163a5f38c0c32ce28a](https://huggingface.co/spaces/gcjordi/SobiranIA-PILOT/commit/966b1c6a915dd3a2ed77fb163a5f38c0c32ce28a), parent guardat 1fdc960cb517d08786b83887f913f721954baf00. Sis actualitzacions de font, una alta i dues metadades; nou escriptures, zero eliminacions.
- Comprovació posterior de l'arbre: 83/83 OID de font, ORIGEN.json 7f157876154cf3da5f2ad907ca7a709553ea960e, MANIFEST.json 4ff44fddf1aca91e2151401600421ce851521957, .gitattributes preservat a6344aac8c09253b3b630fb776ae94478aa0275b. Total 86 fitxers, zero discrepàncies. Metadades d'autorització pública false i risc acceptat false preservades.
- PILOT RUNNING_APP_STARTING i posteriorment RUNNING, private, Docker, CPU Basic actual i sol·licitada. Dockerfile generatiu desactivat; configuració efectiva i prova visual pendents.
- SobiranIA mantingut a RC.4, commit b885f5ae46b5986d4200f4a510c47c4bfc644e04, RUNNING, private, Docker, CPU Basic. Cap canvi de visibilitat, hardware, secrets o permisos.

## Porta de promoció

Comprovar que el visor incrustat del PILOT carrega RC.5 i no presenta la regressió de pantalla grisa. Una captura de la capçalera i el nucli documental permet acreditar aquest cas; no cal repetir B1-B4. L'accés autenticat al navegador no és disponible en la sessió actual. No confondre integritat i RUNNING amb acceptació visual. Un cop superada aquesta prova, promoure el mateix paquet al segon Space amb l'autorització ja concedida, verificar la seva arrencada i el visor on es va observar la incidència. L'excepció d'emmarcat no substitueix autenticació, no es pressuposa confirmada al proxy allotjat. Reversió a RC.4 mitjançant nou commit amb parent guardat, retirant només el nou document de RC.5 i restaurant contingut verificat. B5, revisions independents, release i exposició pendents. No introduir costos nous.

## Acceptació visual PILOT i promoció a SobiranIA — 13/12/2026

Captura del titular a les 22:26: visor oficial de gcjordi/SobiranIA-PILOT, private, Running, capçalera «Candidat tècnic · 0.8.0-rc.5», portada, índex i nucli documental visibles. No hi ha pantalla grisa en aquest cas. Es compleix la porta visual del PILOT; no es dedueix la verificació de totes les rutes ni l'autenticació del proxy. No es publica la captura.

Segona fase autoritzada executada: SobiranIA commit 5ccf739338f51036b9a77cc576a9d3deeca8c204, parent de reversió b885f5ae46b5986d4200f4a510c47c4bfc644e04. Lot original verificat de 85 fitxers RC.5, 85 OID coincidents amb PILOT i 83 amb font GitHub abans d'escriure; nou escriptures amb parentCommit, cap eliminació. Comparació posterior dels arbres: 86/86 fitxers idèntics inclosa .gitattributes, zero discrepàncies. PILOT RUNNING, SobiranIA RUNNING segons metadades actuals. Ambdós privats, Docker, CPU Basic sol·licitada, generatiu desactivat al Dockerfile. No s'han modificat secrets ni permisos ni contractat recursos de pagament. La prova visual al segon Space on es va observar el bloqueig continua pendent; no es dona per resolt el bloqueig fins a comprovar-lo. Cal comprovar visor RC.5 i una consulta de fum al segon Space. B5, revisions independents, release i exposició pendents.

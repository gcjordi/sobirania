# Separació d'entorns SobiranIA

13/12/2026. El titular ha donat el vistiplau a la proposta de mantenir un PILOT privat i un entorn separat destinat a la demostració pública, sense costos nous. La publicació efectiva continua subjecta a les portes de llançament pendents; no es declara una release estable ni es modifica la visibilitat del PILOT.

| Entorn | Identificador | Commit | Visibilitat |
|---|---|---|---|
| Validació | [SobiranIA-PILOT](https://huggingface.co/spaces/gcjordi/SobiranIA-PILOT) | f255df7e615af276300690abb4a4c7043befd2c6 | private |
| Preproducció | [SobiranIA](https://huggingface.co/spaces/gcjordi/SobiranIA) | 828dbde249e4ae4d5fc24425eed4dffe9e4344c6 | private fins a autorització de publicació |

GitHub gcjordi/sobirania és la font de veritat pública. Ambdós entorns: Docker, CPU Basic sol·licitada, sense hardware de pagament. Compte titular PRO confirmat abans de crear el nou Space. CPU Basic no té cost per hora segons https://huggingface.co/docs/hub/en/spaces-overview. No es contracta cap pla ni recurs addicional.

S'ha creat un Space buit privat, no duplicat des del PILOT, per no replicar la seva configuració ni secrets. S'han escrit 83 fitxers del paquet públic verificat RC.3, font be64fe3bfd99358646d98d03a4845191155b8f28, ZIP 4cb41fc3e7c5807efd36711049cd2634d4dd82cca382ad230a445286b766d852. Verificació posterior: 81/81 OID de font i 2/2 metadades coincidents amb el PILOT; .gitattributes idèntic, 84 fitxers totals, cap discrepància. HEAD inicial nou Space 872592bac7533c2ae8fbe745bed73d880954c843, escriptura amb parentCommit. ORIGEN.json i MANIFEST.json mantenen autorització pública false. El Dockerfile defineix generatiu desactivat. No s'han copiat variables, secrets o credencials, ni s'han afegit persones amb accés. Els controls efectius del proveïdor i les variables d'entorn del compte no s'acrediten per metadades.

Estat observat després de la transferència: nou Space BUILDING, PILOT RUNNING. El nou contenidor és una reconstrucció, no la imatge escanejada en CI. Verificar arrencada i prova de fum autenticada abans de publicació. No extrapolar l'acceptació funcional del PILOT al nou Space.

## Política de promoció

- Desenvolupament i proves en GitHub i PILOT; desplegament separat només de candidats identificats i verificats.
- Transferència amb inventari, manifest i parent guardat, comprovació posterior i registre de reversió; cap còpia automàtica de secrets.
- Abans d'obrir: resoldre B5, incidència UX B2, revisions independents i decisió explícita d'abast. Una eventual demo pública s'identificarà com a prototip independent, no servei institucional ni generatiu, i només amb dades fictícies. No equiparar private/protected.
- En regressió, mantenir accés restringit i recuperar contingut verificat mitjançant nou commit; no reescriure historial.
- No modificar permisos de les eines autoritzades, no contractar recursos de pagament. L'autorització de release immutable es tracta separadament.

Aquesta preparació no altera el codi operatiu de la RC.3 ni implica aprovació jurídica, d'accessibilitat o de privacitat.

Arrencada confirmada: tots dos Spaces RUNNING, Docker, private, CPU Basic actual i sol·licitada, mateixos commits de la taula. Nucli 49162917548 success. La sessió no disposa d'accés autenticat al navegador allotjat. No es dona per superada la prova de fum del nou entorn. Es prepara una correcció acotada B2 a GitHub sense modificar cap Space ni ampliar abast.

## Promoció seqüencial RC.4 iniciada

Autorització explícita del titular per als dos entorns privats en ordre. [Acta RC.4](TRANSFERENCIA_PRIVADA_RC4.md): PILOT transferit i RUNNING amb integritat verificada; SobiranIA conserva RC.3. Porta funcional real B2 pendent abans de promoció. No cal nova autorització si aquesta porta se supera i es preserven les condicions.

## Segona fase RC.4

Acceptació B2 al PILOT confirmada per captures. Promoció seqüencial autoritzada completada: PILOT 1fdc960cb517d08786b83887f913f721954baf00 i SobiranIA b885f5ae46b5986d4200f4a510c47c4bfc644e04, mateix paquet font e597bf4edfa8d9564454c0897f9b4721df3b2d1b, 85/85 fitxers idèntics. Estats RUNNING/RUNNING, privat i CPU Basic. [Acta RC.4](TRANSFERENCIA_PRIVADA_RC4.md). Prova de fum específica de SobiranIA i portes independents pendents. No es modifica l'exposició ni es crea release.

## Tancament final

[Dossier final RC.4](DOSSIER_LLANCAMENT_RC4.md): pla de prova de fum, B5, actes independents i esborrany de release. No s'inicia una nova versió ni s'autoritza cap exposició. Ambdós Spaces RUNNING, privats, CPU Basic. Nucli 49164667555 superat.

## Incidència de visor del segon Space

Captura del titular a les 22:17 del 13/12/2026: SobiranIA private, RUNNING, però iframe gris amb icona de contingut bloquejat. RC.4 emmarcat_pilot() només reconeixia gcjordi/SobiranIA-PILOT i el servidor aplica DENY i CSP frame-ancestors 'none' fora d'aquest identificador. Causa probable i reproduïble per capçaleres; no s'han inspeccionat les capçaleres efectives del proxy allotjat. Es prepara RC.5 amb excepció exacta per als dos identificadors i proves positives/negatives. Cap desplegament ni obertura, no es considera superada la prova de fum.

## Promoció seqüencial RC.5 iniciada

Autorització explícita del titular per als dos entorns privats en ordre. [Acta RC.5](TRANSFERENCIA_PRIVADA_RC5.md): PILOT transferit i RUNNING amb integritat verificada; SobiranIA conserva RC.4. Porta visual del PILOT pendent abans de promoció. No cal nova autorització si aquesta porta se supera i es preserven les condicions.

## Segona fase RC.5

Acceptació visual del PILOT RC.5 confirmada per captura del titular. Promoció seqüencial autoritzada executada: PILOT 966b1c6a915dd3a2ed77fb163a5f38c0c32ce28a i SobiranIA 5ccf739338f51036b9a77cc576a9d3deeca8c204, mateix paquet font ccf74f5581bfaa3c154c5df60b8739b6fc29cf67, 86/86 fitxers idèntics. Estats RUNNING/RUNNING, privats i CPU Basic. [Acta RC.5](TRANSFERENCIA_PRIVADA_RC5.md). Acceptació visual i consulta de fum de SobiranIA pendents, així com portes independents. No es modifica l'exposició ni es crea release.

Visor del segon Space RC.5 confirmat per captura; consulta curta en català rebutjada pel detector estricte. Prova de recuperació amb la frase exacta de CI pendent, limitació registrada a TRANSFERENCIA_PRIVADA_RC5.md. Cap canvi operatiu.

Acceptació de fum de SobiranIA RC.5 confirmada per captura del titular amb recuperació documental DOGC/Portal Jurídic. Incidència del visor tancada en el cas provat; abstenció lingüística residual documentada. [Acta RC.5](TRANSFERENCIA_PRIVADA_RC5.md). Es congela l'abast funcional. B5, revisions independents i decisions de release/exposició pendents. Cap canvi operatiu.

Settings dels dos Spaces revisats el 13/12/2026: CPU Basic gratuït, private, Dev mode off, sense variables/secrets personalitzats, sense buckets visibles, trusted publishers o webhooks. Es mantenen Discussions/PR activades i el mandat de governança. Vegeu [acta B5](LLANCAMENT.md). Cap canvi operatiu; garanties del proveïdor i revisions independents pendents.

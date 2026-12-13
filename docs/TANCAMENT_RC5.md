# Tancament funcional i decisions de llançament RC.5

13/12/2026. Candidat fixat: ccf74f5581bfaa3c154c5df60b8739b6fc29cf67. [Preflight RC.5](PREFLIGHT_RC_080_5.md) i [acta de transferència i acceptació](TRANSFERENCIA_PRIVADA_RC5.md). 373 proves, nou workflows superats, 19/19 Guardian, zero troballes en escaneig CI (no escaneig de HF). PILOT 966b1c6a915dd3a2ed77fb163a5f38c0c32ce28a i SobiranIA 5ccf739338f51036b9a77cc576a9d3deeca8c204, 86/86 fitxers coincidents en la transferència. Ambdós privats, CPU Basic i RUNNING per metadades. Acceptació funcional prevista completada: B1–B4 al PILOT RC.3 dins l'abast documentat, B2 corregida al PILOT RC.4, regressió visual RC.5 verificada i consulta de fum al segon Space. No equival a verificació exhaustiva de tots els fluxos en RC.5 ni auditoria independent.

## Decisions pendents, sense ampliar abast
- B5: revisar configuració efectiva de Settings als dos Spaces (visibilitat, accés humà, variables/secrets només noms, no valors), i garanties de proxy, retenció, ubicació i contracte. No canviar permisos ni exposar informació privada.
- Revisions independents: actes d'accessibilitat i editorial de 16 fitxes/19 preguntes, i privacitat. Formularis preparats al [dossier RC.4](DOSSIER_LLANCAMENT_RC4.md); identificar RC.5 en les actes i utilitzar corpus idèntic. No donar-les per fetes.
- Limitacions: fals negatiu del detector estricte amb frase catalana curta; descàrrega fiscal allotjada no inspeccionada (CI sí prova exportacions); generatiu desactivat. No generar RC.6 sense incidència que ho justifiqui.
- Distribució: recomanació de pre-release tècnica RC.5 del codi font amb limitacions explícites, si el titular aprova l'abast i les portes aplicables. No és release estable, servei institucional ni aprovació de privacitat. L'exposició del Space és una decisió separada, condicionada a la resolució de les portes corresponents. PILOT roman privat.

## Identificació de la possible pre-release
Títol: SobiranIA v0.8.0-rc.5 — candidat tècnic documental i computacional. Tag proposat v0.8.0-rc.5, apuntant exclusivament a ccf74f5581bfaa3c154c5df60b8739b6fc29cf67, no al HEAD documental posterior. Paquet [artefacte CI 16697810944](https://github.com/gcjordi/sobirania/actions/runs/49165345031/artifacts/16697810944), temporal. SHA-256 exterior 7f033b694cec631ccd7ae42f71c4669a660ec8c216668df6f448ade38220b589, ZIP interior 6f0449452eb02ed2f76107198e68cad01cd5c9703c6bbacd549326642980ac8e, 85 fitxers. El manifest original conserva autoritzacio_publica=false i risc_acceptat=false; no alterar-lo per simular aprovació. La llicència i el codi font ja són públics. El paquet no és equivalent al ZIP automàtic de GitHub.

Text de notes proposat: SobiranIA és una iniciativa cívica independent i de codi obert (AGPL-3.0). Aquest candidat ofereix recuperació documental local, cinc perfils deterministes, coordinació transversal, simulacions fictícies i expedients reproduïbles. RC.5 incorpora la correcció del visor oficial dels dos entorns i conserva les millores dels agents RC.4. No és una eina d'assessorament jurídic, una previsió econòmica ni un sistema generatiu validat. El control de llengua pot rebutjar consultes catalanes legítimes. No introduïu dades personals. Les proves de desenvolupament i acceptació acrediten els casos provats, no seguretat absoluta ni conformitat. Revisions independents i validació pública pendents.

No es crea tag ni release, ni s'obre cap Space. No s'inicia cap altra fase de desenvolupament.

Configuració administrativa B5 dels dos Spaces comprovada per captures i contrast API, sense canvis; vegeu l'actualització de [LLANCAMENT.md](LLANCAMENT.md). Resten controls del proveïdor i revisions independents, no cal repetir Settings. Decisió de pre-release tècnica separada de l'exposició i release estable.

Pre-release tècnica autoritzada explícitament pel titular. [Preparació i procediment](PUBLICACIO_PRERELEASE_RC5.md), [notes de release](NOTES_PRERELEASE_RC5.md). Paquet original verificat i branca fixada al commit exacte. Tag i release encara no creats. Ambdós Spaces privats, sense canvis.

## Publicació de la pre-release RC.5

Publicada pel titular i verificada via API el 13/12/2026: prerelease=true, immutable=true, tag i digests dels assets correctes. Vegeu [acta de publicació](PUBLICACIO_PRERELEASE_RC5.md) i [release](https://github.com/gcjordi/sobirania/releases/tag/v0.8.0-rc.5). Tancada la distribució tècnica autoritzada. Ambdós Spaces privats; B5 del proveïdor, revisions independents, exposició i release estable continuen pendents.

## Decisió d'exposició RC.5

[Informe de decisió pública](DECISIO_EXPOSICIO_RC5.md): revisió de documentació pública del proveïdor i requisits de privacitat, riscos residuals i opcions de distribució. El titular no vol contactar amb tercers ni sol·licitar auditories externes; no s'acrediten revisions independents. Distribució de codi publicada, exposició dels Spaces no autoritzada ni executada. Cal definir responsable i contacte efectiu i resoldre les condicions aplicables abans de l'exposició. No es modifica el candidat immutable ni s'afegeixen costos.

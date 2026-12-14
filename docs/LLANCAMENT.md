# Criteris de llançament — candidat documental i computacional

Data de definició: 13/12/2026. Abast proposat: distribució oberta del codi i demostració cívica documental/computacional, no servei públic institucional. El repositori font de GitHub ja és públic (metadades verificades el 13/12/2026); això no equival a una release estable ni a un servei públic. La porta d'exposició es refereix al desplegament i a la distribució estable del candidat, no a fer públic un repositori que ja ho és. Els motors generatiu, semàntic i híbrid romanen experimentals i no formen part del candidat operatiu. No es declara una IA generativa validada ni una administració digital.

## Portes obligatòries

| Porta | Evidència exigida | Estat inicial |
|---|---|---|
| Codi font | Commit concret, llicència AGPL, documentació d'execució | Disponible |
| Integritat documental | Manifest verificat; correspondència de fitxes i preguntes; fonts i limitacions visibles | CI anterior superada |
| Càlculs i expedients | Tests unitaris, contractes HTTP, reproducció, exportació i CLI fora de línia | CI anterior superada |
| Execució Docker | Usuari no root; prova amb read-only, sense capabilities i no-new-privileges | CI anterior superada |
| Navegador | Fluxos funcionals en 1440 i 390 px, sense peticions externes automàtiques ni errors JS | CI anterior superada |
| Seguretat HTTP | Bateria actualitzada sobre el mateix codi candidat, límits i aïllament | 19/19 grups superats: 49134524057 |
| Dependències | Inventari de components, comprovació de vulnerabilitats amb data, revisió i disposició explícita de troballes | Imatge corregida 49135826666: 47 altes, 0 crítiques; porta no superada. Bookworm descartat (69 altes, 2 crítiques); Trixie corregit mantingut. Confinament local 49137389066 superat; retirada de mount validada: 43 altes residuals, 0 crítiques; porta no superada |
| Accessibilitat | Revisió de teclat, focus, etiquetes, contrast i errors; proves automatitzades i verificació humana | Correcció i proves automatitzades superades: 49138747911; revisió humana pendent |
| Allotjament | Font/Space coherents; TLS, proxy, límits, acceptació funcional autenticada i pla de reversió | Parcial; runtime privat RUNNING no és acceptació |
| Transparència i privacitat | Abast no institucional, simulacions fictícies, absència de persistència pròpia, límits del proveïdor i canal de vulnerabilitats | Nota tècnica i SECURITY.md incorporats; comprovació del proveïdor, contacte privat efectiu i revisió jurídica pendents |
| Revisió editorial | Contrast de resums i adequació de les preguntes; avisos de vigència | Independent pendent |
| Autorització | Acord explícit de l'operador sobre abast, exposició i risc residual | Pendent |

No es declara una porta superada per existir una prova. Cal conservar el resultat per commit i no extrapolar validacions anteriors a canvis nous. Si hi ha una fallada, mantenir el pilot privat i corregir o documentar la limitació. No hi ha puntuació agregada que substitueixi portes.

## Funcions excloses del candidat

Connexions BOE i Idescat sense captures reals verificades; cap estadística oficial integrada. Simuladors exclusivament hipotètics. Cap resposta lliure generativa, cerca vectorial operativa, agent autònom, actuació administrativa, identitat digital oficial ni infraestructura federada. La manca d'aquestes funcions no s'ha d'ocultar; qualsevol activació posterior requereix una acceptació específica.

## Operació

Mantenir GitHub com a font de veritat pública i el Space privat fins a l'acceptació operativa. Revisar separadament la configuració de protecció del repositori abans de la release estable; no considerar-la aplicada sense evidència. No publicar credencials, captures o dades personals. No canviar maquinari ni activar serveis de pagament. Abans d'una distribució, registrar l'edició del corpus, commit de codi, manifest de distribució, resultats de CI i versió anterior disponible per reversió. No es fixa data de llançament sense evidències.

[Registre de risc residual](RISC_RESIDUAL.md): 43 troballes altes preservades individualment, comparació automatitzada amb nous escaneigs i disposició pendent. No implica acceptació de risc ni canvi de visibilitat.

Candidat 0.7.0-rc.1: [protocol de distribució](DISTRIBUCIO.md) i verificació de paquet contra commit. No distribuït. Auditoria 49139388190: comparació sense canvis, 43 altes residuals, 0 crítiques; porta bloquejada.

## Candidat 0.8.0-rc.1

Vegeu [notes i portes de la versió](RC_080.md). El contracte API, client local, intercanvi documental, signatures, confiança i recepció monotònica s'inclouen com a eines experimentals locals; els dos laboratoris de transport queden exclosos del paquet. El commit candidat exigeix noves proves de nucli, Docker, Guardian, navegador, paquet, dependències i els dos laboratoris. Cap acceptació de risc, exposició ni actualització del pilot. La federació entre hosts i la gestió operativa de certificats continuen pendents.

Confinament 49146495455 i nucli 49146495428 superats: 19/19 grups Guardian, 11/11 sondes sintètiques sys.audit, zero denegacions durant la bateria i 715 mostres sense biblioteques objectiu observades. [Artefacte](https://github.com/gcjordi/sobirania/actions/runs/49146495455/artifacts/16690046771). No és una sandbox ni un control desplegat. [Expedient de decisió](DECISIO_RC_080.md): disposició individual oberta de les onze CVE, condicions d'una eventual actualització privada i bloquejos operatius. No es modifica la porta ni s'accepta risc.

## Candidat 0.8.0-rc.2 — pas de consolidació

El [laboratori Alpine](https://github.com/gcjordi/sobirania/actions/runs/49149500870) ha superat la porta estricta (0 HIGH/CRITICAL); el nou candidat adopta la base i necessita validació de tots els workflows aplicables. No s'extrapola al pilot. [Notes i pla de validació](RC_080_2.md). [Revisió editorial assistida](REVISIO_EDITORIAL_ED2.md): completada; revisió jurídica independent pendent. L'operador confirma l'activació d'Immutable Releases i Private Vulnerability Reporting a GitHub; no s'han verificat aquestes dues opcions de manera independent. No es crea encara cap release ni s'autoritza cap exposició.

## Estat verificat després de l'actualització privada RC.2

Data 13/12/2026. Candidat font 074d5d3573f2ca6f475a49a70ac0083a447309ba; Space privat HF 64cd64503f5b2b949f90c684d15d0df033cbc787, RUNNING, CPU Basic. [Acta de transferència](https://github.com/gcjordi/sobirania/blob/baf5677fbf7b7df84d45fa28bfda2d9e112eac20/docs/TRANSFERENCIA_PRIVADA_RC2.md) i [preflight](https://github.com/gcjordi/sobirania/blob/baf5677fbf7b7df84d45fa28bfda2d9e112eac20/docs/PREFLIGHT_RC_080_2.md). Aquesta secció actualitza l'estat de les portes històriques, sense rebaixar els criteris ni modificar el candidat.

| Porta | Estat actual |
|---|---|
| Codi, corpus, càlculs i expedients | 361 proves, registre i paquet superats en el candidat |
| Docker, navegador i Guardian | 9/9 workflows del candidat superats, 19/19 grups Guardian |
| Dependències | Superada per la reconstrucció CI RC.2: 0 HIGH/CRITICAL, 5 MEDIUM, 1 LOW; no es certifica la imatge allotjada |
| Accessibilitat | Proves automatitzades a 1440 i 390 px superades; revisió humana completa pendent; nova prova de reflow local a 320 px preparada |
| Allotjament | Font/Space 79/79 OID coincidents; consulta documental real confirmada per captura de l'operador; resta acceptació de fluxos allotjats, controls efectius de proveïdor i privacitat |
| Revisió editorial | Contrast assistit completat; jurídica independent pendent |
| GitHub | Font públic; Immutable Releases i Private Vulnerability Reporting confirmats per l'operador; main sense protecció i cap ruleset segons API abans del canvi; [proposta importable](https://github.com/gcjordi/sobirania/blob/baf5677fbf7b7df84d45fa28bfda2d9e112eac20/docs/GITHUB_HARDENING.md) |
| Autorització | Només actualització privada RC.2, explícitament autoritzada; no estable ni pública |

No s'ha creat cap release estable ni canviat la visibilitat del Space. La validació local no substitueix els controls obligatoris humans i d'allotjament.

Actualització posterior: reflow 320 px superat (49152810129); rulesets de main i tags actius i verificats per API (29428334, 29428359). Es prepara una PR de governança per comprovar els nou workflows sense filtres de paths en PR cap a main. Cap canvi al runtime, corpus o Space. La protecció de PR obligatòria no s'activa fins que els checks estiguin verificats.

Mandat aclarit pel titular: la protecció contra tercers no limita l'assistent autoritzat. Es mantenen commits fast-forward directes a main i integració autònoma de canvis propis; no s'activa PR obligatòria universal. Les contribucions externes requereixen aprovació explícita del titular i CI satisfactòria. Les autoritzacions específiques de llançament i exposició es mantenen. Vegeu [governança](https://github.com/gcjordi/sobirania/blob/baf5677fbf7b7df84d45fa28bfda2d9e112eac20/docs/GITHUB_HARDENING.md).

## RC.3: runtime mínim

[Notes del candidat](RC_080_3.md). La variant multi-stage del laboratori 49155060062 ha superat Guardian 19/19 i Trivy (41 components, zero troballes). Pip només s'actualitza al builder; el runtime desinstal·la pip i retira ensurepip, copia Lingua verificat amb hashes i conserva metadades. Inventari via importlib.metadata, cobertura OS/Python sense exclusions. Resultats de la imatge reconstruïda del candidat pendents; no es modifica el llindar HIGH/CRITICAL ni s'accepta risc. La RC.2 privada continua allotjada i no s'autoritza cap actualització ni obertura automàtica del Space. Resten les portes humanes, jurídiques i operatives.

## Actualització de portes RC.3 — 13/12/2026

[Preflight RC.3](https://github.com/gcjordi/sobirania/blob/baf5677fbf7b7df84d45fa28bfda2d9e112eac20/docs/PREFLIGHT_RC_080_3.md): candidat be64fe3bfd99358646d98d03a4845191155b8f28, nou workflows superats, 361 proves, Guardian 19/19, 41 components SBOM i zero troballes en Trivy sense exclusions en la reconstrucció CI. [Transferència privada RC.3](https://github.com/gcjordi/sobirania/blob/baf5677fbf7b7df84d45fa28bfda2d9e112eac20/docs/TRANSFERENCIA_PRIVADA_RC3.md): autoritzada explícitament i executada, 81/81 fitxers font coincidents amb el commit, PILOT privat CPU Basic RUNNING i consulta documental real confirmada per captura de l'operador. El número de versió no és visible a la captura però el commit allotjat es verifica per API. No s'ha verificat la totalitat de fluxos allotjats, la imatge allotjada, les variables efectives o els controls de proveïdor. Resten pendents la revisió humana completa d'accessibilitat, la revisió jurídica independent, privacitat i operació, permisos a tercers i autorització de distribució estable/exposició. No es declara release estable ni s'obre el Space.

## Estat vigent de les portes — RC.5 (13/12/2026)

Aquesta taula actualitza els estats històrics anteriors; no rebaixa cap criteri obligatori per a distribució estable o exposició. [Tancament RC.5](https://github.com/gcjordi/sobirania/blob/b446e44962c56a3160b1183a57c08433ac03f3a1/docs/TANCAMENT_RC5.md), [preflight](https://github.com/gcjordi/sobirania/blob/b446e44962c56a3160b1183a57c08433ac03f3a1/docs/PREFLIGHT_RC_080_5.md) i [acceptació](https://github.com/gcjordi/sobirania/blob/b446e44962c56a3160b1183a57c08433ac03f3a1/docs/TRANSFERENCIA_PRIVADA_RC5.md). Candidat font ccf74f5581bfaa3c154c5df60b8739b6fc29cf67. Últim nucli documental 49166664038 success. Ambdós Spaces RUNNING, privats, CPU Basic, sense canvi de permisos ni recursos.

| Porta | Disposició actual |
|---|---|
| Codi, corpus, càlculs i expedients | Superada en CI RC.5: 373 proves, manifest edició 2 i paquet verificat |
| Docker, navegador i Guardian | Superada en CI RC.5: 9/9 workflows, 19/19 grups Guardian; no certificació d'entorn allotjat |
| Dependències | Superada en reconstrucció CI RC.5: 0 troballes totes severitats, sense exclusions; no garantia d'absència de vulnerabilitats ni auditoria HF |
| Allotjament funcional | Acceptació prevista superada (B1–B4 del PILOT, regressions RC.4/RC.5 i prova de fum SobiranIA); 86/86 fitxers coincidents en la promoció. Generatiu desactivat visible al segon Space. Fals negatiu lingüístic i descàrrega fiscal allotjada no inspeccionada documentats |
| Configuració operativa B5 | Parcial: private, CPU Basic, RUNNING i generatiu desactivat visibles/verificats. Resten comprovació de Settings, accessos, variables/secrets (sense valors), proxy/TLS, limitació i condicions efectives del proveïdor |
| Accessibilitat | Proves automatitzades superades; revisió humana independent pendent |
| Revisió editorial | Contrast assistit i corpus intacte; revisió jurídica independent pendent |
| Transparència i privacitat | Nota tècnica disponible; revisió jurídica, identificació de responsable/contacte, retenció i ubicació/contracte del proveïdor pendents |
| Governança GitHub | Decisió administrativa registrada i rulesets verificats; no auditoria exhaustiva d'Apps. No canviar els permisos autoritzats |
| Autorització de distribució | Només promoció privada RC.5 executada. Release estable i exposició no autoritzades. API de releases: 0 release(s) en la consulta |

## Següent decisió

No repetir proves funcionals ni crear un altre candidat si no hi ha incidència concreta. Primer completar inspecció de Settings amb el titular; no cal lliurar cap valor de secret. Preparar les revisions independents i aclarir condicions de privacitat amb el proveïdor segons el dossier existent. Les accions de creació de release i canvi de visibilitat no estan disponibles al connector actual.

Es proposa, separadament, una pre-release tècnica de codi font RC.5 (no estable, sense obrir els Spaces ni declarar superades les revisions). El titular ha d'aprovar-ne expressament l'abast. L'artefacte temporal del paquet és [16697810944](https://github.com/gcjordi/sobirania/actions/runs/49165345031/artifacts/16697810944), caducitat indicada 2026-12-20T21:20:17Z, expired=false. Si caduca, reproduir el paquet amb el commit fixat i verificar SHA-256 interior abans d'adjuntar-lo. No confondre amb ZIP automàtic de font. Vegeu notes i hashes a TANCAMENT_RC5.md. No s'ha creat cap release ni canviat visibilitat.

## Verificació administrativa B5 — 13/12/2026

Deu captures del titular (22:36–22:37) dels Settings dels dos Spaces i contrast posterior via API. Ambdós privats, CPU Basic (2 vCPU/16 GB, Current · Free), suspensió després de 48 hores, Dev mode desactivat, cap variable personalitzada ni secret configurat, cap bucket muntat visible, cap domini personalitzat visible, cap Trusted Publisher, zero webhooks, Xet activat i Discussions/PR activades. L'indicador de visibilitat informa que només el titular pot veure i fer commits; no és auditoria de tokens ni prova d'accés anònim. Es conserva la configuració, incloses les contribucions (propostes, no integració automàtica); GitHub continua font de veritat i les aportacions externes requereixen aprovació explícita del titular abans d'integrar-les. No es creen credencials, publishers ni automatitzacions. No es publiquen captures ni valors de credencials. API: PILOT 966b1c6a915dd3a2ed77fb163a5f38c0c32ce28a, SobiranIA 5ccf739338f51036b9a77cc576a9d3deeca8c204, ambdós Docker, RUNNING, private i CPU Basic actual/sol·licitada. Nucli documental 49166920075 success.

**Disposició:** subcontrol de configuració administrativa B5 verificat en l'abast visible; no cal repetir captures. B5 global parcial: no s'han verificat encara garanties efectives del proxy/TLS, limitació i registres del proveïdor, retenció, ubicació/contracte, tractament de dades, resposta del proveïdor ni revisió independent. L'absència de secrets o buckets configurats no acredita absència de tractament o persistència del proveïdor. No hi ha canvis al runtime, permisos, visibilitat ni costos contractats. No hi ha autorització de release o exposició derivada d'aquesta comprovació. Es manté RC.5 i s'eviten proves funcionals redundants.

## Autorització de pre-release tècnica RC.5

Autoritzada expressament pel titular, només distribució de codi font del candidat exacte i amb limitacions explícites. [Preparació](https://github.com/gcjordi/sobirania/blob/b446e44962c56a3160b1183a57c08433ac03f3a1/docs/PUBLICACIO_PRERELEASE_RC5.md) i [notes](https://github.com/gcjordi/sobirania/blob/b446e44962c56a3160b1183a57c08433ac03f3a1/docs/NOTES_PRERELEASE_RC5.md). Branca de preparació creada; publicació i tag pendents d'acció del titular. No modifica les portes per a release estable o exposició.

## Publicació de la pre-release RC.5

Publicada pel titular i verificada via API el 13/12/2026: prerelease=true, immutable=true, tag i digests dels assets correctes. Vegeu [acta de publicació](https://github.com/gcjordi/sobirania/blob/b446e44962c56a3160b1183a57c08433ac03f3a1/docs/PUBLICACIO_PRERELEASE_RC5.md) i [release](https://github.com/gcjordi/sobirania/releases/tag/v0.8.0-rc.5). Tancada la distribució tècnica autoritzada. Ambdós Spaces privats; B5 del proveïdor, revisions independents, exposició i release estable continuen pendents.

## Decisió d'exposició RC.5

[Informe de decisió pública](https://github.com/gcjordi/sobirania/blob/b446e44962c56a3160b1183a57c08433ac03f3a1/docs/DECISIO_EXPOSICIO_RC5.md): revisió de documentació pública del proveïdor i requisits de privacitat, riscos residuals i opcions de distribució. El titular no vol contactar amb tercers ni sol·licitar auditories externes; no s'acrediten revisions independents. Distribució de codi publicada, exposició dels Spaces no autoritzada ni executada. Cal definir responsable i contacte efectiu i resoldre les condicions aplicables abans de l'exposició. No es modifica el candidat immutable ni s'afegeixen costos.

## Identificació del responsable — 13/12/2026

El titular confirma la titularitat personal i autoritza publicar el nom i contacte indicats a [Privacitat i transparència](https://github.com/gcjordi/sobirania/blob/b446e44962c56a3160b1183a57c08433ac03f3a1/docs/AVIS_PRIVACITAT.md). Subcontrol d'identificació i designació de contacte completat; no s'ha enviat cap missatge ni comprovat el lliurament de correu. La informació és pública al repositori, no desplegada al visor. Resten base jurídica, rols/transferències, retenció, procediment de drets, garanties d'allotjament i disposició de les portes internes. No s'autoritza obertura del Space ni es declara conformitat. No es modifica el candidat immutable.

## Accés des de la interfície RC.5

Verificat al fitxer web/index.html del commit immutable ccf74f5581bfaa3c154c5df60b8739b6fc29cf67: la navegació ràpida inclou «Privacitat i transparència» i la secció enllaça directament a docs/PRIVACITAT.md de main. Aquesta nota inclou ara el responsable, contacte i enllaç a AVIS_PRIVACITAT.md a la capçalera. Per tant, la ruta d'accés documental existeix sense alterar HTML, runtime, tag ni paquet. Comprovació del codi i destinació, no prova autenticada del clic en navegador. No equival a un avís visible abans de cada enviament, ni a compliment complet de l'article 13 del RGPD. Les condicions de base jurídica, rols, retenció, transferències i gestió de drets continuen pendents; no es declara aptitud pública. No s'ha contactat amb tercers.

## Continuïtat Docker i requisits restants

El titular confirma conservar Docker. Vegeu [contrast del DPA i proposta operativa pròpia](https://github.com/gcjordi/sobirania/blob/b446e44962c56a3160b1183a57c08433ac03f3a1/docs/DECISIO_EXPOSICIO_RC5.md). DPA públic localitzat, però aplicabilitat a PRO/Docker Spaces no acreditada. Bases i retenció pròpies proposades, no adoptades; procediment de drets preparat pendent d'implantació. No s'ha contactat amb tercers ni autoritzat l'obertura del Space. La pre-release immutable continua intacta.

## Autorització de demostració pública acotada

El titular autoritza l'obertura de SobiranIA RC.5 com a demo experimental amb dades fictícies, PILOT privat, Docker/CPU Basic i sense costos nous. La presumpció contractual del titular no és evidència de compliment. Les revisions independents i garanties no acreditades es conserven com a limitacions; no s'autoritza release estable ni producció. Vegeu [decisió i protocol de comprovació](https://github.com/gcjordi/sobirania/blob/b446e44962c56a3160b1183a57c08433ac03f3a1/docs/DECISIO_EXPOSICIO_RC5.md). El connector no permet el canvi de visibilitat; pendent d'execució manual. No es declara obert fins a verificar-ho.

## Obertura pública executada — 13/12/2026

El titular confirma el canvi de visibilitat autoritzat. Contrast API Hugging Face: SobiranIA public, RUNNING, Docker, CPU Basic actual/sol·licitada, commit 5ccf739338f51036b9a77cc576a9d3deeca8c204 intacte. SobiranIA-PILOT private, RUNNING, Docker, CPU Basic, commit 966b1c6a915dd3a2ed77fb163a5f38c0c32ce28a intacte. Release GitHub v0.8.0-rc.5 publicada, prerelease=true, immutable=true. [Demo pública](https://huggingface.co/spaces/gcjordi/SobiranIA). No s'han contractat recursos nous ni modificat el codi. La verificació HTTP anònima del visor i /api/estat amb l'eina web ha fallat per impossibilitat d'accés de l'eina, no és evidència d'una fallada del servei; resta la comprovació funcional en un navegador sense sessió. No s'ha provat l'accés anònim al PILOT. Es manté l'abast de demostració experimental amb dades fictícies, sense casos reals, generatiu desactivat segons configuració validada anteriorment, garanties contractuals no verificades i revisions independents no realitzades. No és release estable ni servei de producció.

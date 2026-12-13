# Protocol de verificació final — SobiranIA RC.3

Data: 13/12/2026. Guia de verificació, no acta d'aprovació. Candidat allotjat be64fe3bfd99358646d98d03a4845191155b8f28 / HF f255df7e615af276300690abb4a4c7043befd2c6. El titular manté control de les contribucions externes; l'assistent conserva autonomia delegada per als canvis propis.

## A. Administració GitHub

Els dos rulesets són actius (29428334, 29428359), main protegida, auto-merge desactivat. Immutable Releases i Private Vulnerability Reporting confirmats anteriorment pel titular, sense lectura independent del connector. Els següents controls són pendents fins a evidència o confirmació explícita. No copiar tokens, secrets, claus privades, correus o identificadors innecessaris a captures o incidències públiques.

| Control | Lloc | Estat desitjat |
|---|---|---|
| A1 | [Collaborators](https://github.com/gcjordi/sobirania/settings/access) | Cap persona externa amb write ni invitació no autoritzada |
| A2 | [Actions / General](https://github.com/gcjordi/sobirania/settings/actions) | Aprovació de tots els contribuïdors externs; permisos per defecte de lectura; creació/aprovació de PR per Actions desmarcada |
| A3 | [Deploy keys](https://github.com/gcjordi/sobirania/settings/keys) | Cap clau amb write no autoritzada |
| A4 | [Apps instal·lades](https://github.com/settings/installations) | Només integracions necessàries i autoritzades, preservar el connector de desenvolupament |
| A5 | [Rulesets](https://github.com/gcjordi/sobirania/settings/rules) | Preservar les dues regles actives, sense PR obligatòria universal |

Referència de configuració Actions: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository. No activar restriccions de SHA d'Actions sense migrar prèviament els workflows. No revocar credencials per defecte: identificar la finalitat i comprovar dependències. El connector autoritzat no és GITHUB_TOKEN d'un workflow. Les regles d'historial no substitueixen el control d'accés; el connector no pot enumerar tots els permisos administratius.

## B. Acceptació allotjada

La consulta Dret amb DOGC i Portal Jurídic està confirmada. La resta de proves següents reprodueix asserts de lab/navegador.py al commit candidat, no pressuposa el resultat real de HF. Únicament dades fictícies, sense proves de càrrega, secrets o dades personals. No canviar l'accés privat.

| Prova | Acció | Evidència esperada |
|---|---|---|
| B1 | A la Guia de preguntes documentades seleccionar «A partir de quina edat es pot exercir el dret d'accés?» i prémer Consulta la resposta documentada | El corpus retorna «setze anys», Llei 19/2014 i avís de vigència no certificada |
| B2 | Agents documentals, perfil Dret, preguntar «Quin recurs d’alçada es pot presentar davant del superior jeràrquic?» | Fitxa Recurs d'alçada i article 121, sense afirmar resolució oficial |
| B3 | Deute, interessos i inflació, conservar hipòtesis fictícies inicials i prémer Compara els escenaris fiscals | Resultat fictici; exportació JSON disponible |
| B4 | Expedients d'estudi, model plurianual per defecte, seleccionar referència d'edat opcional, crear, descarregar expedient compacte, seleccionar el mateix JSON i verificar | Expedient calculat; Resultats reproduïts; Referències documentals coincidents si s'ha seleccionat referència |
| B5 | Verificar privacitat i accés en Settings; no revelar secrets | Private, CPU Basic, generatiu desactivat; llista efectiva d'accés i configuració autoritzada |

Els resultats B1 i B2 són esperats del corpus del candidat, no dictàmens de dret vigent. En fallada, documentar i aïllar la causa; reversió guardada a RC.2 si es confirma regressió. No donar per superat el conjunt per una captura parcial.

## C. Revisions independents

- Accessibilitat: revisar teclat, focus, contrast en estats normals/errors, zoom/reflow, lector de pantalla i ús real. Registrar entorn, criteri, evidència i incidències; no afirmar conformitat WCAG completa sense auditoria.
- Editorial: revisar 16 fitxes i 19 preguntes de l'edició 2. Usar REVISIO_EDITORIAL_ED2.md, fitxes_revisades.json, cobertura.json i manifest_corpus.json; contrastar publicació oficial, vigència, interpretació i omissions indicades. Registrar revisió competent, data, font, correccions i decisió. No alterar el corpus original ni aprovar-lo per defecte.
- Privacitat i allotjament: titular, assessorament i proveïdor han de confirmar responsabilitats, contacte, ubicació i transferències, registres, retenció, accés i condicions contractuals aplicables al pla concret. Una nota tècnica o document públic del proveïdor no acredita les condicions del compte. No es dona per feta una DPA aplicable.

## D. Decisió final

Congelar commit i paquet, documentar portes superades amb evidència i les incidències pendents. No publicar release estable ni obrir el Space fins a les autoritzacions específiques i portes aplicables. Es distingeix l'edició del codi font obert del servei allotjat; no es presenta el perfil documental com a IA generativa operativa. Les proves de l'aplicació no acrediten la seguretat absoluta ni el compliment jurídic. No s'incrementen costos.

## Seguiment administratiu — 13/12/2026

A1 confirmat per captura: 0 col·laboradors i cap invitació visible. A2: lectura per defecte i creació/aprovació de PR desactivada verificades per captura; aprovació de tots els contribuïdors externs confirmada després de desar pel titular. A5 verificat per API. A3 i A4 encara oberts: només es pot confirmar la instal·lació accessible del connector autoritzat, no una enumeració exhaustiva de credencials o Apps. No cal repetir les comprovacions A1/A2 llevat de canvi de configuració. [Registre de governança](GITHUB_HARDENING.md). Les portes B i C conserven el seu estat parcial/pendent.

A3 superat per captura: cap deploy key. A4 parcial: inventari visual d'Apps del compte disponible, abast efectiu per repositori i permisos pendents. Revisar Settings → Integrations → GitHub Apps del repositori i, si escau, Configure de cada integració amb accés a SobiranIA. No cal repetir A3 ni modificar les altres integracions sense revisar-ne l'abast.

## Decisió A4 — integracions

El titular ha decidit conservar les Apps ja autoritzades i els seus permisos actuals per al seu propi desenvolupament, sense ampliar-los ni donar permisos humans a contribuïdors externs. La proposta de restringir indiscriminadament totes les altres Apps queda substituïda. Vegeu [distinció d'identitat i risc residual](GITHUB_HARDENING.md). Es registra la decisió de configuració com a resolta, no una auditoria dels permisos efectius o del funcionament intern de cada servei. No cal repetir captures d'Apps per aplicar aquesta decisió. B i C continuen pendents en els apartats no comprovats.

## Acceptació B1 — 13/12/2026

B1 superat per captura de l'operador: resposta esperada del corpus, font, data i advertiment de vigència no certificada. Vegeu [acta RC.3](TRANSFERENCIA_PRIVADA_RC3.md). No cal repetir B1 ni la consulta documental anterior. B2–B4 continuen pendents en HF; B5 parcial (metadades i generatiu segons visor verificats, accés efectiu i proveïdor pendents). Les proves locals del ZIP a 320 px han passat; no substitueixen aquestes portes.

## Acceptació B2

Recuperació de fitxa revisada per agent jurídic explícit, font article 121 i avisos documentals esperats: verificada per captures. Selecció automàtica no resol l'àmbit d'aquesta pregunta; missatge de manca de fitxa original ambigu respecte del corpus revisat. Vegeu [acta RC.3](TRANSFERENCIA_PRIVADA_RC3.md). Incidència de claredat i cobertura registrada, no tancada. No cal repetir B2. Resten B3/B4 i B5 parcial; revisions independents pendents.

## Acceptació B3

Càlcul i visualització del simulador fiscal confirmats per captures, incloent trajectòries, sensibilitat, avís de dades fictícies, SHA-256 visible i disponibilitat del botó JSON. No es confirma la descàrrega efectiva ni el hash per comparació independent a partir de la captura. [Acta RC.3](TRANSFERENCIA_PRIVADA_RC3.md). No cal repetir el càlcul. Resta B4 (creació, descàrrega i verificació d'expedient) i B5 parcial; les revisions independents continuen pendents.

## Acceptació B4

Fitxer compacte exportat aportat per l'operador. Verificació local amb el codi del ZIP original RC.3: empremta interna, hipòtesis, resultats, corpus i referència coincidents; regeneració del contingut idèntica. Dues proves d'alteració en còpies detectades (empremta exterior inconsistent i, després de recalcular-la sola, resultats no reproduïts). No es requereix repetir la creació ni descarregar el fitxer novament. La reimportació/verificació mitjançant la interfície allotjada no s'ha observat; es conserva aquesta distinció. B5 parcial i C pendents. Vegeu [acta RC.3](TRANSFERENCIA_PRIVADA_RC3.md).

## Proper pas operatiu

[Decisió de llançament RC.3](DECISIO_LLANCAMENT_RC3.md). No repetir proves superades. Reimportar l'expedient ja descarregat a la UI allotjada i verificar Settings sense revelar valors de secrets. La documentació pública del proveïdor no acredita els controls específics del compte ni substitueix les revisions independents. No es publica cap release ni Space.

B4 completat en l'abast previst per captura de reimportació: resultats reproduïts, referències documentals coincidents i model plurianual coincident. Vegeu acta RC.3. No cal repetir B4. B5 i C pendents; incidències B2/B3 preservades.

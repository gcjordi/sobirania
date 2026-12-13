# Protecció de GitHub — preparació de llançament

13/12/2026. Font públic gcjordi/sobirania, branca main. L'operador confirma Immutable Releases i Private Vulnerability Reporting. Verificació independent d'aquestes dues opcions no disponible. API GitHub: main no protegida i cap ruleset en la consulta anterior al canvi. No s'ha modificat la configuració automàticament: el connector permet llegir rulesets, però no crear-los ni modificar-los.

## Fase inicial proposada (pendent d'importar)

- [main.json](github-rulesets/main.json): protegeix exclusivament main contra eliminació i force push. Sense bypass. Els commits fast-forward normals no es prohibeixen.
- [version-tags.json](github-rulesets/version-tags.json): protegeix les etiquetes v* contra eliminació i force push, sense restringir-ne la creació. Sense bypass. La immutabilitat de releases publicades depèn addicionalment d'Immutable Releases.

Aquests fitxers són propostes, no configuració activa ni garantia de protecció de tots els tags. Basats en l'esquema de les [receptes oficials](https://github.com/github/ruleset-recipes) i les [regles documentades](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets). No requereixen cap pla de pagament per a un repositori públic. Importar cada JSON a Settings → Rules → Rulesets → New ruleset → Import a ruleset; revisar el target, Active, dues proteccions i bypass buit; crear. No activar altres opcions per defecte sense revisió. No es prova una eliminació ni force push reals. Verificar després per API i amb un commit fast-forward no destructiu.

## Fase de governança posterior

Aquesta fase inicial no exigeix pull requests ni CI prèvia al merge i no és un hardening complet. Cal migrar els workflows obligatoris a validació de PR (ara la majoria només s'executen a push main o manualment), comprovar noms de checks i una PR de prova, i valorar requisits de PR i checks segons el mandat de delegació actualitzat al final del document. No habilitar ara checks que no s'executen sempre, requisits de signatures no provats o aprovacions independents inexistents. Revisar també permisos Actions, secrets scanning, dependències i procediment de publicació de release immutable. No canviar el Space.

## Proteccions inicials verificades — 13/12/2026

API GitHub: [29428334](https://github.com/gcjordi/sobirania/rules/29428334) i [29428359](https://github.com/gcjordi/sobirania/rules/29428359), enforcement active, deletion i non_fast_forward, filtres refs/heads/main i refs/tags/v*, bypass buit. Branca main protected=true. No s'han executat escriptures destructives. Les opcions Immutable Releases i Private Vulnerability Reporting continuen confirmades per l'operador, no per API independent.

## Segona fase en validació per PR

Els nou workflows de consolidació s'executen ara també en pull_request contra main, sense filtre de paths en aquest esdeveniment; els triggers push existents es mantenen. Tots tenen contents: read, checkout sense persistir credencials, runners allotjats, cap secret de desplegament ni pull_request_target. Els laboratoris històrics i experiments amb models no són checks obligatoris. El paquet i les proves executades en una PR corresponen al merge provisional de GitHub, no a una release ni al Space. Cal observar tots els checks a la PR de prova i verificar els noms i la integració abans de decidir qualsevol canvi de ruleset segons el mandat actualitzat. No es demanen aprovacions de tercers fictícies; la revisió independent i el control de canvis de workflows són qüestions separades. Les proteccions noves encara no estan actives.

## Mandat de mantenidor únic i delegació — 13/12/2026

El titular @gcjordi conserva el control exclusiu sobre les contribucions de terceres persones, l'administració i l'accés oficial. Ha aclarit expressament que aquesta limitació no afecta l'assistent de desenvolupament autoritzat: manté autonomia per desenvolupar, fer commits fast-forward directes a main, executar proves, crear i integrar PR pròpies i corregir errors sense vistiplau individual, dins l'abast del projecte. No s'integra una contribució externa sense autorització concreta del titular. Es mantenen les portes específiques de release estable, visibilitat pública del Space, riscos i costos.

- Mantenir els rulesets 29428334 i 29428359 actius, sense bypass, sense eliminació ni force push. No activar PR obligatòria universal ni checks previs obligatoris a main que bloquegin els commits normals del mantenidor i de l'assistent delegat. Es conserva CI de PR i push com a control tècnic i evidència; es revisen els resultats i es corregeixen regressions.
- CODEOWNERS global i CONTRIBUTING identifiquen la governança, no són per si sols una barrera d'accés. GitHub no distingeix necessàriament el titular de l'eina que actua amb la seva credencial. No crear bypass general, ni concedir write/admin a tercers per resoldre aquesta limitació. No activar auto-merge (false verificat).
- Verificar manualment Collaborators (cap tercer amb write), deploy keys, GitHub Apps i credencials de tokens; el connector no permet enumerar aquestes configuracions. Preservar el connector autoritzat de desenvolupament. Actions: aprovació de workflows per a contribuïdors externs, token per defecte read-only, sense permís de crear o aprovar PRs amb Actions; revisar canvis de workflows abans d'aprovar. No executar codi extern amb secrets ni runners propis. Aquests ajustos d'Actions no substitueixen ni han d'anul·lar els permisos de l'assistent autoritzat via connector.
- Els nou jobs tenen noms exclusius i s'executen en PR contra main, sense filtre de paths; els triggers push de les proves operatives es mantenen. Per a contribucions externes, CI verda i decisió explícita del titular abans d'integrar. Els canvis propis delegats poden seguir el flux directe o PR segons conveniència, sense autorització repetitiva.
- El mandat anterior d'exigir autorització específica per a cada merge propi i la proposta de PR obligatòria universal queden substituïts per aquest criteri. No s'han alterat les proteccions actives ni el Space.

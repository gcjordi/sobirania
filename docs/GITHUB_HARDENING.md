# Protecció de GitHub — preparació de llançament

13/12/2026. Font públic gcjordi/sobirania, branca main. L'operador confirma Immutable Releases i Private Vulnerability Reporting. Verificació independent d'aquestes dues opcions no disponible. API GitHub: main no protegida i cap ruleset en la consulta anterior al canvi. No s'ha modificat la configuració automàticament: el connector permet llegir rulesets, però no crear-los ni modificar-los.

## Fase inicial proposada (pendent d'importar)

- [main.json](github-rulesets/main.json): protegeix exclusivament main contra eliminació i force push. Sense bypass. Els commits fast-forward normals no es prohibeixen.
- [version-tags.json](github-rulesets/version-tags.json): protegeix les etiquetes v* contra eliminació i force push, sense restringir-ne la creació. Sense bypass. La immutabilitat de releases publicades depèn addicionalment d'Immutable Releases.

Aquests fitxers són propostes, no configuració activa ni garantia de protecció de tots els tags. Basats en l'esquema de les [receptes oficials](https://github.com/github/ruleset-recipes) i les [regles documentades](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets). No requereixen cap pla de pagament per a un repositori públic. Importar cada JSON a Settings → Rules → Rulesets → New ruleset → Import a ruleset; revisar el target, Active, dues proteccions i bypass buit; crear. No activar altres opcions per defecte sense revisió. No es prova una eliminació ni force push reals. Verificar després per API i amb un commit fast-forward no destructiu.

## Fase de governança posterior

Aquesta fase inicial no exigeix pull requests ni CI prèvia al merge i no és un hardening complet. Cal migrar els workflows obligatoris a validació de PR (ara la majoria només s'executen a push main o manualment), comprovar noms de checks i una PR de prova, i només llavors activar requisits de PR i checks, amb política realista de revisió per a un mantenidor individual. No habilitar ara checks que no s'executen sempre, requisits de signatures no provats o aprovacions independents inexistents. Revisar també permisos Actions, secrets scanning, dependències i procediment de publicació de release immutable. No canviar el Space.

## Proteccions inicials verificades — 13/12/2026

API GitHub: [29428334](https://github.com/gcjordi/sobirania/rules/29428334) i [29428359](https://github.com/gcjordi/sobirania/rules/29428359), enforcement active, deletion i non_fast_forward, filtres refs/heads/main i refs/tags/v*, bypass buit. Branca main protected=true. No s'han executat escriptures destructives. Les opcions Immutable Releases i Private Vulnerability Reporting continuen confirmades per l'operador, no per API independent.

## Segona fase en validació per PR

Els nou workflows de consolidació s'executen ara també en pull_request contra main, sense filtre de paths en aquest esdeveniment; els triggers push existents es mantenen. Tots tenen contents: read, checkout sense persistir credencials, runners allotjats, cap secret de desplegament ni pull_request_target. Els laboratoris històrics i experiments amb models no són checks obligatoris. El paquet i les proves executades en una PR corresponen al merge provisional de GitHub, no a una release ni al Space. Cal observar tots els checks a la PR de prova i verificar els noms i la integració abans de preparar el ruleset obligatori. No es demanen aprovacions de tercers fictícies; la revisió independent i el control de canvis de workflows són qüestions separades. Les proteccions noves encara no estan actives.

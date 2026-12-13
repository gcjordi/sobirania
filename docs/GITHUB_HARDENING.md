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

## Mandat de mantenidor únic — 13/12/2026

El titular @gcjordi ha establert que tota integració, release, desplegament i concessió d'accés oficial requereix el seu control explícit. El repositori continua públic; contribucions per forks i PR, cap permís d'escriptura a tercers. Es proposen CODEOWNERS global i CONTRIBUTING. La configuració de protecció següent és una proposta, no aplicada encara.

- Auto-merge=false verificat per API. No usar auto-merge ni bots de merge autònom. Les integracions amb permisos d'escriptura poden actuar com el titular; revisar-les i revocar les innecessàries. El connector de treball només proposa i executa merges concrets amb autorització expressa, no és una separació tècnica d'identitat.
- Ruleset addicional main: PR obligatòria, nou checks amb noms exclusius i origen GitHub Actions (app 15368 observada), branca actualitzada, sense bypass. Es proposen zero aprovacions formals obligatòries perquè el titular no pot autoaprovar una PR creada amb la seva identitat. Això NO significa merge automàtic: només el titular ha de conservar write/admin i decidir manualment. CODEOWNERS identifica el responsable, però no és una porta d'aprovació obligatòria en aquesta configuració. Si s'afegeixen altres persones amb write, cal redissenyar la política abans de concedir l'accés.
- Verificar manualment Collaborators (cap tercer amb write), deploy keys, GitHub Apps i credencials de tokens; el connector no permet enumerar aquestes configuracions. Actions: aprovació de workflows per a tots els contribuïdors externs, token per defecte read-only, sense permís de crear o aprovar PRs amb Actions; revisar canvis del workflow abans d'aprovar. No executar codi extern amb secrets ni runners propis.
- S'han renomenat els nou jobs per evitar ambigüitats amb els laboratoris i el doble trigger push/PR del nucli fora de main. Tornar a comprovar els noms i resultats abans d'importar la regla. No fusionar aquesta PR sense autorització del titular. No alterar les dues regles actives d'historial i tags.

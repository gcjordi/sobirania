# Contribuir a SobiranIA

SobiranIA és un projecte cívic independent de codi obert (AGPL). Les contribucions externes són benvingudes mitjançant issues, forks i pull requests. No confereixen permisos d'escriptura, administració, publicació ni desplegament al repositori oficial.

## Governança de mantenidor únic

El titular i mantenidor responsable del repositori oficial és @gcjordi. Les contribucions de terceres persones requereixen la seva autorització explícita abans d'integrar-les. El mantenidor pot delegar el desenvolupament propi del projecte a eines assistides autoritzades, amb autonomia per crear branques i commits, executar CI i integrar canvis propis mitjançant pull requests sense confirmació individual, subjecte a les proteccions i comprovacions obligatòries de la branca main. Aquesta delegació no concedeix permisos a contribuïdors externs ni autoritza acceptar les seves propostes sense decisió del titular. Les proves verdes no substitueixen aquesta decisió per a contribucions externes. La publicació estable, els canvis de visibilitat, l'accés de tercers i els desplegaments segueixen les autoritzacions i portes específiques del projecte.

## Procediment

1. Treballa en un fork i obre una PR amb abast acotat, motivació, tests i limitacions.
2. No adjuntis credencials, dades personals, claus, pesos privats ni informes de vulnerabilitat a una issue o PR pública. Vegeu [SECURITY.md](SECURITY.md) per al canal privat.
3. El mantenidor revisa el codi, dependències i canvis de workflows abans d'autoritzar l'execució de contribucions externes quan GitHub requereixi aprovació. No s'utilitzen runners propis ni secrets de desplegament en CI de contribucions.
4. Per a contribucions externes cal superar les comprovacions exigides i obtenir decisió explícita del mantenidor sobre el canvi concret. El mantenidor o la seva eina delegada executa el merge després de l'autorització. Les proves no substitueixen revisió humana.
5. Les releases i desplegaments requereixen una decisió diferenciada. No modifiquis serveis allotjats ni facis proves de càrrega o explotació sense autorització expressa.

El codi de governança, workflows i CODEOWNERS també pertany al mantenidor. Les condicions de la llicència continuen vigents: aquest procediment no restringeix els usos legítims de forks independents ni impedeix que tercers publiquin les seves pròpies còpies d'acord amb la llicència. No representen una release oficial.

### Eines de desenvolupament autoritzades

El titular pot utilitzar diferents eines vinculades al seu compte i delegar-hi desenvolupament propi. Aquesta autorització no s'estén a altres persones que utilitzin les mateixes eines. Les contribucions externes continuen subjectes al procediment anterior, independentment de l'eina amb què s'hagin preparat. No s'autoritzen accessos compartits ni integracions automàtiques de contribucions externes sense decisió del titular.

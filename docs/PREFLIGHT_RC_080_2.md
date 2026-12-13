# Acta tècnica i preflight de distribució privada — 0.8.0-rc.2

Data 13/12/2026. Expedient posterior al candidat, no inclòs en el paquet ni modificació de la versió. Estat: **preparat; autorització explícita de l'operador pendent**. No autoritza exposició pública ni certifica compliment o absència de vulnerabilitats.

## Resultat del candidat

Font GitHub públic: 074d5d3573f2ca6f475a49a70ac0083a447309ba. Tots nou workflows push d'aquest commit finalitzats amb success.

| Control | Execució | Resultat |
|---|---|---|
| Nucli | [49150922741](https://github.com/gcjordi/sobirania/actions/runs/49150922741) | 361 proves, registre i JS |
| Docker | [49150922679](https://github.com/gcjordi/sobirania/actions/runs/49150922679) | Superat |
| Guardian | [49150922809](https://github.com/gcjordi/sobirania/actions/runs/49150922809) | Superat |
| Chromium | [49150922755](https://github.com/gcjordi/sobirania/actions/runs/49150922755) | 1440 i 390 px, cinc simuladors, quatre exportacions, sense peticions externes automàtiques ni errors JS |
| Dependències | [49150922734](https://github.com/gcjordi/sobirania/actions/runs/49150922734) | 42 components SBOM, 39 paquets OS, 0 CRITICAL, 0 HIGH, 5 MEDIUM, 1 LOW, 0 UNKNOWN |
| Confinament | [49150922738](https://github.com/gcjordi/sobirania/actions/runs/49150922738) | 19/19, 11/11 sondes explícites, 0 denegacions durant bateria, 713 mostres maps sense biblioteques objectiu observades; no sandbox ni control desplegat |
| Paquet | [49150922881](https://github.com/gcjordi/sobirania/actions/runs/49150922881) | 81 fitxers verificats, dues generacions idèntiques |
| mTLS | [49150922747](https://github.com/gcjordi/sobirania/actions/runs/49150922747) | Superat |
| Multinode | [49150922733](https://github.com/gcjordi/sobirania/actions/runs/49150922733) | 6 transaccions, no persistència, xarxa interna, 0 ports publicats, claus segregades |

SHA-256 del ZIP intern verificat: `5b1cbddad398dd7e92085de9bc7ab76ff2df953baa5e83dd89c42debfbb6c553`. [Artefacte del paquet](https://github.com/gcjordi/sobirania/actions/runs/49150922881/artifacts/16691925968); [artefacte de l'auditoria](https://github.com/gcjordi/sobirania/actions/runs/49150922734/artifacts/16692090848). Artefactes temporals de CI, no release. La porta de dependències del candidat està superada; 43 troballes Debian no observades com HIGH/CRITICAL amb la nova base, no 43 correccions individuals. Es mantenen les 6 troballes no bloquejants a l'informe complet. La reconstrucció APK no és immutable i el runtime allotjat no ha estat escanejat. Manifest del corpus edició 2: `6e3e97711d31f6ead41d4e97af2f43413b37fcf7f1dd02cf1fa1a4d9bded49d9`.

## Preflight del Space

Space gcjordi/SobiranIA-PILOT: metadades consultades, private, RUNNING, Docker, CPU Basic sol·licitada i activa, HEAD ce8a496628dbfdcb8a50f0225a2e3938517cdb1f (versió 0.6.7 documentada). No s'ha verificat el visor autenticat ni la llista efectiva d'accés, xarxa, privilegis o retenció de registres. No s'han fet proves de càrrega al servei.

Comparació dels OID Git dels 79 fitxers explícits del paquet contra l'inventari complet del Space: 40 idèntics, 15 modificats, 24 altes. No hi ha cap fitxer font a eliminar. Els altres dos fitxers existents són .gitattributes (preservar) i ORIGEN.json (actualitzar amb origen del candidat). El MANIFEST.json del paquet és metadada generada; si es copia, comprovar l'empremta i correspondència amb el paquet, sense incloure .gitattributes com a font GitHub. No copiar fitxers de laboratori ni claus ni credencials. Llistat de 79 OID a continuació.

| `.dockerignore` | `ba28d3ff9038d1e01be5af73808fa5d1861ff195` | Actualització |
| `.gitignore` | `8212f995f4ffc436a4d3164dbc37abdb40dcf8a7` | Actualització |
| `Dockerfile` | `7895e798de630d885c1509ca442e2dab384115ad` | Actualització |
| `LICENSE` | `0ad25db4bd1d86c452db3f9602ccdbe172438f52` | Idèntic |
| `README.md` | `fe2976b3320b7fdb0aeb41a3b9790743f77f48ff` | Actualització |
| `SECURITY.md` | `47c1af07e886c7279eef951e3af37c41ea40e684` | Alta |
| `docs/ACCEPTACIO_PILOT.md` | `35aec739ee8faa9bfa4cea55a6231b5dc19ee51e` | Actualització |
| `docs/ACCESSIBILITAT.md` | `d8316d81768173caf6573e69290ac27f9a189674` | Alta |
| `docs/AGENTS.md` | `3248c3db6ec2b43a336bdc22d9e099f1a3f4be1b` | Idèntic |
| `docs/ARQUITECTURA.md` | `0e03ff02993a5753569a3b67d34dfc95b8894836` | Actualització |
| `docs/COBERTURA.md` | `21a1d2e7aa515c0973edb574dd8161112149110e` | Idèntic |
| `docs/CONFIANCA.md` | `cbb77c885211c4f5bae89d80aa7601c2a8fb2e40` | Alta |
| `docs/CONNECTOR_IDESCAT.md` | `283bf23166858e103011d4d27331c8808ca9881e` | Actualització |
| `docs/COORDINADOR.md` | `bf2d12eea6399fd32a433dcb22f8270165bf2a85` | Idèntic |
| `docs/CORPUS.md` | `ef5086567098ec9ecd260838224074e26c029550` | Idèntic |
| `docs/DECISIO_RC_080.md` | `4b12c94f61e87391e7f32ec909fa02db909aef86` | Alta |
| `docs/DEMOGRAFIA.md` | `8ec2e48c56df7cf871c339aff8c5b802e8c479c8` | Idèntic |
| `docs/DEPENDENCIES.md` | `e28d56f5cc13576c5244edf8e9aaafe3b286a820` | Alta |
| `docs/DISTRIBUCIO.md` | `7d50aebfd6690da7ac153850e675257415df3221` | Alta |
| `docs/EXPEDIENTS.md` | `a5420ca8d424230bbbe18ccbd3e92e9b7e5d3050` | Actualització |
| `docs/FEDERACIO_LAB.md` | `a5499dc0a49e2b5b19ca13b9872de13af1b65fee` | Alta |
| `docs/FISCAL.md` | `a6695879169bff34d6b5215c340802f5c5b8b52c` | Idèntic |
| `docs/IDENTITAT.md` | `b3b0f685a3ca0bfadc4ba14cbb6dcd1322650679` | Alta |
| `docs/INTEGRAT.md` | `5770f3955d54a37ee152f0b4348877188b29290b` | Idèntic |
| `docs/INTERCANVI.md` | `e2fe242afb7b63850d4edc81c4bce1398fce17b5` | Alta |
| `docs/INTEROPERABILITAT.md` | `0c5728e9c9ad075eeccb0ad4f44c7a639be5bbd7` | Alta |
| `docs/ITINERARIS.md` | `aaace7a41bce0f2446aef5e3b18157ac6b0d6310` | Idèntic |
| `docs/LABORATORI_PAIS.md` | `129bb404d6302803b47e9f146861887454d09fcb` | Idèntic |
| `docs/LABORATORI_REAL.md` | `232ab6dfd3f35eff307ecdb452da54041216144e` | Idèntic |
| `docs/LLANCAMENT.md` | `29e5edec3e970a0db689ece03a06b613a4eae75e` | Alta |
| `docs/MOTOR_GENERATIU.md` | `d8ffccfe39ae2563ceeed56db2767c116ccff987` | Idèntic |
| `docs/PILOT.md` | `c3ae3b368f9065640bfdcb8eec390741ccb9550f` | Actualització |
| `docs/PRINCIPIS.md` | `4e819bc1a8f1bdaa52c76eabf0a9e6c461e62742` | Idèntic |
| `docs/PRIVACITAT.md` | `50f9a5801d3f0857f2e042cc390a62ae1be5631c` | Alta |
| `docs/RC_080.md` | `d2cfb8da57fe8113491b95198cc4a2f1028c003c` | Alta |
| `docs/RC_080_2.md` | `d630247c03fda5e556dd122c96d9142d6f2c1983` | Alta |
| `docs/RECEPCIO.md` | `36e9cc3f9fef6dd4ddb414035e8cbddb7a73c7f0` | Alta |
| `docs/REGISTRE.md` | `3b35a827d7dfe396383b26d85a9735322345cf73` | Idèntic |
| `docs/REVISIO_EDITORIAL_ED2.md` | `03b6f3887c1dbf725f3f29401263183392d1f295` | Alta |
| `docs/RISC_RESIDUAL.md` | `efba50c409985aa118c455a407026b3c9e94c270` | Alta |
| `docs/SEGURETAT.md` | `0e180e505c4b7569d2677601fcab2dc1d253eacd` | Actualització |
| `docs/SEMANTIC.md` | `cd0bdc9270dabab43c74191d427d11fbb234654e` | Idèntic |
| `requirements-generatiu.txt` | `1e9b76f626fbc8176a8dfee17d7c1b748fe99feb` | Idèntic |
| `sobirania/__init__.py` | `3ef81ef3453211bd072926e3b9647cebe86b43e6` | Actualització |
| `sobirania/agents.py` | `5e2863488dd0cfaf1d230fd672b0953e23e7f018` | Idèntic |
| `sobirania/client.py` | `88c090a1aa4a89b58c95c93b1154bec2ea9754fe` | Alta |
| `sobirania/cobertura.json` | `186f273edaf6bedde74f056efebce289c295bd81` | Idèntic |
| `sobirania/cobertura.py` | `3f268e920e56c104231457b112d7a983ac68f29c` | Idèntic |
| `sobirania/coneixement.py` | `0aacc4b18d65360b04afb7c887326ada9ad2fe40` | Idèntic |
| `sobirania/confianca.py` | `7411b222620e6827cb660cb053edb678820a2bc3` | Alta |
| `sobirania/contracte.json` | `b1732151bb420fbc207903dab9ce3513723ddada` | Alta |
| `sobirania/contracte.py` | `fc341a1b79f8da0a1ccf6951101e436e45493b71` | Alta |
| `sobirania/coordinador.py` | `c776ef5f3c50abda70c046ede15ddd051c7e8c6b` | Idèntic |
| `sobirania/core.py` | `c2982d765c5990dd26f4b76653ec57f7dcae622e` | Idèntic |
| `sobirania/corpus.py` | `6add9147e3a69294a148e1b799664237cfd66bb2` | Idèntic |
| `sobirania/corpus_fonts.json` | `33783174fa14bbd4235319ce72c6bf65c08ca9ce` | Idèntic |
| `sobirania/demografia.py` | `395c53e9312b5726fb78a881494ae5d5e7a645b3` | Idèntic |
| `sobirania/evidencies.py` | `cf4747b34044d7e3502390e333cd9d178c2cced1` | Idèntic |
| `sobirania/expedients.py` | `9979aaca4c0fba002327ed707141fa769bae67b8` | Idèntic |
| `sobirania/fiscal.py` | `de262ac6778625d26f14857693e783445950e8c6` | Idèntic |
| `sobirania/fitxes_revisades.json` | `51bbadc8055f5117d9405711e9d1c87c5d6d8683` | Idèntic |
| `sobirania/fonts.json` | `db346bb87026c2492b44038cf6b00e0980fd640f` | Idèntic |
| `sobirania/generatiu.py` | `42b904e14c2a592b2dd24c3df6a20c7952047092` | Idèntic |
| `sobirania/guardian.py` | `66a641c4e1abf86d7366d6c31c22042ab57bc801` | Idèntic |
| `sobirania/identitat.py` | `7e8c328d29ee1c5711b617512eb5fa92201c32a5` | Alta |
| `sobirania/idescat.py` | `b77755fe62e84ff0eae7ec8505cfb078efdb5d5c` | Idèntic |
| `sobirania/integrat.py` | `bb573f0814c4639d97457deebc3e9534a3f5d020` | Idèntic |
| `sobirania/intercanvi.py` | `afe434e075c96bbec2703115088511b39fdd2180` | Alta |
| `sobirania/itineraris.py` | `782823fb82e7f486d793b932ec92e148bd80f142` | Idèntic |
| `sobirania/laboratori.py` | `bd97a1064d0e223f67a1f5dd7347412ea152a2c0` | Idèntic |
| `sobirania/magatzem.py` | `ff5f5410288bd650c9342c997d7b60de6eaf88da` | Idèntic |
| `sobirania/manifest_corpus.json` | `0a6a31e9311bf1d45342f255825f7b3380d6aa1a` | Idèntic |
| `sobirania/politica.py` | `5ef97688dca6390dae2de001d009db83faf8285c` | Idèntic |
| `sobirania/recepcio.py` | `3a5920d196ff598b863ff5ff945f9bc2eea2a67a` | Alta |
| `sobirania/registre.py` | `150819d3692568114ad25ea72935cb56b3af64c2` | Idèntic |
| `sobirania/server.py` | `e34abbbcc316322273a2c80371fefc91c8e6f3cb` | Actualització |
| `web/app.js` | `f03ffa717e57d14cbc477112ca7486b4cc090977` | Actualització |
| `web/index.html` | `36aad5d7edc7bc63e08913068aa145c5417c5cfe` | Actualització |
| `web/style.css` | `3dcaa964bffc966884e19358e6331a14ca33dcd7` | Actualització |

## Procediment condicionat a autorització

1. Autorització explícita de l'operador del commit 074d5d3573f2ca6f475a49a70ac0083a447309ba, mantenint Space privat, CPU Basic, mateixes persones autoritzades, motor generatiu desactivat, ús de dades sintètiques. No és acceptació de riscos per a un servei públic. Confirmar de nou HEAD, visibilitat i maquinari; si hi ha divergència, interrompre.
2. Obtenir els fitxers del commit fixat i verificar OID, actualitzar només els 39 fitxers font necessaris i ORIGEN.json; incorporar MANIFEST.json només si es pot reproduir exactament i verificar. Conservar .gitattributes i els 40 fitxers idèntics. Operació atòmica amb parentCommit igual al HEAD anterior. Comprovar després els 79 OID, origen, visibilitat i maquinari. No canviar GitHub, configuració HF ni maquinari durant la transferència. No declarar desplegament funcional fins a l'acceptació.
3. Amb la sessió autenticada de l'operador, comprovar visor, versió 0.8.0-rc.2, català, guia normativa, agent, simulació, exportació i verificació d'expedient fictici. Confirmar avís de privacitat, cap error i generatiu desactivat. Comprovar contracte 28 operacions si hi ha accés autenticat a l'API; cap prova d'explotació/càrrega. Fer acta de controls verificats/desconeguts; no publicar captures amb informació sensible. Confirmar llista d'accés i configuració efectiva del proveïdor fins on permeti la interfície.
4. Si hi ha fallada, recuperar el contingut del commit HF ce8a496628dbfdcb8a50f0225a2e3938517cdb1f en un nou commit verificable sense reescriure historial, retirant només les altes de la transferència, i comprovar els OID i runtime. No obrir el Space per resoldre problemes d'accés.
5. Resten la revisió jurídica independent, accessibilitat humana, privacitat/operació, controls GitHub i autorització de distribució estable i pública. L'operador ha confirmat Immutable Releases i Private Vulnerability Reporting; verificació independent no disponible. API GitHub: main no protegida i cap ruleset a la consulta. No s'ha publicat cap release.

Cap desplegament executat en aquesta acta. La decisió anterior RC.1 continua històrica i no autoritza la RC.2.

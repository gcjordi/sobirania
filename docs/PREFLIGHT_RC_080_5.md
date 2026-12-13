# Preflight RC.5 — visor incrustat dels dos entorns

13/12/2026. Font exacta ccf74f5581bfaa3c154c5df60b8739b6fc29cf67. [Notes RC.5](RC_080_5.md). Causa probable del bloqueig al segon Space: excepció CSP vinculada només a l'identificador PILOT. Proves de capçaleres confirmen la correcció local, no les capçaleres efectives del proxy allotjat. Cap autorització de desplegament o publicació implícita.

## CI verificada
- [Auditoria de dependències del pilot — 49165345000](https://github.com/gcjordi/sobirania/actions/runs/49165345000): success.
- [Proves del nucli — 49165345082](https://github.com/gcjordi/sobirania/actions/runs/49165345082): success.
- [Validació del contenidor pilot — 49165345068](https://github.com/gcjordi/sobirania/actions/runs/49165345068): success.
- [Paquet candidat verificable — 49165345031](https://github.com/gcjordi/sobirania/actions/runs/49165345031): success.
- [Laboratori federació multinode Docker — 49165345102](https://github.com/gcjordi/sobirania/actions/runs/49165345102): success.
- [Laboratori federació mTLS — 49165345038](https://github.com/gcjordi/sobirania/actions/runs/49165345038): success.
- [Acceptació en navegador — 49165345099](https://github.com/gcjordi/sobirania/actions/runs/49165345099): success.
- [Confinament del perfil documental — 49165345044](https://github.com/gcjordi/sobirania/actions/runs/49165345044): success.
- [Acceptació de seguretat del pilot — 49165345029](https://github.com/gcjordi/sobirania/actions/runs/49165345029): success.

Nucli 373 proves incloses quatre noves de política i HTTP, i manifest corpus intacte 6e3e97711d31f6ead41d4e97af2f43413b37fcf7f1dd02cf1fa1a4d9bded49d9. Capçaleres: els dos identificadors exactes de servidor permeten només origen d'emmarcat https://huggingface.co; altres identificadors i variable absent DENY, CSP frame-ancestors 'none'. Capçaleres i query no activen l'excepció. Guardian 19/19. Navegador 1440/390 px: cinc simuladors, quatre exportacions, agents i coordinador, cap error JS o petició externa als fluxos provats. Auditoria CI: 41 components, 39 paquets OS, Lingua 2.2.0, runtime sense instal·ladors; 0 CRITICAL/HIGH/MEDIUM/LOW/UNKNOWN. No equival a escaneig HF, autenticació ni garantia absoluta.

Paquet: 85 fitxers, reconstrucció idèntica. SHA-256 ZIP intern 6f0449452eb02ed2f76107198e68cad01cd5c9703c6bbacd549326642980ac8e. [Artefacte](https://github.com/gcjordi/sobirania/actions/runs/49165345031/artifacts/16697810944), SHA-256 exterior 7f033b694cec631ccd7ae42f71c4669a660ec8c216668df6f448ade38220b589. [Auditoria](https://github.com/gcjordi/sobirania/actions/runs/49165345000/artifacts/16697841720), SHA-256 exterior c7b787637bce1e493594b657a7c871fe150ba18da67cb63beb6d32082836ae90. Artefactes temporals de CI.

## Preflight
PILOT RC.4 1fdc960cb517d08786b83887f913f721954baf00; SobiranIA RC.4 b885f5ae46b5986d4200f4a510c47c4bfc644e04. 85/85 fitxers coincidents; ambdós privats CPU Basic RUNNING per metadades. Dels 83 fitxers font RC.5: 76 idèntics, 6 modificats, 1 nou(s). ORIGEN.json i MANIFEST.json s'actualitzarien; .gitattributes es conserva. 9 escriptures i zero eliminacions.

| Fitxer | OID font | Operació |
|---|---|---|
| `.dockerignore` | `ba28d3ff9038d1e01be5af73808fa5d1861ff195` | Idèntic |
| `.gitignore` | `8212f995f4ffc436a4d3164dbc37abdb40dcf8a7` | Idèntic |
| `Dockerfile` | `d844e699d50a6bae56e7c834c95eb76d0e80ca6a` | Idèntic |
| `LICENSE` | `0ad25db4bd1d86c452db3f9602ccdbe172438f52` | Idèntic |
| `README.md` | `267dab3f21bbfe2b6a21367779ebb6eceafe5794` | Actualització |
| `SECURITY.md` | `368a841defd353cab0c630c58b660a0a62332255` | Idèntic |
| `docs/ACCEPTACIO_PILOT.md` | `9f2a54a699ce19e41b819674a41d445aa7fde298` | Idèntic |
| `docs/ACCESSIBILITAT.md` | `fab6a40f02cb9859ce204e4589014c137e023545` | Idèntic |
| `docs/AGENTS.md` | `ed07a9518cd17d0a92581cc86dd35baa9691b1de` | Idèntic |
| `docs/ARQUITECTURA.md` | `0e03ff02993a5753569a3b67d34dfc95b8894836` | Idèntic |
| `docs/COBERTURA.md` | `21a1d2e7aa515c0973edb574dd8161112149110e` | Idèntic |
| `docs/CONFIANCA.md` | `cbb77c885211c4f5bae89d80aa7601c2a8fb2e40` | Idèntic |
| `docs/CONNECTOR_IDESCAT.md` | `283bf23166858e103011d4d27331c8808ca9881e` | Idèntic |
| `docs/COORDINADOR.md` | `1630a560d5dbff112c6ac7f0d72eb5b47aed8c11` | Idèntic |
| `docs/CORPUS.md` | `a28695d265a89f411302750ace0f7c19a04d12cf` | Idèntic |
| `docs/DECISIO_RC_080.md` | `4b12c94f61e87391e7f32ec909fa02db909aef86` | Idèntic |
| `docs/DEMOGRAFIA.md` | `8ec2e48c56df7cf871c339aff8c5b802e8c479c8` | Idèntic |
| `docs/DEPENDENCIES.md` | `2f3981e83bb6d0bd68d8f5ddfdc7542ad34dff64` | Idèntic |
| `docs/DISTRIBUCIO.md` | `704bc48a0205017153ddf285ccb8fd17747a8f6f` | Idèntic |
| `docs/EXPEDIENTS.md` | `a5420ca8d424230bbbe18ccbd3e92e9b7e5d3050` | Idèntic |
| `docs/FEDERACIO_LAB.md` | `a5499dc0a49e2b5b19ca13b9872de13af1b65fee` | Idèntic |
| `docs/FISCAL.md` | `a6695879169bff34d6b5215c340802f5c5b8b52c` | Idèntic |
| `docs/IDENTITAT.md` | `b3b0f685a3ca0bfadc4ba14cbb6dcd1322650679` | Idèntic |
| `docs/INTEGRAT.md` | `5770f3955d54a37ee152f0b4348877188b29290b` | Idèntic |
| `docs/INTERCANVI.md` | `e2fe242afb7b63850d4edc81c4bce1398fce17b5` | Idèntic |
| `docs/INTEROPERABILITAT.md` | `0c5728e9c9ad075eeccb0ad4f44c7a639be5bbd7` | Idèntic |
| `docs/ITINERARIS.md` | `aaace7a41bce0f2446aef5e3b18157ac6b0d6310` | Idèntic |
| `docs/LABORATORI_PAIS.md` | `129bb404d6302803b47e9f146861887454d09fcb` | Idèntic |
| `docs/LABORATORI_REAL.md` | `232ab6dfd3f35eff307ecdb452da54041216144e` | Idèntic |
| `docs/LLANCAMENT.md` | `613779bb180d3dbd2b7d7a9e4b28973c2877badb` | Idèntic |
| `docs/MOTOR_GENERATIU.md` | `d8ffccfe39ae2563ceeed56db2767c116ccff987` | Idèntic |
| `docs/PILOT.md` | `53693f66edd540ff44f2a7f6938bb9dc6434fb33` | Actualització |
| `docs/PRINCIPIS.md` | `4e819bc1a8f1bdaa52c76eabf0a9e6c461e62742` | Idèntic |
| `docs/PRIVACITAT.md` | `b2ceb3f41d015e41f4e5e853a8589ba38bcd3155` | Idèntic |
| `docs/RC_080.md` | `d2cfb8da57fe8113491b95198cc4a2f1028c003c` | Idèntic |
| `docs/RC_080_2.md` | `d630247c03fda5e556dd122c96d9142d6f2c1983` | Idèntic |
| `docs/RC_080_3.md` | `957f7e285036d31ad26a040c9b5ea88958f88ccc` | Idèntic |
| `docs/RC_080_4.md` | `52a8faf06f2e7553476af25275b7a8ae546a536e` | Idèntic |
| `docs/RC_080_5.md` | `c6f59f145aa3d3859a08afb2721cdfe1009cb1de` | Alta |
| `docs/INTEGRITAT_DEPENDENCIES_RC2.md` | `fd5a40fe5635627441ef04130bdc9358fab28976` | Idèntic |
| `docs/RECEPCIO.md` | `36e9cc3f9fef6dd4ddb414035e8cbddb7a73c7f0` | Idèntic |
| `docs/REGISTRE.md` | `3b35a827d7dfe396383b26d85a9735322345cf73` | Idèntic |
| `docs/REVISIO_EDITORIAL_ED2.md` | `03b6f3887c1dbf725f3f29401263183392d1f295` | Idèntic |
| `docs/RISC_RESIDUAL.md` | `4c2b53b34c51d78cbaa55929de466551d1c6d6f2` | Idèntic |
| `docs/SEGURETAT.md` | `04f0efd9844529395bc640a0f43e4602cea2d677` | Actualització |
| `docs/SEMANTIC.md` | `cd0bdc9270dabab43c74191d427d11fbb234654e` | Idèntic |
| `requirements-generatiu.txt` | `1e9b76f626fbc8176a8dfee17d7c1b748fe99feb` | Idèntic |
| `sobirania/__init__.py` | `8fe6d2d531d14162432409c8806b002ac2e7cc04` | Actualització |
| `sobirania/agents.py` | `23b15d97740fa45b1db2c7fb98cad74a2aea62ea` | Idèntic |
| `sobirania/client.py` | `88c090a1aa4a89b58c95c93b1154bec2ea9754fe` | Idèntic |
| `sobirania/cobertura.json` | `186f273edaf6bedde74f056efebce289c295bd81` | Idèntic |
| `sobirania/cobertura.py` | `3f268e920e56c104231457b112d7a983ac68f29c` | Idèntic |
| `sobirania/coneixement.py` | `0aacc4b18d65360b04afb7c887326ada9ad2fe40` | Idèntic |
| `sobirania/confianca.py` | `7411b222620e6827cb660cb053edb678820a2bc3` | Idèntic |
| `sobirania/contracte.json` | `b1732151bb420fbc207903dab9ce3513723ddada` | Idèntic |
| `sobirania/contracte.py` | `fc341a1b79f8da0a1ccf6951101e436e45493b71` | Idèntic |
| `sobirania/coordinador.py` | `a936e82e177669426b8283dbdbf89b65c9c2643b` | Idèntic |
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
| `sobirania/guardian.py` | `ae54fe1e78e29ead86e6ba8acf44faadcab90cd5` | Actualització |
| `sobirania/identitat.py` | `7e8c328d29ee1c5711b617512eb5fa92201c32a5` | Idèntic |
| `sobirania/idescat.py` | `b77755fe62e84ff0eae7ec8505cfb078efdb5d5c` | Idèntic |
| `sobirania/integrat.py` | `bb573f0814c4639d97457deebc3e9534a3f5d020` | Idèntic |
| `sobirania/intercanvi.py` | `afe434e075c96bbec2703115088511b39fdd2180` | Idèntic |
| `sobirania/itineraris.py` | `782823fb82e7f486d793b932ec92e148bd80f142` | Idèntic |
| `sobirania/laboratori.py` | `bd97a1064d0e223f67a1f5dd7347412ea152a2c0` | Idèntic |
| `sobirania/magatzem.py` | `ff5f5410288bd650c9342c997d7b60de6eaf88da` | Idèntic |
| `sobirania/manifest_corpus.json` | `0a6a31e9311bf1d45342f255825f7b3380d6aa1a` | Idèntic |
| `sobirania/politica.py` | `5ef97688dca6390dae2de001d009db83faf8285c` | Idèntic |
| `sobirania/recepcio.py` | `3a5920d196ff598b863ff5ff945f9bc2eea2a67a` | Idèntic |
| `sobirania/registre.py` | `150819d3692568114ad25ea72935cb56b3af64c2` | Idèntic |
| `sobirania/server.py` | `e34abbbcc316322273a2c80371fefc91c8e6f3cb` | Idèntic |
| `web/app.js` | `f03ffa717e57d14cbc477112ca7486b4cc090977` | Idèntic |
| `web/index.html` | `cda3b0dd191533219f68805e9076b1bcb7d328ed` | Actualització |
| `web/style.css` | `3dcaa964bffc966884e19358e6331a14ca33dcd7` | Idèntic |

Workflow prepara només dades públiques del paquet fixat; no escriu a HF. Verificar 85 OID i 84 entrades SHA-256 abans de transferir, parentCommit i comprovació posterior. Amb autorització específica, promoció seqüencial privada: PILOT, verificació d'arrencada i de visor al PILOT, després SobiranIA i verificació de la incidència al segon Space. No cal repetir B1-B4 ni afegir funcionalitats. Si hi ha divergència, aturar i conservar la versió de reversió RC.4. No canviar visibilitat, hardware, secrets ni permisos. Revisions independents i B5 pendents; no release estable ni publicació.

# Preflight RC.4 — correcció dels agents

13/12/2026. Font exacta e597bf4edfa8d9564454c0897f9b4721df3b2d1b. No és autorització de desplegament, release o publicació. [Notes RC.4](RC_080_4.md).

## Evidències CI
- [Proves del nucli — 49163242979](https://github.com/gcjordi/sobirania/actions/runs/49163242979): success.
- [Paquet candidat verificable — 49163243134](https://github.com/gcjordi/sobirania/actions/runs/49163243134): success.
- [Validació del contenidor pilot — 49163243053](https://github.com/gcjordi/sobirania/actions/runs/49163243053): success.
- [Laboratori federació mTLS — 49163243071](https://github.com/gcjordi/sobirania/actions/runs/49163243071): success.
- [Acceptació de seguretat del pilot — 49163243060](https://github.com/gcjordi/sobirania/actions/runs/49163243060): success.
- [Acceptació en navegador — 49163243039](https://github.com/gcjordi/sobirania/actions/runs/49163243039): success.
- [Laboratori federació multinode Docker — 49163243160](https://github.com/gcjordi/sobirania/actions/runs/49163243160): success.
- [Auditoria de dependències del pilot — 49163243090](https://github.com/gcjordi/sobirania/actions/runs/49163243090): success.
- [Confinament del perfil documental — 49163243073](https://github.com/gcjordi/sobirania/actions/runs/49163243073): success.

Nucli: 369 proves, incloses les cinc de regressió, manifest corpus intacte 6e3e97711d31f6ead41d4e97af2f43413b37fcf7f1dd02cf1fa1a4d9bded49d9. Navegador 1440/390 px: prova automàtica i manual del recurs d'alçada, agents, coordinador, 5 simuladors i 4 exportacions, cap error JS o petició externa en els fluxos provats. Auditoria: 41 components SBOM, 39 paquets OS, Lingua operatiu, sense instal·ladors Python importables, 0 CRITICAL/HIGH/MEDIUM/LOW/UNKNOWN. Guardian 19/19. Confinament: 11 sondes explícites denegades, 711 mostres maps, zero biblioteques objectiu observades; no sandbox ni mitigació desplegada. Resultats limitats a la reconstrucció CI i a l'abast provat, no a la imatge allotjada, no garantia absoluta.

Paquet: 84 fitxers, reconstrucció idèntica. SHA-256 ZIP intern 773d9cf7a5c9f67f1d113a63fb45510cd742596a73cd9f875bd029d9215b8a74. [Artefacte](https://github.com/gcjordi/sobirania/actions/runs/49163243134/artifacts/16696696497) SHA-256 exterior 297d01e054f61c39dfd4e9569d3ee81450995ccda77ba34b5baa6df9ffd7a1ef. [Auditoria](https://github.com/gcjordi/sobirania/actions/runs/49163243090/artifacts/16695899061) SHA-256 exterior fea5d2c8922a7150eaad017f8323499a93986ada2a930a76a32baca50b9dee8f. Artefactes temporals de CI.

## Preflight dels dos Spaces

Ambdós arbres de RC.3 idèntics entre si, 84 fitxers totals. PILOT f255df7e615af276300690abb4a4c7043befd2c6; preproducció SobiranIA 828dbde249e4ae4d5fc24425eed4dffe9e4344c6. Ambdós privats, CPU Basic, RUNNING per metadades. Dels 82 fitxers font de RC.4, 67 idèntics, 14 modificats i 1 nou(s). ORIGEN.json i MANIFEST.json s'actualitzarien; .gitattributes es conserva. 17 escriptures, zero eliminacions.

| Fitxer | OID font | Operació |
|---|---|---|
| `.dockerignore` | `ba28d3ff9038d1e01be5af73808fa5d1861ff195` | Idèntic |
| `.gitignore` | `8212f995f4ffc436a4d3164dbc37abdb40dcf8a7` | Idèntic |
| `Dockerfile` | `d844e699d50a6bae56e7c834c95eb76d0e80ca6a` | Idèntic |
| `LICENSE` | `0ad25db4bd1d86c452db3f9602ccdbe172438f52` | Idèntic |
| `README.md` | `31c8688913b0d0e7c41be7896583d6321dc4d99e` | Actualització |
| `SECURITY.md` | `368a841defd353cab0c630c58b660a0a62332255` | Idèntic |
| `docs/ACCEPTACIO_PILOT.md` | `9f2a54a699ce19e41b819674a41d445aa7fde298` | Actualització |
| `docs/ACCESSIBILITAT.md` | `fab6a40f02cb9859ce204e4589014c137e023545` | Actualització |
| `docs/AGENTS.md` | `ed07a9518cd17d0a92581cc86dd35baa9691b1de` | Actualització |
| `docs/ARQUITECTURA.md` | `0e03ff02993a5753569a3b67d34dfc95b8894836` | Idèntic |
| `docs/COBERTURA.md` | `21a1d2e7aa515c0973edb574dd8161112149110e` | Idèntic |
| `docs/CONFIANCA.md` | `cbb77c885211c4f5bae89d80aa7601c2a8fb2e40` | Idèntic |
| `docs/CONNECTOR_IDESCAT.md` | `283bf23166858e103011d4d27331c8808ca9881e` | Idèntic |
| `docs/COORDINADOR.md` | `1630a560d5dbff112c6ac7f0d72eb5b47aed8c11` | Actualització |
| `docs/CORPUS.md` | `a28695d265a89f411302750ace0f7c19a04d12cf` | Actualització |
| `docs/DECISIO_RC_080.md` | `4b12c94f61e87391e7f32ec909fa02db909aef86` | Idèntic |
| `docs/DEMOGRAFIA.md` | `8ec2e48c56df7cf871c339aff8c5b802e8c479c8` | Idèntic |
| `docs/DEPENDENCIES.md` | `2f3981e83bb6d0bd68d8f5ddfdc7542ad34dff64` | Idèntic |
| `docs/DISTRIBUCIO.md` | `704bc48a0205017153ddf285ccb8fd17747a8f6f` | Actualització |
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
| `docs/LLANCAMENT.md` | `613779bb180d3dbd2b7d7a9e4b28973c2877badb` | Actualització |
| `docs/MOTOR_GENERATIU.md` | `d8ffccfe39ae2563ceeed56db2767c116ccff987` | Idèntic |
| `docs/PILOT.md` | `19f047e5c7a7a5bbe9e02c207b1ad69189bc6f2e` | Idèntic |
| `docs/PRINCIPIS.md` | `4e819bc1a8f1bdaa52c76eabf0a9e6c461e62742` | Idèntic |
| `docs/PRIVACITAT.md` | `b2ceb3f41d015e41f4e5e853a8589ba38bcd3155` | Actualització |
| `docs/RC_080.md` | `d2cfb8da57fe8113491b95198cc4a2f1028c003c` | Idèntic |
| `docs/RC_080_2.md` | `d630247c03fda5e556dd122c96d9142d6f2c1983` | Idèntic |
| `docs/RC_080_3.md` | `957f7e285036d31ad26a040c9b5ea88958f88ccc` | Idèntic |
| `docs/RC_080_4.md` | `52a8faf06f2e7553476af25275b7a8ae546a536e` | Alta |
| `docs/INTEGRITAT_DEPENDENCIES_RC2.md` | `fd5a40fe5635627441ef04130bdc9358fab28976` | Idèntic |
| `docs/RECEPCIO.md` | `36e9cc3f9fef6dd4ddb414035e8cbddb7a73c7f0` | Idèntic |
| `docs/REGISTRE.md` | `3b35a827d7dfe396383b26d85a9735322345cf73` | Idèntic |
| `docs/REVISIO_EDITORIAL_ED2.md` | `03b6f3887c1dbf725f3f29401263183392d1f295` | Idèntic |
| `docs/RISC_RESIDUAL.md` | `4c2b53b34c51d78cbaa55929de466551d1c6d6f2` | Actualització |
| `docs/SEGURETAT.md` | `ddf416e6a3a2439dbed20cdef67210d2202d53df` | Idèntic |
| `docs/SEMANTIC.md` | `cd0bdc9270dabab43c74191d427d11fbb234654e` | Idèntic |
| `requirements-generatiu.txt` | `1e9b76f626fbc8176a8dfee17d7c1b748fe99feb` | Idèntic |
| `sobirania/__init__.py` | `fa52e0f7c54709edde191a9e77a73017c331f2b5` | Actualització |
| `sobirania/agents.py` | `23b15d97740fa45b1db2c7fb98cad74a2aea62ea` | Actualització |
| `sobirania/client.py` | `88c090a1aa4a89b58c95c93b1154bec2ea9754fe` | Idèntic |
| `sobirania/cobertura.json` | `186f273edaf6bedde74f056efebce289c295bd81` | Idèntic |
| `sobirania/cobertura.py` | `3f268e920e56c104231457b112d7a983ac68f29c` | Idèntic |
| `sobirania/coneixement.py` | `0aacc4b18d65360b04afb7c887326ada9ad2fe40` | Idèntic |
| `sobirania/confianca.py` | `7411b222620e6827cb660cb053edb678820a2bc3` | Idèntic |
| `sobirania/contracte.json` | `b1732151bb420fbc207903dab9ce3513723ddada` | Idèntic |
| `sobirania/contracte.py` | `fc341a1b79f8da0a1ccf6951101e436e45493b71` | Idèntic |
| `sobirania/coordinador.py` | `a936e82e177669426b8283dbdbf89b65c9c2643b` | Actualització |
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
| `web/index.html` | `4d5c0993c4475ff30e2ed7ff8c9211e33eeafe32` | Actualització |
| `web/style.css` | `3dcaa964bffc966884e19358e6331a14ca33dcd7` | Idèntic |

Workflow de preparació de transferència: només reprodueix dades públiques del paquet fixat, sense secrets ni escriptura a HF. Verificar 84 OID i 83 entrades SHA-256 del manifest abans d'escriure, guardar parentCommit, aturar davant divergències. Primer PILOT, prova real de la incidència B2 amb selecció automàtica, després promoció del mateix paquet a preproducció. Reversió a cada commit RC.3 guardat mitjançant nou commit, sense reescriure historial. No modificar els dos entorns sense autorització específica. Mantenir privat, CPU Basic, generatiu desactivat, dades fictícies, sense costos nous. La prova automatitzada acredita la correcció en CI; l'acceptació allotjada de RC.4 i la prova de fum de preproducció encara no s'han fet. B5, revisions independents, release i exposició pendents. No es modifica l'abast funcional més enllà de la incidència.

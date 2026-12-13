# Acta de validació i preflight de SobiranIA 0.8.0-rc.3

Data: 13/12/2026. Document posterior al candidat, no modifica el paquet ni autoritza la distribució. Font: be64fe3bfd99358646d98d03a4845191155b8f28. PILOT privat actual: 64cd64503f5b2b949f90c684d15d0df033cbc787 (RC.2), Docker, CPU Basic, RUNNING segons metadades verificades.

## Resultats del candidat

| Control | Execució | Resultat |
|---|---|---|
| Nucli | [49155435924](https://github.com/gcjordi/sobirania/actions/runs/49155435924) | 361 proves, registre i JS |
| Docker | [49155436000](https://github.com/gcjordi/sobirania/actions/runs/49155436000) | Success |
| Guardian | [49155435971](https://github.com/gcjordi/sobirania/actions/runs/49155435971) | 19/19 |
| Navegador | [49155436092](https://github.com/gcjordi/sobirania/actions/runs/49155436092) | 1440/390 px, 5 simuladors i 4 exportacions, sense errors JS ni peticions externes en fluxos provats |
| Dependències | [49155436062](https://github.com/gcjordi/sobirania/actions/runs/49155436062) | 41 components SBOM, 39 paquets OS, zero troballes CRITICAL/HIGH/MEDIUM/LOW/UNKNOWN, Lingua operatiu i absència d'instal·ladors importables |
| Confinament | [49155435990](https://github.com/gcjordi/sobirania/actions/runs/49155435990) | 19/19, 11/11 sondes explícites, 715 mostres maps, zero biblioteques objectiu observades; no sandbox ni control desplegat |
| Paquet | [49155435944](https://github.com/gcjordi/sobirania/actions/runs/49155435944) | 83 fitxers, reconstrucció idèntica |
| mTLS | [49155435952](https://github.com/gcjordi/sobirania/actions/runs/49155435952) | Success |
| Multinode | [49155435898](https://github.com/gcjordi/sobirania/actions/runs/49155435898) | 6 transaccions, no persistència, xarxa interna, zero ports publicats |

SHA-256 ZIP intern: `4cb41fc3e7c5807efd36711049cd2634d4dd82cca382ad230a445286b766d852`. [Artefacte paquet](https://github.com/gcjordi/sobirania/actions/runs/49155435944/artifacts/16693426752), SHA-256 exterior ca91550457e78449c29f5323602d2aade9e73d4b7966b8c022253c8f0553ff94. [Artefacte auditoria](https://github.com/gcjordi/sobirania/actions/runs/49155436062/artifacts/16694095284), SHA-256 exterior 7fea8e176721e9f0036d19d0e906b8f56af5336fa21bd2d1fe0c81a7caf66679. Artefactes temporals de CI. Manifest corpus intacte: 6e3e97711d31f6ead41d4e97af2f43413b37fcf7f1dd02cf1fa1a4d9bded49d9. No risc acceptat ni autorització pública. El resultat de Trivy només correspon a la imatge reconstruïda i la base de dades de l'instant de l'escaneig, no al runtime HF, ni a totes les capes històriques ni a absència de vulnerabilitats desconegudes. No s'ha auditat el builder complet. La roda ARM64 no ha estat executada.

## Preflight i reversió

Inventari complet del Space comparat amb els 81 fitxers font del paquet: 68 idèntics, 11 modificats, 2 nous; no cal eliminar fitxers font. ORIGEN.json i MANIFEST.json s'actualitzarien; .gitattributes es conserva exactament. Operació futura de 15 escriptures en un commit atòmic amb parentCommit 64cd64503f5b2b949f90c684d15d0df033cbc787; verificar 83 OID (81 fonts i 2 metadades) i els 82 SHA-256 de les entrades del manifest. Abans d'escriure, verificar el ZIP, els OID font, visibilitat, hardware i HEAD; interrompre davant divergències. El workflow de preparació de transferència només reprodueix el paquet públic, no conté secrets ni escriu a HF. Reversió al contingut del commit HF anterior amb un nou commit, no reescriure historial.

| `.dockerignore` | `ba28d3ff9038d1e01be5af73808fa5d1861ff195` | Idèntic |
| `.gitignore` | `8212f995f4ffc436a4d3164dbc37abdb40dcf8a7` | Idèntic |
| `Dockerfile` | `d844e699d50a6bae56e7c834c95eb76d0e80ca6a` | Actualització |
| `LICENSE` | `0ad25db4bd1d86c452db3f9602ccdbe172438f52` | Idèntic |
| `README.md` | `539d9d189029d2211f28566ce3a9cf9a57dfcead` | Actualització |
| `SECURITY.md` | `368a841defd353cab0c630c58b660a0a62332255` | Actualització |
| `docs/ACCEPTACIO_PILOT.md` | `35aec739ee8faa9bfa4cea55a6231b5dc19ee51e` | Idèntic |
| `docs/ACCESSIBILITAT.md` | `d50b4fee2be78d4313f623e54899b44af3b35246` | Actualització |
| `docs/AGENTS.md` | `3248c3db6ec2b43a336bdc22d9e099f1a3f4be1b` | Idèntic |
| `docs/ARQUITECTURA.md` | `0e03ff02993a5753569a3b67d34dfc95b8894836` | Idèntic |
| `docs/COBERTURA.md` | `21a1d2e7aa515c0973edb574dd8161112149110e` | Idèntic |
| `docs/CONFIANCA.md` | `cbb77c885211c4f5bae89d80aa7601c2a8fb2e40` | Idèntic |
| `docs/CONNECTOR_IDESCAT.md` | `283bf23166858e103011d4d27331c8808ca9881e` | Idèntic |
| `docs/COORDINADOR.md` | `bf2d12eea6399fd32a433dcb22f8270165bf2a85` | Idèntic |
| `docs/CORPUS.md` | `ef5086567098ec9ecd260838224074e26c029550` | Idèntic |
| `docs/DECISIO_RC_080.md` | `4b12c94f61e87391e7f32ec909fa02db909aef86` | Idèntic |
| `docs/DEMOGRAFIA.md` | `8ec2e48c56df7cf871c339aff8c5b802e8c479c8` | Idèntic |
| `docs/DEPENDENCIES.md` | `2f3981e83bb6d0bd68d8f5ddfdc7542ad34dff64` | Actualització |
| `docs/DISTRIBUCIO.md` | `3b7fc422f661cc7606d6dc317ca819b1d77f957e` | Actualització |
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
| `docs/LLANCAMENT.md` | `bcd2f675588ebc7ca8f1aa9ccf34f4f7ecb930b5` | Actualització |
| `docs/MOTOR_GENERATIU.md` | `d8ffccfe39ae2563ceeed56db2767c116ccff987` | Idèntic |
| `docs/PILOT.md` | `19f047e5c7a7a5bbe9e02c207b1ad69189bc6f2e` | Actualització |
| `docs/PRINCIPIS.md` | `4e819bc1a8f1bdaa52c76eabf0a9e6c461e62742` | Idèntic |
| `docs/PRIVACITAT.md` | `50f9a5801d3f0857f2e042cc390a62ae1be5631c` | Idèntic |
| `docs/RC_080.md` | `d2cfb8da57fe8113491b95198cc4a2f1028c003c` | Idèntic |
| `docs/RC_080_2.md` | `d630247c03fda5e556dd122c96d9142d6f2c1983` | Idèntic |
| `docs/RC_080_3.md` | `957f7e285036d31ad26a040c9b5ea88958f88ccc` | Alta |
| `docs/INTEGRITAT_DEPENDENCIES_RC2.md` | `fd5a40fe5635627441ef04130bdc9358fab28976` | Alta |
| `docs/RECEPCIO.md` | `36e9cc3f9fef6dd4ddb414035e8cbddb7a73c7f0` | Idèntic |
| `docs/REGISTRE.md` | `3b35a827d7dfe396383b26d85a9735322345cf73` | Idèntic |
| `docs/REVISIO_EDITORIAL_ED2.md` | `03b6f3887c1dbf725f3f29401263183392d1f295` | Idèntic |
| `docs/RISC_RESIDUAL.md` | `efba50c409985aa118c455a407026b3c9e94c270` | Idèntic |
| `docs/SEGURETAT.md` | `ddf416e6a3a2439dbed20cdef67210d2202d53df` | Actualització |
| `docs/SEMANTIC.md` | `cd0bdc9270dabab43c74191d427d11fbb234654e` | Idèntic |
| `requirements-generatiu.txt` | `1e9b76f626fbc8176a8dfee17d7c1b748fe99feb` | Idèntic |
| `sobirania/__init__.py` | `9a00af929554357a4626fce9631137096e073fed` | Actualització |
| `sobirania/agents.py` | `5e2863488dd0cfaf1d230fd672b0953e23e7f018` | Idèntic |
| `sobirania/client.py` | `88c090a1aa4a89b58c95c93b1154bec2ea9754fe` | Idèntic |
| `sobirania/cobertura.json` | `186f273edaf6bedde74f056efebce289c295bd81` | Idèntic |
| `sobirania/cobertura.py` | `3f268e920e56c104231457b112d7a983ac68f29c` | Idèntic |
| `sobirania/coneixement.py` | `0aacc4b18d65360b04afb7c887326ada9ad2fe40` | Idèntic |
| `sobirania/confianca.py` | `7411b222620e6827cb660cb053edb678820a2bc3` | Idèntic |
| `sobirania/contracte.json` | `b1732151bb420fbc207903dab9ce3513723ddada` | Idèntic |
| `sobirania/contracte.py` | `fc341a1b79f8da0a1ccf6951101e436e45493b71` | Idèntic |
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
| `web/index.html` | `c49a9ae1b46ec830cf92a9d3bc1bb28c372afdd7` | Actualització |
| `web/style.css` | `3dcaa964bffc966884e19358e6331a14ca33dcd7` | Idèntic |

## Decisió i límits

Estat: **preparat; autorització específica de l'operador pendent** per substituir RC.2 privada per RC.3. Mateix CPU Basic, accés privat, generatiu desactivat, dades sintètiques, cap canvi d'accés ni costos nous. La prova real de consulta de RC.2 no es considera acceptació de RC.3. Revalidar arrencada i consulta autenticada després de l'eventual actualització; els fluxos allotjats, accessibilitat humana completa, revisió jurídica independent, controls de proveïdor i permisos administratius de tercers segueixen pendents. No es declara release estable ni s'obre el Space.

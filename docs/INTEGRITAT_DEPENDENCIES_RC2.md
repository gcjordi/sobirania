# Contrast de les sis troballes residuals RC.2

13/12/2026. Artefacte original 16692090848 de l'auditoria 49150922734 descarregat i verificat amb SHA-256 47338318781213c878ae17ff4ebee20a6a986b2c72477533685034bbdd27a8be. Totes sis troballes del JSON Trivy corresponen a pip 25.0.1.

| CVE | Severitat | Versió corregida indicada per Trivy |
|---|---|---|
| CVE-2025-8869 | MEDIUM | 25.3 |
| CVE-2026-13346 | MEDIUM | 26.2.0 |
| CVE-2026-3219 | MEDIUM | 26.1 |
| CVE-2026-6357 | MEDIUM | 26.1 |
| CVE-2026-8643 | MEDIUM | 26.1.2 |
| CVE-2026-1703 | LOW | 26.0 |

Es prepara un experiment sobre el commit immutable de referència 074d5d3573f2ca6f475a49a70ac0083a447309ba, sense tocar el Dockerfile operatiu ni el Space. pip 26.3.1 (publicat el 10/12/2026) i Lingua 2.2.0 amb --require-hashes, --only-binary i --no-deps, comprovació pip check. Hashes contrastats a [PyPI pip](https://pypi.org/project/pip/26.3.1/) i [PyPI Lingua](https://pypi.org/project/lingua-language-detector/2.2.0/). Els hashes garanteixen coincidència amb els artefactes referenciats, no una auditoria del seu codi. La roda ARM64 es fixa però no s'executa en aquest laboratori x86-64. L'experiment revalida l'inventari, l'escaneig i Guardian; cap exclusió o canvi de llindar. Les troballes no es declaren corregides fins a nou resultat. La base Alpine i les revisions APK poden continuar variant entre reconstruccions.

Governança: PR #1 integrada després de 9/9 checks superats, HEAD adfb43dcff01d6f9658b7102fc9bb5700e1d59ae, merge 1706735624a663e7600edcd464db01d3eb70d5fb. Proteccions actives d'historial i tags preservades; cap obligació universal de PR. El pilot privat segueix a 64cd64503f5b2b949f90c684d15d0df033cbc787.

## Resultat del primer experiment

[49154660604](https://github.com/gcjordi/sobirania/actions/runs/49154660604) fallit a la porta de dependències; la construcció i les instal·lacions amb hashes sí que han passat. [Artefacte](https://github.com/gcjordi/sobirania/actions/runs/49154660604/artifacts/16692802797), SHA-256 622ff582c7e992c1eba07a28ca2cf06b80d39eb0e31cdc91036dce84035a4cbc. L'inventari de Python mostra pip 26.3.1 i Lingua 2.2.0. Trivy: 60 components, 0 CRITICAL, 1 HIGH, 1 MEDIUM, 1 LOW. Cap troballa pip; les tres corresponen a setuptools 70.3.0, identificat per l'analitzador SBOM (no com a distribució Python instal·lada a l'inventari). No s'assumeix que sigui importable ni es declara fals positiu. Guardian no executat perquè l'escaneig ha bloquejat la variant. Variant descartada per a desplegament.

| Identificador | Severitat | Versió corregida indicada |
|---|---|---|
| CVE-2025-47273 | HIGH | 78.1.1 |
| CVE-2026-59890 | MEDIUM | 83.0.0 |
| GHSA-xmj3-9gf7-h52w | LOW | 84.1.0 |

## Segon experiment: separació construcció/runtime

Construcció multi-stage amb la mateixa base i hashes ja contrastats. Pip actualitzat només al builder; es copia únicament el directori target de Lingua, amb les metadades de distribució completes. Es desinstal·la pip de la base final i s'elimina ensurepip (funcionalitat d'instal·lació no necessària en el perfil immutable d'execució). Es comprova absència d'importació i executables pip, absència de setuptools/ensurepip importables, importació Lingua i versió. L'inventari Python es genera amb importlib.metadata, no es filtra. L'escàner continua amb cobertura OS/Python, sense exclusions. Guardian s'executa abans de la porta d'escaneig. No s'elimina cap metadada de Lingua ni es modifica la base original del pilot. La retirada de fitxers del filesystem final no acredita absència de bytes en les capes històriques de la imatge. L'objectiu addicional és zero troballes observades, sense equivalència a absència absoluta de risc. Resultat pendent. No es canvien llindars ni s'accepta risc.

Resultat [49155060062](https://github.com/gcjordi/sobirania/actions/runs/49155060062): success. Imatge sha256:e29139bb90c0de02e96f89f1a8df4d00cfb5d35deb841872ac11d5c394673cd3; 41 components SBOM, 39 paquets OS, Lingua 2.2.0 importable, absència d'instal·ladors importables i executables pip, Guardian 19/19, 0 CRITICAL/HIGH/MEDIUM/LOW/UNKNOWN. [Artefacte](https://github.com/gcjordi/sobirania/actions/runs/49155060062/artifacts/16693163434), SHA-256 0cc0622870d8a7a66f095985353a784e0428350f2c864f71a9a790f707abe310. Es promou l'arquitectura provada a RC.3, no el resultat d'escaneig; cal reconstrucció i revalidació. El runtime RC.2 allotjat continua intacte.

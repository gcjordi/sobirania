# Acta de transferència privada RC.2

Data: 13/12/2026. L'operador ha autoritzat expressament la substitució privada del pilot per 0.8.0-rc.2, commit font 074d5d3573f2ca6f475a49a70ac0083a447309ba, CPU Basic, sense ampliació d'accés, generatiu desactivat i dades sintètiques. No és autorització de distribució estable o exposició pública.

## Transferència i integritat

- Preflight: [PREFLIGHT_RC_080_2.md](PREFLIGHT_RC_080_2.md), 9/9 workflows superats, 0 HIGH/CRITICAL al contenidor reconstruït, 5 MEDIUM i 1 LOW.
- HEAD de reversió HF: ce8a496628dbfdcb8a50f0225a2e3938517cdb1f (pilot 0.6.7).
- El primer intent de preparar la transferència excedeix el límit de consultes del connector, sense escriptura a HF. [Workflow 49151492903](https://github.com/gcjordi/sobirania/actions/runs/49151492903) reconstrueix el paquet públic des del commit autoritzat, comprova SHA-256 del ZIP 5b1cbddad398dd7e92085de9bc7ab76ff2df953baa5e83dd89c42debfbb6c553 i retorna el lot de fitxers públics; no usa credencials HF ni dades privades. Verificació independent del lot: 81 OID de contingut i 80 entrades SHA-256 del manifest, tots coincidents, abans d'escriure.
- [Commit HF 64cd64503f5b2b949f90c684d15d0df033cbc787](https://huggingface.co/spaces/gcjordi/SobiranIA-PILOT/commit/64cd64503f5b2b949f90c684d15d0df033cbc787): una sola operació amb parentCommit igual al HEAD anterior, 39 fitxers font actualitzats o nous i 2 metadades. Sense esborrats. Després de transferència: 79/79 OID de fitxers font coincideixen amb el GitHub fixat; ORIGEN.json f43f76269202ad3a63c3e2e82662ff346d825226; MANIFEST.json 2312370f190250f9e5b75f4506a45a4d1081981c; .gitattributes preservat a6344aac8c09253b3b630fb776ae94478aa0275b. Total 82 fitxers al Space, zero discrepàncies.
- Metadades HF: HEAD esperat, private, Docker, CPU Basic actual i sol·licitada; etapa observada RUNNING_BUILDING i després RUNNING_APP_STARTING. El contenidor defineix SOBIRANIA_GENERATIU=0, UID 10001. No s'han modificat secrets, visibilitat, maquinari ni configuració d'accés. Les metadades no acrediten la llista efectiva d'accés ni les variables imposades pel proveïdor.
- El runtime s'ha de verificar separadament. APK pot reconstruir components diferents dels de la imatge CI. No s'ha escanejat la imatge allotjada.

## Acceptació humana autenticada

El connector de navegador no disposa del context autenticat d'origen. No s'obre el Space per eludir aquesta limitació. Amb sessió de l'operador a [SobiranIA-PILOT](https://huggingface.co/spaces/gcjordi/SobiranIA-PILOT), fer aquestes comprovacions amb dades sintètiques, sense publicar captures amb informació sensible:

| Control | Resultat esperat |
|---|---|
| Visor | Interfície en català, versió 0.8.0-rc.2 |
| Guardian | Motor lèxic, generatiu desactivat |
| Guia | Pregunta sobre edat d'accés: setze anys i font/avís de vigència |
| Agent | Dret, consulta sobre recurs d'alçada; candidats documentals |
| Simulador | Exemple fiscal fictici, càlcul i resultat |
| Expedient | Exportació JSON i verificació del mateix fitxer |
| Teclat | Tab i Enter, focus visible, salt al contingut; zoom 200% i lectura |
| Accés | Privat, només persones autoritzades, CPU Basic |
| Privacitat | Avís visible; comprovar controls i condicions del proveïdor |

No executar proves de càrrega o explotació al Space. En fallada, documentar error i revertir només els fitxers canviats al contingut del HEAD anterior amb un nou commit; no reescriure historial. La revisió WCAG completa, jurídica independent, privacitat i operació, hardening de GitHub i autorització pública resten pendents. No es declara una release estable ni es publica el Space.

Aquest document és posterior al commit font; no forma part del paquet verificat ni altera el candidat desplegat.

## Evidència funcional de l'operador — 13/12/2026

Captura aportada per l'operador després de l'actualització: visor Hugging Face privat amb estat Running, consulta en català «On puc consultar la normativa vigent de Catalunya?», motor generatiu no habilitat i control lingüístic estricte configurat. Resultat d'orientació documental amb fitxes del DOGC i Portal Jurídic de Catalunya. Es confirma aquesta consulta real i la càrrega de la interfície; no es publica la captura. El commit allotjat es reconsulta i coincideix amb el de transferència. No es declara superada tota la bateria allotjada ni es dedueix la configuració efectiva de xarxa, retenció, permisos o accessibilitat completa. L'operador ha comunicat que la distinció entre consulta documental i resposta generativa no era intuïtiva; registrar-ho com a millora UX per a una revisió futura, sense modificar el candidat desplegat.

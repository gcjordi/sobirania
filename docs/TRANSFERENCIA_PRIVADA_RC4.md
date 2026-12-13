# Promoció privada seqüencial RC.4 — fase PILOT

13/12/2026. El titular autoritza expressament la promoció privada de 0.8.0-rc.4, commit font e597bf4edfa8d9564454c0897f9b4721df3b2d1b, primer al PILOT i després a SobiranIA un cop validat, amb CPU Basic, generatiu desactivat i dades fictícies. No autoritza publicació del servei ni release estable.

- [Preflight RC.4](PREFLIGHT_RC_080_4.md): nou workflows superats, 369 proves, Guardian 19/19, auditoria CI zero troballes totes severitats; no és auditoria de la imatge allotjada.
- [Preparació 49163600164](https://github.com/gcjordi/sobirania/actions/runs/49163600164) superada, paquet SHA-256 773d9cf7a5c9f67f1d113a63fb45510cd742596a73cd9f875bd029d9215b8a74. Comprovació independent de 84 OID i 83 entrades SHA-256 del manifest abans d'escriure.
- PILOT: [commit 1fdc960cb517d08786b83887f913f721954baf00](https://huggingface.co/spaces/gcjordi/SobiranIA-PILOT/commit/1fdc960cb517d08786b83887f913f721954baf00), parent guardat f255df7e615af276300690abb4a4c7043befd2c6. 14 actualitzacions de font, una alta i dues metadades; 17 escriptures, zero eliminacions.
- Comprovació posterior de l'arbre: 82/82 OID de font, ORIGEN.json fc37cc8ee3f6923c9e0bb02dd18b5c04d61a7dcf, MANIFEST.json 71b4b8e10c70d8870f5354a584377522bff2346a, .gitattributes preservat a6344aac8c09253b3b630fb776ae94478aa0275b. Total 85 fitxers, zero discrepàncies. Metadades d'autorització pública false i risc acceptat false preservades.
- PILOT RUNNING_APP_STARTING i posteriorment RUNNING, private, Docker, CPU Basic actual i sol·licitada. Dockerfile generatiu desactivat; configuració efectiva del proveïdor i prova real encara pendents.
- SobiranIA mantingut a RC.3, commit 828dbde249e4ae4d5fc24425eed4dffe9e4344c6, RUNNING, private, Docker, CPU Basic. Cap canvi de visibilitat, hardware, secrets o permisos.

## Porta de promoció

Verificar al PILOT el perfil automàtic per «Quin recurs d’alçada es pot presentar davant del superior jeràrquic?». Resultat esperat segons CI: Agent jurídic, Recurs d'alçada, article 121, missatge que diferencia fitxes orientatives originals i corpus revisat; no afirmar resposta jurídica. La sessió no disposa d'accés autenticat al navegador allotjat. Cal evidència del titular abans d'escriure al segon Space; l'autorització seqüencial ja existeix i no s'ha de repetir. No extrapolar RUNNING o integritat de fitxers a acceptació funcional. Reversió a RC.3 mitjançant nou commit amb parent guardat, retirant només el nou document de RC.4 i restaurant contingut verificat. No s'han resolt B5 ni revisions independents, ni publicat cap release. No introduir costos nous.

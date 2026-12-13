# Acceptació del pilot privat — v0.5.1

El 13/12/2026, gcjordi/SobiranIA-PILOT consta RUNNING, privat, Docker, CPU Basic sol·licitada i activa. Commit de distribució HF 2b5079dd6e8ca53d24da0dee4e41a248ce135f97; commit font GitHub 2d32ddef470777be091f68099bd11cde62f54648. Comparació dels OID Git dels 17 fitxers de sobirania/, Dockerfile, tres fitxers web, README, LICENSE, requirements i dos fitxers ignore: 26/26 coincidents. No s'ha verificat el contingut de cada documentació restant. CI del nucli 49127353063 i Docker 49127353064 superades.

## Acceptació en navegador

Workflow navegador.yml, Playwright 1.66.0 en Chromium, entorn local Docker amb la mateixa font del pilot. Prova les amplades 1440 i 390 píxels, consultes en català i rebuig d'anglès, agents, coordinador, simuladors i exportacions JSON, invalidació de l'exportació quan canvien les hipòtesis i absència de peticions externes. Captures temporals sense dades personals, només dades fictícies. No és una auditoria WCAG ni una inspecció visual humana. No requereix credencials Hugging Face ni desplega res.

## Acceptació allotjada pendent

El connector permet consultar estat i fitxers del Space però no les rutes HTTP autenticades d'un Space Docker privat. No s'ha obert el Space públicament per evitar aquesta limitació. Amb una sessió autenticada de l'operador, obrir https://huggingface.co/spaces/gcjordi/SobiranIA-PILOT i comprovar que el visor carrega, la versió és 0.5.1, la consulta catalana funciona i un escenari fictici dona resultats. Si el visor falla, documentar el missatge i comprovar l'accés directe autenticat. La verificació local no confirma el proxy, iframe, TLS o runtime allotjat. No copiar tokens als fitxers ni a la conversa. Mantenir privat fins a una decisió explícita i una revisió de seguretat addicional.

Pendents també: revisió de dependències, validació adversària del generatiu (desactivat), connexió Idescat i calibració de dades.

## Incidència del visor v0.5.1

Captura aportada per l'operador el 13/12/2026: RUNNING però resposta JSON «Recurs no trobat.». El servidor comparava la ruta HTTP amb la cadena completa, inclosos eventuals paràmetres del visor. Aquesta és una causa reproduïble i probable; la captura no mostra l'URL interna exacta. v0.5.2 separa la ruta literal dels paràmetres GET/HEAD, manté les rutes tancades i no reflecteix ni desa la cadena de consulta. S'afegeixen quatre proves HTTP i es modifica l'entrada Chromium per reproduir una URL amb paràmetres ficticis. L'acceptació allotjada continuarà pendent fins a una comprovació autenticada de l'operador.

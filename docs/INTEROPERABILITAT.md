# Interoperabilitat — contracte experimental 1.0

Desenvolupament 0.8.0-dev.1. GET `/api/contracte` retorna un catàleg JSON de 14 operacions GET (també HEAD) i 14 POST, l'empremta SHA-256 del fitxer de contracte, versió del programa, perfil configurat i límits. La llista POST és la mateixa que usa el servidor per admetre peticions. Les rutes són les existents, excepte la descoberta de només lectura; no hi ha duplicació de l'API ni augment de privilegis. L'empremta no és una signatura. El catàleg descriu camps de primer nivell, no un esquema OpenAPI complet ni totes les restriccions de domini. Per als quatre comparadors, obtén les hipòtesis fictícies de la ruta exemple i envia-les a la corresponent ruta simula. No es fan crides a tercers ni es registra cap client. No s'activen CORS, autenticació pròpia, federació ni accés públic. El motor experimental genera continua separat i desactivat per defecte. El contracte no acredita seguretat del desplegament ni estabilitat futura.

Exemple local, amb el servidor en execució:

```sh
curl http://127.0.0.1:8000/api/contracte
curl -H 'Content-Type: application/json' -d '{"id":"acces-edat"}' http://127.0.0.1:8000/api/coneixement/guia/respon
```

Els clients han de respectar el límit de cos, català en el perfil estricte, els límits globals i les abstencions. Un HTTP 200 no significa que hi hagi cobertura documental ni una resposta oficial. No s'ha definit encara un SDK o negociació de compatibilitat. Les proves comparen el contracte amb Guardian i les rutes reals, i reexecuten els exemples dels simuladors.

## Client Python local

Versió de desenvolupament 0.8.0-dev.2. El client inclòs a sobirania/client.py utilitza exclusivament 127.0.0.1, port configurable, biblioteca estàndard i HTTP local. No admet URL remotes, redireccions, proxies, credencials, CORS o federació. El servidor ha de tenir SOBIRANIA_CATALA_ESTRICTE=1 i SOBIRANIA_GENERATIU=0, amb Lingua instal·lat. El client rebutja perfils incompatibles i catàlegs que no coincideixen amb la còpia local. L'empremta és un control de compatibilitat, no autenticació del procés local. No es confia en rutes obtingudes de la xarxa.

```python
from sobirania.client import Client
c = Client(8000)
c.descobreix()
r = c.executa("POST", "/api/coneixement/guia/respon", {"id": "acces-edat"})
print(r["codi"], r["resposta"])
```

El client limita el cos a 8192 bytes mitjançant Guardian i la resposta a 2 MiB. Comprova camps de primer nivell, MIME, JSON sense duplicats ni valors no finits i complexitat de resposta. No activa inferència. Els errors HTTP es retornen com ErrorClient amb estat numèric; no hi ha reintents automàtics. Després d'un error de transport o resposta cal repetir la descoberta. La descoberta no certifica que el perfil no pugui canviar posteriorment: es pressuposa una instància local controlada. El temps és d'inactivitat de socket, no un termini absolut. Les comprovacions del client no substitueixen Guardian ni les validacions del servidor. No hi ha suport remot ni integracions amb CiberIA, CyberPulse o AIgraphStudio en aquesta fase. Proves de loopback, compatibilitat, expedient, errors i respostes simulades.

## Intercanvi d'edicions documentals

[Format experimental fora de línia](INTERCANVI.md), amb manifest, comparació d'edicions i cap importació automàtica. Encara no hi ha transport entre nodes ni autenticació d'origen.

[Laboratori mTLS](FEDERACIO_LAB.md): prova aïllada de transport autenticat entre dos processos, sense cap servei remot ni modificació de la distribució operativa.

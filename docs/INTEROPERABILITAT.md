# Interoperabilitat — contracte experimental 1.0

Desenvolupament 0.8.0-dev.1. GET `/api/contracte` retorna un catàleg JSON de 14 operacions GET (també HEAD) i 14 POST, l'empremta SHA-256 del fitxer de contracte, versió del programa, perfil configurat i límits. La llista POST és la mateixa que usa el servidor per admetre peticions. Les rutes són les existents, excepte la descoberta de només lectura; no hi ha duplicació de l'API ni augment de privilegis. L'empremta no és una signatura. El catàleg descriu camps de primer nivell, no un esquema OpenAPI complet ni totes les restriccions de domini. Per als quatre comparadors, obtén les hipòtesis fictícies de la ruta exemple i envia-les a la corresponent ruta simula. No es fan crides a tercers ni es registra cap client. No s'activen CORS, autenticació pròpia, federació ni accés públic. El motor experimental genera continua separat i desactivat per defecte. El contracte no acredita seguretat del desplegament ni estabilitat futura.

Exemple local, amb el servidor en execució:

```sh
curl http://127.0.0.1:8000/api/contracte
curl -H 'Content-Type: application/json' -d '{"id":"acces-edat"}' http://127.0.0.1:8000/api/coneixement/guia/respon
```

Els clients han de respectar el límit de cos, català en el perfil estricte, els límits globals i les abstencions. Un HTTP 200 no significa que hi hagi cobertura documental ni una resposta oficial. No s'ha definit encara un SDK o negociació de compatibilitat. Les proves comparen el contracte amb Guardian i les rutes reals, i reexecuten els exemples dels simuladors.

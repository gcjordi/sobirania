# Registre local de confiança i revocació

0.8.0-dev.5, experimental Linux/POSIX. No hi ha una PKI institucional, autoritat central, sincronització, confiança transitiva ni transport de xarxa. El registre inicial és buit. L'operador ha d'obtenir la clau pública i confirmar la seva empremta SHA-256 per un canal independent; el programa comprova la coincidència però no acredita que el contrast humà s'hagi fet correctament. L'autorització només habilita verificació de signatures documentals, no accés a serveis, identitat legal ni importació.

```sh
python -m sobirania.confianca /ruta/privada/confianca-local inicia
python -m sobirania.confianca /ruta/privada/confianca-local autoritza publica.der EMPREMTA_CONFIRMADA
python -m sobirania.confianca /ruta/privada/confianca-local verifica corpus.json signatura.json
python -m sobirania.confianca /ruta/privada/confianca-local consulta EMPREMTA
python -m sobirania.confianca /ruta/privada/confianca-local revoca EMPREMTA
```

El directori és privat (0700), cada clau pública registrada és un fitxer DER ordinari 0600 amb nom derivat exclusivament de la seva empremta. Una clau revocada conserva una marca separada; no hi ha operació d'esborrat ni readmissió en aquesta eina. Es rebutgen registres malmesos, claus desconegudes i enllaços simbòlics finals. Les operacions cooperen amb flock sobre el directori i les escriptures són exclusives i sincronitzades amb fsync. La verificació manté el bloqueig compartit durant la comprovació criptogràfica i comparació documental; la revocació pren un bloqueig exclusiu. Una escriptura interrompuda pot deixar un registre parcial que es rebutja. No és un magatzem resistent a un usuari local maliciós, a l'esborrat manual o a la restauració d'una còpia antiga. Cal custodiar el directori i controlar còpies i permisos fora del repositori.

La verificació retorna confiança local en el moment de la comprovació, signatura vàlida, comparació d'edicions i revisió editorial requerida. No implica aprovació de contingut. El subinforme de comparació conserva la seva pròpia semàntica d'integritat sense autenticació independent. La revocació afecta comprovacions futures amb aquest registre, no invalida matemàticament signatures ni informes previs, no es propaga a altres nodes i no distingeix l'instant real de signatura. No hi ha timestamps certificats ni defensa antirepetició. Cap contingut s'importa o publica, i no es generen claus de producció.

El programa no crea fitxers de registre fora del directori indicat, no incorpora claus remotes automàticament i no obre ports. Les proves usen claus efímeres reals i registres temporals, sense publicar-los. La distribució exclou les dades del registre per llista tancada.

## Evolució 0.8.0-dev.6

[Recepció documental monotònica](RECEPCIO.md): el registre de confiança es complementa amb una observació persistent explícita per clau. La verificació original continua sent sense estat de recepció. No hi ha protecció contra la restauració del registre mateix ni frescor temporal certificada.

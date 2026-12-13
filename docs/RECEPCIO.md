# Recepció documental monotònica (experimental)

0.8.0-dev.6. Operació local Linux/POSIX sobre el registre privat de confiança existent. Només s'avaluen paquets estructuralment vàlids, signats amb una clau autoritzada no revocada. No hi ha transport remot, rellotge de confiança, importació ni publicació.

```sh
python -m sobirania.recepcio /ruta/privada/confianca-local inspecciona corpus.json signatura.json
python -m sobirania.recepcio /ruta/privada/confianca-local registra corpus.json signatura.json --confirma SHA256_PAQUET
```

Inspecciona no modifica estat. Registra exigeix l'empremta exacta del paquet, confirmada explícitament per l'operador després d'inspeccionar. Conserva la màxima edició declarada observada i el digest del manifest i paquet, per clau pública. No confon numeració de diferents nodes amb una seqüència global. Primera observació o edició superior permet registrar; mateixa edició i manifest és repetició encara que canviï l'embalatge; mateixa edició i manifest diferent és conflicte; edició inferior és regressió. Aquests tres darrers casos no modifiquen l'estat. La comparació amb l'edició local es presenta separadament, sense atribuir autoritat a una edició superior. La verificació de signatures original continua disponible sense estat. Sortides CLI: 0 elegible, 2 repetició/regressió/conflicte, 1 error.

L'estat per clau té camps exactes, empremta interna, lectura acotada, propietat i permisos verificats. Utilitza el bloqueig del registre de confiança, escriptura temporal exclusiva, fsync i substitució atòmica dins del mateix directori. No es pot registrar després de revocació. Les operacions cooperants es serialitzen per evitar dues primeres observacions simultànies. Si falla la sincronització final després de substituir, l'operador ha d'inspeccionar l'estat abans de repetir. No hi ha garanties davant un procés local maliciós, esborrat del fitxer, restauració antiga, substitució del directori o sistema de fitxers que no respecti flock/fsync. Una clau nova comença un historial propi; no es resol la rotació d'identitat.

Una primera observació pot ser antiga i un emissor autoritzat pot declarar un número arbitràriament alt. La confirmació explícita evita que un paquet rebut automàticament mogui el marcador, però no acredita veracitat o frescor. El marcador no equival a aprovació editorial; no s'incorpora cap dada al corpus. No és protecció general de missatges de xarxa, ni una solució de consens o antiregressió del magatzem mateix. Es necessiten mecanismes addicionals de frescor, rotació, custòdia i transport autenticat. Les proves usen claus efímeres i registres temporals, sense claus de producció.

[Laboratori de transport autenticat](FEDERACIO_LAB.md): inspecció de recepció mitjançant mTLS en dos processos locals; el registre continua requerint confirmació explícita fora del transport. En validació.

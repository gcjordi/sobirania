# Expedients d'estudi v0.6.7

Crea un expedient JSON compacte a partir d'entre un i quatre comparadors (plurianual, fiscal, demogràfic i integrat). El simulador anual simple continua independent. Les entrades provenen dels formularis actuals, es recalculen explícitament en crear l'expedient i no s'infereixen del text lliure. Es poden vincular fins a cinc identificadors de preguntes registrades a l'API; la interfície permet una referència opcional. Vincular una pregunta no prova que la normativa doni suport al model o a les hipòtesis.

POST /api/expedients/crea accepta exactament models (id i peticio) i preguntes (identificadors). Retorna expedient compacte i resultats complets. L'expedient té esquema, dades_oficials=false, mètode, petició numèrica, empremta d'hipòtesis i del resultat complet, edició documental, empremta del manifest i empremtes de les preguntes i fitxes seleccionades. No s'inclouen textos lliures ni originals de quarantena. Els resultats complets es poden descarregar separadament.

POST /api/expedients/verifica accepta només l'expedient compacte, amb el límit de cos existent de 8192 bytes. Verifica empremta interna, contracte, reexecució de cada model, i coincidència documental amb l'edició actual. Una edició diferent es marca com a no verificable històricament; no es substitueixen referències. Una discrepància de resultat no s'amaga: els resultats actuals són una reexecució, no l'original. Les empremtes no són signatures i una modificació coherent de les hipòtesis i empremtes no prova autoria. No certifica validesa empírica ni vigència. La verificació no recupera codi antic. No hi ha persistència, compte d'usuari, càrrega a tercers o canvi de límits HTTP. El fitxer seleccionat s'envia només al servidor SobiranIA per recalcular, no queda desat per l'aplicació. Proves de mida, manipulació, reexecució i edició històrica. El pilot anterior continua actiu fins a acceptació.

## Verificació independent fora de línia

Des d'una còpia del repositori que contingui el verificador, amb Python 3.11 o posterior, sense executar el servidor:

```sh
python -m sobirania.verifica_estudi verifica sobirania-expedient.json
python -m sobirania.verifica_estudi verifica sobirania-expedient.json --informe informe.json --resultats recalculats.json
python -m sobirania.verifica_estudi crea hipotesis.json expedient.json
```

La creació accepta el mateix esquema que POST /api/expedients/crea. La verificació usa el mateix parser acotat (8 KiB) i els mateixos models deterministes. No requereix Lingua, ONNX, LLM, connexió de xarxa, tokens ni cap compte. L'informe conté la versió del verificador, l'empremta de l'expedient, la coincidència dels models, l'estat documental i l'empremta dels resultats recalculats. El fitxer opcional de resultats inclou l'informe per no confondre una reexecució discrepant amb el resultat original. Codis de sortida: 0 coincidència de models i referències (o creació correcta); 2 expedient estructuralment vàlid però discrepàncies de models o edició/referències; 1 operació no verificable. No sobreescriu fitxers. Si falla l'escriptura del segon fitxer, el primer pot haver quedat escrit; no hi ha transacció entre fitxers. No verifica la identitat de l'autor ni recupera models antics. No s'afegeixen rutes HTTP ni s'altera el format de la v0.6.7.

Les proves executen el verificador com a procés separat amb exemples ficticis, sense iniciar servidor. La verificació independent vol dir que qualsevol persona pot reproduir-la amb el codi disponible; no és una auditoria feta per un tercer.

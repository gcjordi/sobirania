# Primer connector estadístic — preflight

El connector fa una petició GET a l'API Indicadors al dia v1. Se seleccionen únicament els identificadors 0005 (PIB) i 0701 (IPC), documentats a https://www.idescat.cat/dev/api/indicadors/. Els identificadors i la disponibilitat actual es validaran en executar-lo. No s'infereix ni es modifica el valor original. No es confonen variacions interanuals amb nivells absoluts.

## Condicions
Revisades el 13/12/2026: https://www.idescat.cat/dev/api/ i https://www.idescat.cat/institut/web/. Cal preservar dades, metadades, enllaços originals, atribució, actualització i sentit; no suggerir afiliació. El connector conserva els bytes originals i un manifest independent. El manifest no substitueix les metadades de la font. No s'importen microdades. Abans d'indexar o mostrar les dades, cal verificar les condicions específiques i dissenyar una vista que preservi el contingut i els enllaços. El codi AGPL no relicencia dades de tercers.

## Operació local
Revisa les condicions abans de fer la captura. Executa:

```sh
python -m sobirania.idescat --accepto-condicions --dest captures/idescat-001
python -m sobirania.idescat --verifica --dest captures/idescat-001
```

El directori conté original.xml i manifest.json. No se substitueix cap instantània anterior. Es reutilitza la captura del mateix directori durant 24 hores; no hi ha memòria cau global entre directoris o runners, per tant no s'ha d'executar repetidament. No hi ha cap tasca periòdica. La verificació SHA-256 detecta incoherències accidentals, no protegeix contra l'alteració conjunta del manifest i de les dades.

## Prova real
Un workflow inicial (o manual) fa una única petició amb origen fix, sense redireccions, mida màxima 256 KiB i límit de temps global. Valida estructura, idioma declarat, identificadors, valor, període, enllaç i data d'actualització. La prova publica només el manifest de control als registres i elimina l'XML temporal. No desa dades a GitHub ni les incorpora al recuperador. Una resposta incompatible, absent o incompleta fa fallar la prova; no s'utilitzen valors inventats. El filtre d'idioma comprova les declaracions XML, no la llengua semàntica de cada text. La verificació de dades actuals i del dret específic de reutilització continua pendent del resultat i de la revisió abans de la publicació.

## Incidència i revisió v0.3.1

L'execució 49124686544 va rebre HTTP 503 abans de validar l'XML; no es disposa d'una captura real. No es pot determinar si és una indisponibilitat general o específica del runner. La documentació confirma que l'XML pot incloure sèries temporals i valors absents, que es preserven dins l'original sense modificacions. En aquesta primera versió es rebutja un valor principal absent. El workflow de connexió queda exclusivament manual; no es torna a executar automàticament en modificar-lo. El nou magatzem és una alternativa local, no una rèplica del servei extern.

### Magatzem local

`python -m sobirania.magatzem --directori captures/idescat --actualitza --accepto-condicions` fa una operació explícita. `python -m sobirania.magatzem --directori captures/idescat` només verifica les captures locals. Configureu SOBIRANIA_MAGATZEM amb aquest directori per consultar metadades des de GET /api/corpus/estat. La web no fa peticions a l'Idescat. El registre d'intents limita les peticions a una per 24 hores per magatzem, incloses les fallades 429/503. Conserva les captures anteriors, indica si tenen més de 24 hores (edat de captura, no vigència estadística), exclou captures corruptes i no publica els valors. No compartiu un magatzem entre operadors no fiables. El bloqueig és local; després d'una terminació abrupta pot quedar un fitxer .actualitzacio.lock que l'operador haurà de retirar només després de verificar que no hi ha cap procés actiu. No hi ha coordinació global entre magatzems ni runners. Els tests usen mostres fictícies etiquetades, no dades reals.

## Contrast de significat dels indicadors

Documentació oficial https://www.idescat.cat/dev/api/indicadors/ (apartats 2.1.3 i 2.2.1): 0005 identifica, en l'exemple, la variació interanual del PIB en volum ajustat d'estacionalitat i calendari; 0701 identifica la variació interanual de l'IPC. Són taxes, no PIB nominal en euros ni nivell de preus. Cal validar denominacions i unitats de la resposta real abans de qualsevol ús. No s'ha recuperat encara una instantània vàlida, i els escenaris del laboratori no s'han calibrat amb aquests indicadors.

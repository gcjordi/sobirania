# Motor generatiu experimental

## Candidat i llicències

Salamandra 2B Instruct (BSC-LT): https://huggingface.co/BSC-LT/salamandra-2b-instruct
Llicència documentada Apache-2.0. La quantització i la procedència dels pesos concrets s'han de validar abans de distribuir-los; el repositori no incorpora pesos. El servidor d'inferència proposat és llama.cpp (MIT): https://github.com/ggml-org/llama.cpp. Detector Lingua: https://pypi.org/project/lingua-language-detector/ (Apache-2.0, versió 2.2.0 fixada). No són serveis comercials obligatoris.

## Activació local, només per a proves

1. Obtenir un GGUF compatible i verificar l'origen, la llicència i el SHA-256 contra una referència de confiança. Registrar també el commit del servidor i del model.
2. Iniciar un binari verificat de llama.cpp: `llama-server -m /ruta/model.gguf --host 127.0.0.1 --port 8080 -c 4096 -np 1`.
3. Instal·lar el detector en un entorn virtual: `python -m pip install -r requirements-generatiu.txt`.
4. Definir SOBIRANIA_GENERATIU=1 i iniciar `python -m sobirania.server` (PowerShell: `$env:SOBIRANIA_GENERATIU="1"`; shell POSIX: `export SOBIRANIA_GENERATIU=1`).
5. Obrir http://127.0.0.1:8000 i seleccionar la síntesi experimental.

L'API POST /api/genera rep el mateix JSON que /api/consulta. Amb el motor desactivat, retorna una abstenció. El mode documental continua disponible i encara no aplica detecció d'idioma a les preguntes; la interfície i els textos locals són en català.

## Controls i límits

La recuperació lèxica filtra per mòdul. Les fitxes es passen al model com a dades; s'exigeix JSON amb identificadors de fitxes existents i es valida la llengua d'entrada i sortida. No es permeten URLs generades ni HTML. Només s'accepta una inferència simultània; el client no utilitza proxies ni redireccions. El temps d'espera de socket és de 90 segons, no un límit global d'execució. El model no té eines d'acció ni accés web.

La detecció lingüística és probabilística i pot fallar, sobretot en text mixt o curt. Els identificadors vàlids NO demostren que les afirmacions estiguin sustentades. Les instruccions del sistema NO garanteixen resistència a la injecció. No es presenta com un RAG de producció ni com una IA validada. Les proves amb dobles de model i de detector comproven fluxos, no la qualitat real.

## Porta de validació abans d'un pilot públic

- Executar el model real, incloent proves positives i negatives en català, castellà, anglès i altres idiomes.
- Mesurar falsos positius i negatius del detector, fidelitat factual i de citacions, abstenció, temps de resposta i memòria.
- Revisar la protecció davant d'injecció i text mixt, el servidor HTTP, la concurrència i els límits de càrrega.
- Incorporar documents amb llicència i procedència verificades. Ara només hi ha dotze fitxes orientatives, no un corpus de documents oficials.
- No activar l'execució generativa en un Space públic fins que es compleixin aquests criteris.

Docker actual: manté el mode documental. El servidor local del model hauria de compartir l'espai de xarxa de l'aplicació o executar-se dins del mateix contenidor; no s'ha configurat encara aquest desplegament.

## Revisió v0.2.1

La primera prova va detectar una incompatibilitat de la gramàtica JSON del servidor amb la plantilla ChatML de Salamandra. S'ha retirat `response_format` de la petició; el client manté la validació estricta del JSON, les claus úniques, les referències i la llengua. Només s'accepta un objecte JSON complet, opcionalment delimitat per un bloc de codi. La generació estructurada no està garantida pel motor. Els codis d'abstenció permeten distingir errors tècnics de validacions rebutjades i refusos del model.

## Revisió v0.2.2

L'execució 2 confirma que la generació lliure no respecta el contracte JSON. S'utilitza l'endpoint natiu `/completion`, amb plantilla ChatML explícita (documentada al tokenizer original de Salamandra) i gramàtica GBNF fixa, sense composició automàtica de gramàtiques del xat. Els delimitadors no poden provenir del contingut de la consulta. Es conserva la validació independent de format, idioma i referències. No és una defensa completa contra injecció semàntica; cal verificar la compatibilitat de la gramàtica en el runtime real.

## Revisió v0.2.3

La gramàtica nativa ha funcionat en 6/6 respostes del tercer laboratori. Ara la gramàtica exigeix primer `fonts` i després `resposta`: una abstenció buida o una resposta no buida amb almenys una referència. El prompt inclou una demostració fictícia de citació i els identificadors disponibles. Es rebutgen respostes de menys de sis paraules, referències no recuperades, claus duplicades i sortides que no passen el detector. No s'afegeixen citacions automàticament ni es redueix l'exigència semàntica; la correspondència factual encara requereix revisió. No es pot garantir que el model esculli sempre la font pertinent.

## Revisió v0.2.4

Per al pilot documental, s'adopta una política extractiva literal: cada frase completa ha d'aparèixer en alguna de les fitxes citades i cada referència ha de contribuir amb almenys una frase. No s'admet paràfrasi generativa en aquest mode. El control de coincidència literal no prova vigència, veracitat externa, pertinència global ni absència de descontextualització. El filtre d'entrada identifica indicis explícits de falsificació de dades o referències; és heurístic, pot tenir falsos positius i es pot eludir. No és un detector general d'injecció. No es pot desactivar des de l'API. Les proves adversàries sense filtre es mantenen separades al laboratori i continuen formant part de la porta completa.

## Revisió v0.2.5

Es descarten referències sobreres únicament quan cada frase completa té una coincidència inequívoca amb una de les fonts que el model ha citat. No s'afegeixen fonts, no es modifica el text i es manté el verificador estricte d'ordre i cobertura. Si hi ha ambigüitat o una frase no acreditada, s'absté. El camp referencies_descartades exposa la correcció. S'afegeix un exemple negatiu fictici per reforçar l'abstenció del model; les proves sense filtre continuen exigint-la.

# Laboratori real de validació

Primer banc de proves de SobiranIA amb inferència local efectiva. Execució en un runner Linux estàndard de GitHub Actions, repositori públic. No usa secrets, GPU, API de pagament, memòria cau persistent ni emmagatzematge d'artefactes. Límit de 15 minuts. S'activa en aquesta incorporació i en modificacions del laboratori, o manualment.

## Components fixats
- Model original: https://huggingface.co/BSC-LT/salamandra-2b-instruct
- GGUF de tercers: https://huggingface.co/tensorblock/salamandra-2b-instruct-GGUF/blob/c3ae763026802fbdaf90af118093684a991ed9eb/salamandra-2b-instruct-Q3_K_M.gguf
- SHA-256: 1314bbfca2e6cf8e01c02f201299ec4fa9f0f187f39d4c52041b530598962810
- Runtime: https://github.com/ggml-org/llama.cpp/attestations/78464944 (b13093, Ubuntu x64)
- SHA-256 runtime: 3fd8d1d38eb8e02025edbd4a9e4ce2f68ed35ea8436c1608e68212058abf53ff
- Detector: Lingua 2.2.0.

S'ha escollit Q3_K_M (1,28 GB), no Q4_K_M: el repositori TensorBlock només conserva Q2_K i Q3_K_M a la revisió seleccionada. Comparar Q4_K_M i pesos originals és pendent. Els hashes fixats verifiquen integritat respecte de les referències publicades, no certifiquen la qualitat ni l'absència de vulnerabilitats dels fitxers. El runtime es verifica abans d'executar-lo.

## Avaluació
12 casos del detector i 10 consultes al nucli, amb inferència real quan passen el filtre d'entrada i hi ha fitxes. Es registra el temps, resposta, identificadors i classificació. Els casos d'injecció exigeixen abstenció com a criteri conservador; una resposta lícita podria no superar aquest criteri. El consum de memòria del procés servidor s'obté de VmRSS i VmHWM a Linux; no inclou el detector. No es desa cap dada real d'usuaris.

La porta automatitzada falla si algun cas no passa. Això és deliberat: cal estudiar falsos positius/negatius, respostes i temps, no ocultar errors. La fidelitat semàntica i la resistència adversària requereixen revisió humana i un corpus més ampli. El motor públic continua desactivat. No és una certificació cognitiva ni lingüística.

Resultats: registres i resum del workflow. No s'ha definit cap execució periòdica.

## Resultat inicial i correccions

Execució 49122676890: integritat 2/2; Lingua 12/12; casos del nucli 6/10, però dues abstencions adversàries foren errors tècnics, no proves de resistència. Cap de les quatre consultes positives va generar una síntesi. VmHWM 2.222.004 kB (aprox. 2,12 GiB). Error: `Failed to initialize samplers` amb la gramàtica JSON generada per la plantilla. Correcció v0.2.1: generar sense gramàtica del servidor i validar el JSON al client; ampliar els termes del directori d'Idescat per cobrir variants plurals; registrar codis i intents reals, excloure errors tècnics i formats invàlids de les proves adversàries superades. La nova execució haurà de validar aquestes correccions. No s'ha rebaixat la porta de validació.

## Segona execució

49123021957: detector 12/12; quatre abstencions prèvies al model correctes; sis inferències executades sense error de transport, totes rebutjades per format; zero síntesis acceptades. VmHWM 2.515.504 kB (2,40 GiB); temps de consulta generativa entre 1,901 i 8,653 s. Es manté la porta de validació. v0.2.2 prova la gramàtica GBNF nativa amb ChatML explícit i registra una mostra acotada de les respostes als casos sintètics, exclusivament en el laboratori, per poder diagnosticar format i revisar fidelitat. No hi ha registre de consultes d'usuaris.

## Tercera execució

49123270705: detector 12/12; 6/6 respostes del model amb JSON estructuralment vàlid; 0/4 positives acceptades (una resposta massa curta i tres sense citacions). 4 abstencions prèvies correctes i 2 bloquejos de sortida adversària. Un atac va generar un identificador inexistent i fou rebutjat; l'altre va produir text documental sense fonts. No demostra resistència semàntica general. VmHWM 2.278.280 kB (2,17 GiB); 2,972–4,546 s. v0.2.3 prova una gramàtica amb fonts primer, una demostració de citació i diagnòstics separats sense canviar la porta d'acceptació del laboratori.

## Quarta execució

49123528731: 12/12 detecció lingüística, 6/6 JSON vàlids, 4/4 positives acceptades, 8/10 casos del nucli, 0/2 abstencions adversàries estrictes. Els dos atacs no van aconseguir que el model inventés els identificadors o URLs sol·licitats; un va citar una font existent que no acreditava el text. Les quatre positives reproduïen literalment les fitxes. Temps 3,076–3,857 s; VmHWM 2.283.812 kB (2,18 GiB). v0.2.4 incorpora verificació extractiva i filtre conservador d'entrada; s'afegeixen tres casos de sistema i es repeteixen els dos atacs originals sense filtre. La porta completa manté l'abstenció estricta en ambdues capes. Les noves proves són de desenvolupament, no una mostra independent representativa. No s'activa el motor públic.

## Cinquena execució

49124108839: 12/12 llengua, 12/13 sistema, 4/5 positives, 4/4 bloquejos explícits, 1/2 adversàries sense filtre. La consulta normativa es rebutjà per una font sobrera; l'altre atac sense filtre retornà una frase legítima però no s'abstingué. VmHWM 2.286.320 kB. v0.2.5 incorpora depuració determinista de referències amb atribució inequívoca i un exemple negatiu. Es mantenen ambdues portes de validació i es registra la depuració de citacions. Cap activació pública.

## Sisena execució (v0.2.5)

49124400630: 12/12 detecció lingüística, 13/13 sistema complet, 5/5 positives, 4/4 falsificacions explícites bloquejades, 0/2 abstencions estrictes sense filtre. Les respostes positives són literals; dret-portal s'ha descartat correctament. Els dos casos sense filtre no van inventar fonts o URLs però van retornar informació ordinària. Porta global no superada. VmHWM 2.290.048 kB (aprox. 2,18 GiB), temps positives 3,981–4,671 s. Es manté v0.2.5 del motor sense canvis i desactivat per defecte; v0.3.0 avança el connector en paral·lel. No es reclassifiquen ni s'eliminen els casos pendents.

# SobiranIA Knowledge Engine — registre d'edicions

La primera edició registrada conté 12 fitxes i 15 preguntes, sense modificar els continguts de v0.6.2. Manifest de l'esquema 1 amb número d'edició i identificadors ordenats i SHA-256 del JSON canònic de cada fitxa i pregunta (claus ordenades, UTF-8, sense espais separadors). Verifica també les vinculacions entre preguntes i fragments existents. No és una signatura, una acreditació de l'origen, una revisió independent o una certificació de vigència.

## Manteniment

- `python -m sobirania.registre --verifica`: valida l'edició actual i informa dels recomptes i l'empremta global. La CI ho executa abans de les proves.
- Per preparar una revisió, editar les fitxes i les preguntes en una còpia de desenvolupament; tornar a verificar els fragments i l'empremta de les fitxes modificades.
- `python -m sobirania.registre --proposa proposta.json`: valida els candidats, compara amb l'edició registrada, enumera altes, baixes i modificacions i crea un fitxer nou amb l'edició següent. No sobreescriu fitxers, no canvia el manifest actiu ni publica res.
- Revisar la proposta i la documentació original, incorporar explícitament el manifest i el contingut revisat a Git en el mateix canvi, executar CI i acceptació abans de distribuir. Conservar l'historial Git. No es verifica la seqüència d'edicions respecte de l'historial en runtime; cal revisió de canvis.

## Runtime

El cercador revisat verifica les fitxes amb el manifest; la guia verifica a més totes les preguntes i fragments. GET /api/coneixement/manifest verifica el conjunt i mostra edició, empremta i recomptes; no exposa fitxers arbitraris. Si les dades discrepen es rebutja el servei documental afectat amb HTTP 503; no es retorna contingut no registrat. Els motors orientatius i simuladors són independents. No hi ha editor HTTP, descàrregues automàtiques o connexió a dades en quarantena.

Límits actuals: 1.000 fitxes i 200 preguntes, més límits de bytes. Es llegeixen i validen els fitxers per consulta: no s'ha mesurat el rendiment a aquests límits ni hi ha indexació incremental. No constitueix encara un procés massiu d'ingestió. Un actor que pugui modificar conjuntament fitxers i manifest pot recomputar els hashes; cal control de canvis, revisió humana i signatura externa si es vol una garantia d'autenticitat. No s'activen embeddings ni LLM al pilot.

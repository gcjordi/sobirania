# Laboratori semàntic experimental

Candidat intfloat/multilingual-e5-small, revisió 614241f622f53c4eeff9890bdc4f31cfecc418b3. Metadades HF: MIT, català inclòs, sense restricció d'accés. https://huggingface.co/intfloat/multilingual-e5-small . Exportació ONNX FP32 de 470268510 bytes i tokenizer de 17082730 bytes. No s'inclouen pesos al repositori o al Space. Descàrrega només al runner de laboratori, revisió fixa, mida exacta, SHA-256 registrat (encara no comparat amb un hash de confiança independent). Dependències ONNX Runtime i Tokenizers fixades per versió, no hashes transitius ni auditoria completa. El laboratori executa inferència CPU local amb mean pooling emmascarat, vectors normalitzats de 384 dimensions, prefixos query/passage segons la documentació E5 (els prefixos interns no formen part de la interfície catalana). No es carrega codi remot ni pickle.

Indexa exclusivament els sis resums revisats de v0.6.0; mai captures en quarantena. Classificació per cosinus i filtre de mòdul, retorn d'identificador i empremta del registre. No genera text. No es connecta al servidor HTTP, al motor LLM ni al pilot. No envia consultes a tercers. La classe no imposa detector lingüístic; només s'executen consultes sintètiques en català al laboratori.

Mostra inicial: dotze consultes positives reformulades, sis fora de cobertura; comparem top-1 i top-3 amb cerca lèxica, i comparem la similitud mínima positiva i màxima negativa. Porta experimental definida abans d'execució: almenys 9/12 top-1, 12/12 top-3, separació de positius i negatius en aquesta mostra, aïllament i bloqueig heurístic de falsificació. No és un conjunt independent de validació jurídica, i les preguntes negatives inclouen consultes administratives no cobertes. Encara que passi, no autoritza l'activació. No es fixa un llindar de producció amb aquesta mostra. Cal ampliar corpus, preparar un conjunt reservat de validació, calibrar abstenció i revisar cadena de subministrament abans de desplegar.

Workflow únic, manual o quan canvia el laboratori, sense GPU ni servei de pagament. Temps màxim 12 minuts. La v0.6.0 allotjada segueix sense embeddings.

## Resultats E5 i segona prova híbrida

Execució 49129404965: E5 top-1 7/12, top-3 10/12; lèxic top-1 i top-3 1/12; lèxic abstenció 6/6 negatives. Càrrega 1,52 s. Mínima similitud positiva 0,8040684 i màxima negativa 0,8306437; no separables per un únic llindar. Porta inicial no superada. El laboratori conserva els resultats originals i no els reinterpreta com a aprovació.

Segona prova: vocabulari editorial de dos eixos per fitxa, selecció d'una única fitxa corroborada i presència al top-3 vectorial. En cas d'ambigüitat, discrepància o falta de conceptes, abstenció. No verifica que la fitxa respongui una pregunta específica; la prova nova inclou preguntes amb conceptes coincidents però informació absent (terminis, horaris, sancions, etc.). No es retorna text ni es publica cap candidat al pilot. Es repeteix la mostra original i es mesuren 12 positives i 12 negatives noves, redactades pel mateix equip; no són una validació independent. Criteri exploratori preestablert: >=9/12 positives correctes, zero seleccions errònies en positives i 12/12 negatives rebutjades; encara que passi, no és permís de desplegament.

La descàrrega passa a verificar les empremtes SHA-256 observades a 49129404965 (trust on first use, no autenticació independent). El workflow conserva els fitxers temporals únicament durant l'execució. El PILOT v0.6.0 no es modifica.

## Resultat híbrid i decisió de cobertura

Execució 49129783563: mostra original 7/12 positives, 6/6 negatives; mostra nova 12/12 positives, 8/12 negatives. Cinc abstencions en positives i quatre falses seleccions en negatives (termini de resposta, llicència concreta, sanció, telèfon). Porta no superada. El problema és la diferència entre pertinència temàtica i suficiència d'evidència. No es modifica el classificador ni el criteri amb aquestes preguntes per aconseguir una aprovació artificial. El motor queda al laboratori. La v0.6.1 incorpora una guia explícita seleccionable, independent del model, que no afirma interpretar preguntes lliures. Vegeu COBERTURA.md.

## Corpus v0.6.2

El corpus augmenta a dotze fitxes. Els resultats E5 i híbrids anteriors corresponen exclusivament a les sis originals i no es recalculen ni s'utilitzen com a validació del corpus nou. Una futura execució sobre dotze fitxes canviarà la població de candidats i la cobertura (per exemple, el termini de resolució ara té una fitxa); cal redissenyar i versionar la bateria abans d'interpretar-ne els resultats. El motor híbrid encara només té vocabulari per a les sis originals. No es desplega cap embedding ni LLM.

Edició 2: 16 fitxes. Les bateries E5 i híbrida històriques continuen referides a les sis fitxes originals; els seus resultats no validen l'edició actual. No es desplega el motor semàntic.

# Coordinador transversal v0.3.3

Orquestració documental determinista. No és un equip d'LLM autònoms ni un motor de decisions. No té accés de xarxa, credencials, memòria d'usuaris o eines d'acció. Manté el motor generatiu desactivat per defecte.

## Contracte

- POST /api/coordinador/pla: pregunta de 1–500 caràcters, agents opcional (null o llista d'1–5 identificadors únics). No executa cap perfil.
- POST /api/coordinador/consulta: mateix contracte. Recalcula el pla i executa els perfils seleccionats una sola vegada, seqüencialment. No accepta un graf o instruccions executables del client.
- Selecció automàtica: tots els perfils amb almenys una coincidència lèxica, ordenats per nombre de coincidències i identificador. No és encaminament semàntic; pot incloure o ometre àmbits. Selecció manual respecta l'ordre de la llista.
- Resultat agrupat per perfil, amb fonts orientatives i referències del catàleg separades. Cap referència no ingerida es presenta com a evidència directa.
- Si no hi ha fitxes en algun àmbit o falla un perfil, el resultat es marca parcial. Si tots fallen, abstenció. "Complet" vol dir que tots els perfils han retornat almenys una fitxa, no que la qüestió estigui resolta.
- Filtre heurístic de falsificació abans de planificar. No garanteix seguretat general ni validació estricta del català.

La web permet revisar el pla i executar la llista concreta de perfils amb un segon botó. El servidor no manté sessions i no exigeix haver consultat prèviament el pla. L'API no publica dades en quarantena ni produeix conclusions transversals noves.

## Validació

Proves de selecció, ordre, aïllament, errors parcials i totals, política d'entrada, límit d'execució i API. Els casos són de desenvolupament; falta una bateria independent de pertinència, llengua i seguretat abans del pilot públic.

## Integració v0.6.4

Cada resultat incorpora evidències del corpus registrat. El coordinador recalcula i compara els candidats i les preguntes amb el motor documental local abans d'agregar-los; aïlla discrepàncies o errors d'integritat per perfil. No sintetitza respostes. El recompte amb_fitxes inclou fitxes orientatives o revisades; amb_corpus_revisat compta perfils amb candidats revisats. No es canvien les regles d'encaminament. La recuperació continua lèxica i no acredita que el candidat contingui la resposta.

La v0.6.6 comprova també els itineraris suggerits pels perfils; els rebutja si no coincideixen amb el catàleg local i la consulta. No executa simulacions.

RC.4 en validació: comparteix la funció de coincidències lèxiques amb els agents, inclòs el patró acotat del recurs d'alçada. Es conserva l'ordenació, els límits i l'aïllament. [Notes RC.4](RC_080_4.md).

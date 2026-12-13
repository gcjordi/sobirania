# Agents documentals v0.3.2

Cinc perfils especialitzats: Ciutadania, Dret, Economia, Territori i Govern. Són components deterministes d'orientació, no cinc LLM independents ni agents autònoms. No disposen d'eines d'acció, credencials, xarxa, memòria d'usuaris o capacitat de decisió administrativa. Tampoc activen el motor generatiu.

GET /api/agents enumera perfils i límits. POST /api/agents/consulta rep un objecte amb pregunta (1–500 caràcters) i agent (auto o un identificador de perfil). L'encaminador automàtic compta coincidències de termes normalitzats; en cas d'empat o manca de coincidències demana selecció explícita. No és comprensió semàntica; pot equivocar-se. El perfil seleccionat recupera exclusivament fitxes locals del seu mòdul i mostra les referències catalogades d'aquell àmbit, separades del resultat documental. El filtre heurístic de falsificació bloqueja indicis explícits, no tots els atacs. Les consultes documentals no tenen validació lingüística estricta.

Dret: els textos consolidats del Portal Jurídic no substitueixen les publicacions oficials. No es decideix la vigència ni es dona una resolució vinculant. Ciutadania: no es tramiten sol·licituds ni s'accedeix a expedients. Economia: no es calculen indicadors oficials amb dades absents. Territori: no es determinen coordenades o classificacions urbanístiques. Govern: no es decideixen polítiques ni s'adopten actes administratius.

La interfície web presenta un formulari separat per a aquests perfils. La futura connexió generativa i els fluxos multiagent queden condicionats a validació independent. Les proves inicials cobreixen encaminament, aïllament, abstenció, selecció explícita i API HTTP; no certifiquen la qualitat semàntica ni l'actualitat de les fonts.

## Coordinació transversal

Vegeu [COORDINADOR.md](COORDINADOR.md): planificació i execució seqüencial acotada de diversos perfils documentals, sense inferència generativa.

## Integració v0.6.4

Els perfils de govern, ciutadania i dret consulten exclusivament el seu àmbit al corpus registrat. Es preserven les fitxes orientatives i el catàleg com a seccions independents. Camp addicional evidencies: edició, empremta del manifest, candidats i preguntes guiades vinculades. No s'infereix suficiència ni es respon automàticament; l'usuari selecciona una pregunta explícita i executa la guia. Economia i territori no tenen fitxes revisades i ho indiquen. Sense canvis de política lingüística ni accions externes.

La v0.6.6 incorpora itineraris de simulació no executats. Vegeu [ITINERARIS.md](ITINERARIS.md). No s'interpreten imports de text lliure ni es modifica el corpus.

## Correcció RC.4 en validació

El patró acotat recurs + alçada (tokens normalitzats) compta com un únic indici jurídic, no cadascun dels termes aïllats. Es preserva l'abstenció en empat i manca de coincidències. Quan només hi ha candidats revisats, el missatge distingeix l'absència de coincidències a les fitxes orientatives originals de la disponibilitat de documents relacionats del corpus revisat. No es declara suficiència, vigència ni resposta generativa. Vegeu [RC.4](RC_080_4.md).

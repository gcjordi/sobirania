# SobiranIA — cua de revisió documental

Eina de manteniment local, no part del servei HTTP. Genera un informe JSON amb les fitxes i preguntes relacionades, l'edició del corpus i la seva empremta, la data de revisió de cada fitxa i la referència de la captura verificada. No interpreta ni resol la vigència jurídica.

Sense base de quarantena, enumera la cobertura sense captures acreditades: no pressuposa actualitat. Amb una base existent, l'obre exclusivament en mode de lectura. Verifica els originals de totes les captures i el manifest del corpus. Rebutja captures futures, dates impossibles, dades alterades i incoherències. Si hi ha dues captures diferents al mateix instant, prioritza revisió sense triar-ne una. Detecta regressions de data, metadades actualitzades després de la revisió, indicadors S/N declarats per la font, consolidació desactualitzada i captures antigues. Com que la revisió editorial només té resolució de dia, un canvi de font el mateix dia no es pot ordenar amb precisió. Una primera observació o una diferència de bytes no prova un canvi normatiu.

Prioritats: alta (senyal jurídic, consolidació desactualitzada, data posterior, ambigüitat o regressió); mitjana (manca de captura, primera observació, captura antiga, ordre intradia desconegut o diferències de bytes); ordinària (sense senyals addicionals). Totes les fitxes requereixen revisió humana. Les prioritats no són una certificació ni un nivell de risc jurídic oficial.

Execució sense captures: `python -m sobirania.revisio`. Amb base existent: `python -m sobirania.revisio --db quarantena/boe.sqlite3 --sortida quarantena/revisio.json`. No sobreescriu informes, no modifica la base, no altera fitxes ni manifest. No es programa ni inicia cap connexió externa. Un informe no autoritza la publicació d'una edició: cal contrast documental i revisió editorial abans de proposar-la amb el registre d'edicions.

Proves amb metadades sintètiques: manca de captures, actualització posterior, senyals, data coincident, antiguitat, ambigüitat, retrocés de data, dates futures, integritat i absència de modificacions. La connexió real BOE encara no ha superat la prevalidació. El pilot v0.6.3 no es modifica.

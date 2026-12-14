# Comunicació responsable de vulnerabilitats

SobiranIA és un projecte cívic independent en desenvolupament. El repositori és de codi obert; el pilot allotjat continua privat. La pre-release tècnica de codi font RC.5 està publicada; això no autoritza proves sobre els Spaces ni acredita una release estable.

## Comunicació

Si detecteu una vulnerabilitat, consulteu la pestanya [Seguretat del repositori](https://github.com/gcjordi/sobirania/security). Utilitzeu la comunicació privada de vulnerabilitats de GitHub si està habilitada. Si no hi ha cap canal privat disponible, podeu obrir una incidència pública que **només** demani un canal de contacte privat, sense descriure la vulnerabilitat ni adjuntar secrets, dades personals, captures sensibles o proves d'explotació.

Incloeu en el canal privat, quan estigui disponible: versió o commit, component afectat, impacte estimat, condicions prèvies, passos mínims de reproducció en entorn local propi i proposta de mitigació, si en disposeu. No compartiu dades de tercers ni credencials.

## Abast i límits

Proveu només una còpia pròpia del codi o un entorn per al qual tingueu autorització expressa. Aquesta política no autoritza proves sobre el Space allotjat, serveis de tercers, altres usuaris ni accés a dades. Eviteu proves destructives, càrrega excessiva i divulgació prematura. No hi ha programa de recompenses ni compromisos de termini de resposta establerts.

Les comunicacions rebudes s'haurien de classificar, reproduir de manera aïllada, corregir i verificar abans de publicar un avís coordinat. No es declara una vulnerabilitat resolta sense evidència. Les dependències de tercers s'han d'adreçar també als seus responsables pels canals oficials. Vegeu [seguretat tècnica](docs/SEGURETAT.md) i [auditoria de dependències](docs/DEPENDENCIES.md).

**Pendent abans d'obertura pública:** verificar l'habilitació del canal privat de GitHub o establir un contacte privat operatiu i definir el responsable de triatge. Aquesta política no acredita que el canal privat estigui habilitat.

## Actualització del canal — 13/12/2026

L'operador ha confirmat haver activat Private Vulnerability Reporting i Immutable Releases. El connector no permet verificar independentment l'estat d'aquestes opcions. No s'ha fet cap notificació fictícia de vulnerabilitat. El canal recomanat continua sent la pestanya Security; responsable de triatge i verificació operativa pendents abans d'exposició pública.

## Estat RC.5

La pre-release tècnica de codi font v0.8.0-rc.5 ja està publicada i és immutable. Ambdós Spaces continuen privats. Aquesta actualització no amplia l'autorització de proves sobre l'allotjament. El titular no ha autoritzat notificacions de prova ni contacte extern. [Decisió d'exposició](https://github.com/gcjordi/sobirania/blob/b446e44962c56a3160b1183a57c08433ac03f3a1/docs/DECISIO_EXPOSICIO_RC5.md).

## Obertura pública executada — 13/12/2026

El titular confirma el canvi de visibilitat autoritzat. Contrast API Hugging Face: SobiranIA public, RUNNING, Docker, CPU Basic actual/sol·licitada, commit 5ccf739338f51036b9a77cc576a9d3deeca8c204 intacte. SobiranIA-PILOT private, RUNNING, Docker, CPU Basic, commit 966b1c6a915dd3a2ed77fb163a5f38c0c32ce28a intacte. Release GitHub v0.8.0-rc.5 publicada, prerelease=true, immutable=true. [Demo pública](https://huggingface.co/spaces/gcjordi/SobiranIA). No s'han contractat recursos nous ni modificat el codi. La verificació HTTP anònima del visor i /api/estat amb l'eina web ha fallat per impossibilitat d'accés de l'eina, no és evidència d'una fallada del servei; resta la comprovació funcional en un navegador sense sessió. No s'ha provat l'accés anònim al PILOT. Es manté l'abast de demostració experimental amb dades fictícies, sense casos reals, generatiu desactivat segons configuració validada anteriorment, garanties contractuals no verificades i revisions independents no realitzades. No és release estable ni servei de producció.

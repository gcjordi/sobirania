# Decisió d'exposició pública — RC.5

13/12/2026. **Avaluació interna, no certificació ni autorització d'exposició.** Font immutable [v0.8.0-rc.5](https://github.com/gcjordi/sobirania/releases/tag/v0.8.0-rc.5), ccf74f5581bfaa3c154c5df60b8739b6fc29cf67. La distribució de codi ja és pública; ambdós Spaces privats, CPU Basic, RUNNING. El titular ha indicat que no vol contactar amb tercers; no s'envien consultes, ni se sol·liciten auditories externes, ni es contracten serveis. No es declara superada cap revisió independent. L'esborrany de consulta anterior no ha estat enviat. No es modifica la release, el codi operatiu ni l'allotjament.

## Contrast documental públic

- [Privacitat HF, apartats 1C/1D, 4B i 6](https://huggingface.co/privacy): el proveïdor recull dades de connexió, IP i dispositiu i utilitza cookies pròpies; retenció vinculada a necessitats del servei, seguretat i obligacions; possibilitat de tractament als EUA i altres països. No s'acredita termini concret ni absència de registres dels cossos de peticions del Space.
- [Regions HF](https://huggingface.co/docs/hub/storage-regions): els repositoris de comptes no Team/Enterprise s'emmagatzemen als EUA. Els controls de selecció de regió s'apliquen a organitzacions Team/Enterprise; no es garanteix localització exclusiva UE del runtime, logs o trànsit del compte PRO personal.
- [Spaces](https://huggingface.co/docs/hub/spaces-overview): public permet accés al codi i aplicació, protected restringeix codi però deixa l'aplicació accessible públicament, private restringeix tots dos. CPU Basic sense cost horari; no SLA acreditat.
- [Condicions HF](https://huggingface.co/terms-of-service) i [seguretat](https://huggingface.co/docs/inference-endpoints/guides/security): DPA documentat per Enterprise Hub; aquesta darrera pàgina tracta Inference Endpoints i no acredita contracte aplicable a Docker Spaces PRO. No inferir absència o existència de DPA del compte concret.
- [RGPD (text oficial), arts. 5, 6, 13, 28, 32 i capítol V](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng): la minimització tècnica no elimina les obligacions quan es tracten dades personals. Cal identificar finalitat, responsable, base jurídica, informació als interessats, rols/contractes i garanties de transferència quan siguin aplicables. Un avís o acceptació de risc no substitueix els requisits legals.

## Riscos residuals i controls existents

| Risc | Control RC.5 i disposició |
|---|---|
| Dades personals introduïdes en text o JSON | Avís de no introduir-les, processament local al contenidor, sense historial propi. No hi ha garantia de detecció o exclusió de dades personals. El proxy rep peticions HTTP. Pendent determinar garanties efectives, base jurídica i informació a l'usuari. |
| Dades de connexió i transferències | Política pública del proveïdor, ubicació i retenció concreta no acreditades; no prometre sobirania física, anonimat o absència de logs. |
| Disponibilitat i abús | Codi: 16 connexions simultànies, timeout de socket 10 s, limitador global per defecte 4 peticions/s amb capacitat 32, cos JSON màxim 8192 bytes, límits d'estructura. No és rate limit individual ni protecció DDoS acreditada. CPU Basic pot suspendre's. TLS/proxy efectius i límits allotjats pendents. |
| Resultats jurídics i fiscals | Fonts, avisos i dades fictícies visibles; cap actuació institucional ni generativa. Contrast editorial assistit i CI, però revisió jurídica independent no realitzada. |
| Accessibilitat | Proves automatitzades i ús humà parcial, sense conformitat WCAG acreditada. |
| Vulnerabilitats | Canal privat de GitHub confirmat pel titular, no provat amb notificació; triatge a assignar explícitament. No autoritzar proves sobre infraestructures allotjades. |
| Control lingüístic | Fals negatiu documentat; no alterar el detector. |

## Opcions de distribució

A. Mantenir RC.5 descarregable i execució local amb Docker. Ja operativa com a distribució pública de codi; és el camí que minimitza la comunicació de consultes a l'allotjament de SobiranIA. Els dos Spaces romanen privats.

B. Exposar el Space SobiranIA com a demo experimental. No és servei institucional, assessorament, infraestructura sobirana física ni versió estable. Mantenir CPU Basic, generatiu desactivat, PILOT privat, sense dades personals, sense automatismes nous. Abans d'exposar, completar identificació del responsable/contacte, informació de privacitat aplicable i valoració de base jurídica/rols/transferències; resoldre o revisar explícitament les portes internes d'accessibilitat/editorial/operació per a aquest abast sense presentar-les com a superades. No es poden suprimir obligacions legals per una acceptació de risc. Cal autorització específica del titular. Si es compleixen condicions, passar només SobiranIA a Public via Settings; verificar accés anònim, visor, consulta sintètica, avisos, absència d'accés al PILOT i TLS observable; revertir a Private en regressió o incident. No exposar cap token, no activar pagaments. El connector no permet el canvi de visibilitat.

C. Si no es poden acreditar garanties adequades de B, una demostració que processi les entrades exclusivament al navegador reduiria l'exposició de consultes i expedients; no eliminaria metadades de connexió del proveïdor. Requeriria una decisió de disseny separada i validació, no és funcionalitat actual ni s'executa ara. Alternativament mantenir A.

## Avís informatiu proposat (esborrany, no política jurídica completa)

SobiranIA és una demostració tècnica experimental, cívica i independent. Les consultes i els expedients es processen al servidor del Space; no s'implementa historial propi persistent ni s'envien a models externs en el perfil validat. No introduïu dades personals, confidencials ni secrets. Hugging Face pot tractar dades de connexió i aplicar les seves pròpies condicions de privacitat; el tractament pot tenir lloc fora de la UE. No es garanteix anonimat ni allotjament exclusivament europeu. Les fitxes són orientatives i els escenaris són ficticis. Podeu descarregar i executar localment el codi.

Abans de considerar-lo avís de servei públic cal completar identitat del responsable, canal privat efectiu per exercir drets i incidències, finalitats i base jurídica, destinataris, retenció i transferències aplicables, drets i autoritat competent. No publicar dades personals del titular sense la seva aprovació. El canal de vulnerabilitats no substitueix el contacte de privacitat.

## Decisió actual

Conservar A i preparar B, sense contacte extern ni canvi de visibilitat. Les comprovacions tècniques i administratives previstes són suficients per tancar el desenvolupament, no per declarar compliment jurídic. Revisions independents ajornades per decisió del titular de no sol·licitar-les; no es donen per superades. El següent pas concret és identificar el responsable i canal de contacte que el titular vol utilitzar per a la demo i decidir l'abast públic després de revisar els riscos i requisits restants. No es genera RC.6 ni es fan més proves funcionals redundants. No s'incrementen costos.

## Identificació del responsable — 13/12/2026

El titular confirma la titularitat personal i autoritza publicar el nom i contacte indicats a [Privacitat i transparència](AVIS_PRIVACITAT.md). Subcontrol d'identificació i designació de contacte completat; no s'ha enviat cap missatge ni comprovat el lliurament de correu. La informació és pública al repositori, no desplegada al visor. Resten base jurídica, rols/transferències, retenció, procediment de drets, garanties d'allotjament i disposició de les portes internes. No s'autoritza obertura del Space ni es declara conformitat. No es modifica el candidat immutable.

## Accés des de la interfície RC.5

Verificat al fitxer web/index.html del commit immutable ccf74f5581bfaa3c154c5df60b8739b6fc29cf67: la navegació ràpida inclou «Privacitat i transparència» i la secció enllaça directament a docs/PRIVACITAT.md de main. Aquesta nota inclou ara el responsable, contacte i enllaç a AVIS_PRIVACITAT.md a la capçalera. Per tant, la ruta d'accés documental existeix sense alterar HTML, runtime, tag ni paquet. Comprovació del codi i destinació, no prova autenticada del clic en navegador. No equival a un avís visible abans de cada enviament, ni a compliment complet de l'article 13 del RGPD. Les condicions de base jurídica, rols, retenció, transferències i gestió de drets continuen pendents; no es declara aptitud pública. No s'ha contactat amb tercers.

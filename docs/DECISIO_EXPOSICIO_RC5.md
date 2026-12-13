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

## Resolució de l'arquitectura i del contracte — 13/12/2026

El titular opta expressament per conservar Docker i continuar resolent les condicions d'exposició. Es descarta ara la migració del processament al navegador. No s'autoritzen nous costos, contacte amb tercers, canvi de visibilitat, nou candidat ni modificacions de la release immutable.

Nova evidència: [DPA públic de Hugging Face](https://cdn-media.huggingface.co/landing/assets/Data%20Processing%20Agreement.pdf), pàgines 1–2 (incorporació per referència al contracte aplicable, definició de Services per l'acord o comanda) i definicions de clàusules contractuals tipus, obligacions de tractament, seguretat i subencarregats. No esmenta expressament Spaces; la mera disponibilitat del model contractual no acredita la seva incorporació a PRO. Les [condicions generals](https://huggingface.co/terms-of-service) remeten a la política de privacitat i a condicions suplementàries, però no s'hi ha localitzat una incorporació inequívoca del DPA als Docker Spaces PRO. L'accés al document de condicions suplementàries i al text complet de privacitat ha fallat en aquesta consulta. La [documentació de seguretat del Hub](https://huggingface.co/docs/hub/en/security) ofereix expressament el DPA via Enterprise. Les garanties d'Inference Endpoints no s'extrapolen a Spaces. No s'ha acreditat una certificació DPF activa aplicable al proveïdor ni un altre mecanisme concret de transferència en aquest contracte.

**Disposició contractual:** no afirmar que PRO no té DPA; afirmar que no se n'ha acreditat l'aplicació. Si el proveïdor tracta dades per compte del titular, l'article 28 del [RGPD](https://eur-lex.europa.eu/eli/reg/2016/679/oj/spa) exigeix garanties i un instrument vinculant. Els rols depenen dels tractaments efectius, no de la simple etiqueta del pla. Una política pública, SOC 2, avís, acceptació de riscos, absència d'historial o caràcter gratuït no substitueixen aquest instrument quan és exigible. Les transferències s'han d'avaluar separadament. No obrir el servei interactiu de text lliure amb aquest bloqueig sense resoldre. Tampoc s'ha acreditat que la llei exigeixi necessàriament un assessor o auditor extern en aquest projecte.

## Proposta operativa pròpia per a aprovació del titular

No és una política implantada ni una acceptació jurídica. A aplicar abans d'exposició, independentment del proveïdor escollit.

| Tractament | Finalitat i base proposada | Retenció i controls proposats |
|---|---|---|
| Consultes, hipòtesis i expedients sintètics | Retornar el resultat sol·licitat. No es demanen dades personals; si n'hi ha de manera incidental, cal valorar necessitat i base (possible interès legítim art. 6.1.f, no validat). No s'autoritza tractament de categories especials art. 9 ni casos personals reals. | Memòria transitòria durant el càlcul, sense registre persistent propi. No prometre esborrament físic ni absència de registres de plataforma. |
| Seguretat del servei | Mantenir disponibilitat i detectar abús; possible interès legítim art. 6.1.f, subjecte a ponderació. | Comptador global en memòria; no crear perfils ni nous logs de contingut. |
| Contacte ordinari i incidències | Respondre peticions voluntàries i mantenir el projecte; proposta art. 6.1.f, amb ponderació documentada. | Proposta: suprimir o anonimitzar comunicacions ordinàries als 90 dies del tancament, excepte necessitat justificada de conservació. No s'ha configurat la bústia. |
| Exercici de drets | Compliment d'obligacions aplicables, art. 6.1.c. | Minimitzar dades, documentar resposta i conservar només durant el període justificat per compliment i defensa de reclamacions. Revisió anual dels casos tancats; no inventar un termini legal uniforme. |

Ponderació preliminar: finalitat legítima de facilitar l'accés a una demo i gestionar incidències, necessitat de processar només les entrades requerides, expectatives d'una resposta i absència de perfilat propi. Riscos: text lliure pot incloure identitat, opinions polítiques o altres categories especials, tractament allotjat i possibles menors. Mitigacions existents: avisos, no historial propi, no inferència externa, alternativa local. No és suficient per acreditar base en tots els casos; no extrapolar la ponderació a dades sensibles, proveïdor o transferències. Evitar qualsevol ús de dades per a màrqueting, perfilat o entrenament.

Procediment proposat de drets: recepció al contacte publicat, registre privat mínim de data, objecte i estat; verificar identitat només quan hi hagi dubte raonable; no sol·licitar credencials o documents innecessaris; localitzar dades sota control propi i distingir les del proveïdor; respondre en el termini general d'un mes (art. 12.3, possibles extensions motivades en els casos previstos); limitar accés i no publicar expedients a GitHub. Si hi ha un incident amb dades personals, avaluar risc i documentar; aplicar arts. 33–34 quan correspongui (inclòs termini de 72 hores de notificació quan sigui exigible). El titular gestiona el triatge o designa una persona autoritzada. No enviar correus de prova ni iniciar contacte extern. Aquest procediment no acredita la implantació, la configuració de la bústia ni el compliment.

## Punt de decisió concret

1. Comprovar si el compte PRO disposa d'un acord aplicable a Docker Spaces ja incorporat o descarregable des de la documentació contractual del compte, sense acceptar noves condicions ni contactar amb suport. No es coneix un menú específic de DPA en PRO.
2. Si hi ha evidència, revisar cobertura del servei, rols, transferències, retenció i informació al visitant; completar l'acceptació operativa i la disposició de les portes internes, sense simular revisions independents.
3. Si no hi ha evidència, mantenir l'allotjament HF privat i la distribució local pública. Alternativa coherent amb Docker: avaluar, sense contractació ni desplegament automàtic, un allotjament existent que acrediti DPA, transferències i costos; requereix decisió separada. No reiterar la mateixa cerca ni declarar resolt el bloqueig per aprovació del risc.


## Decisió del titular: demostració pública limitada — 13/12/2026

El titular autoritza avançar amb l'obertura pública de SobiranIA RC.5 a Hugging Face com a demostració tècnica experimental per a persones interessades i administracions que vulguin conèixer i provar el programari. No és un servei de producció, ni una eina per tramitar casos reals, ni una infraestructura institucional. PILOT permanentment privat. Es manté Docker, CPU Basic, generatiu desactivat, zero costos addicionals i cap contacte extern. En una futura fase d'escalat es preveu migrar a una infraestructura amb condicions adequades a l'abast i reavaluar operació, privacitat i seguretat abans del canvi.

El titular decideix deixar de cercar evidències contractuals en aquesta fase i operar sota la seva presumpció de compliment del contracte aplicable. Es registra com a hipòtesi del titular, no com a fet verificat, certificació, dictamen jurídic, DPA signat o garantia de residència europea. No s'han acreditat la cobertura contractual de PRO, les transferències concretes ni la retenció del proveïdor. La decisió operativa modifica la porta interna d'autorització només per a aquesta demostració acotada; no elimina obligacions legals aplicables, ni dona per superades les revisions independents, ni autoritza una release estable. Si es coneix una incompatibilitat contractual, un incident amb dades o una regressió de seguretat, suspendre l'exposició i tornar a Private. No tractar casos reals ni dades personals; l'avís no és garantia que no se'n puguin introduir accidentalment. El responsable ha de gestionar incidències i drets conforme a les obligacions aplicables.

### Execució i comprovació posterior

- Canviar exclusivament gcjordi/SobiranIA de Private a Public a https://huggingface.co/spaces/gcjordi/SobiranIA/settings. El connector no permet modificar la visibilitat: acció manual del titular. No canviar el PILOT, hardware, secrets ni variables.
- Comprovar per API la visibilitat, commits esperats (SobiranIA 5ccf739338f51036b9a77cc576a9d3deeca8c204; PILOT 966b1c6a915dd3a2ed77fb163a5f38c0c32ce28a), runtime i CPU Basic.
- Verificar des d'un context anònim l'accés al visor públic i l'absència d'accés al PILOT; consulta sintètica «On puc consultar la normativa vigent de Catalunya?» a Dret, generatiu desactivat i enllaç de privacitat existent. No repetir les bateries B1–B4. Diferenciar comprovació API de comprovació real del navegador.
- Si falla, tornar només SobiranIA a Private i diagnosticar. Si passa, registrar acta de demostració pública, no certificació ni release estable.

La pre-release immutable v0.8.0-rc.5 i els binaris publicats es preserven. No s'ha canviat encara la visibilitat.

## Obertura pública executada — 13/12/2026

El titular confirma el canvi de visibilitat autoritzat. Contrast API Hugging Face: SobiranIA public, RUNNING, Docker, CPU Basic actual/sol·licitada, commit 5ccf739338f51036b9a77cc576a9d3deeca8c204 intacte. SobiranIA-PILOT private, RUNNING, Docker, CPU Basic, commit 966b1c6a915dd3a2ed77fb163a5f38c0c32ce28a intacte. Release GitHub v0.8.0-rc.5 publicada, prerelease=true, immutable=true. [Demo pública](https://huggingface.co/spaces/gcjordi/SobiranIA). No s'han contractat recursos nous ni modificat el codi. La verificació HTTP anònima del visor i /api/estat amb l'eina web ha fallat per impossibilitat d'accés de l'eina, no és evidència d'una fallada del servei; resta la comprovació funcional en un navegador sense sessió. No s'ha provat l'accés anònim al PILOT. Es manté l'abast de demostració experimental amb dades fictícies, sense casos reals, generatiu desactivat segons configuració validada anteriorment, garanties contractuals no verificades i revisions independents no realitzades. No és release estable ni servei de producció.

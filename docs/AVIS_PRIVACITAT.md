# Privacitat i transparència — SobiranIA

13/12/2026 · Informació del projecte i preparació de la demostració allotjada RC.5. La distribució del programari és pública; els dos Spaces continuen privats. Aquesta informació no acredita compliment jurídic ni autoritza l'obertura pública.

## Responsable i contacte

Jordi Garcia Castillón, persona física i responsable del projecte SobiranIA. Contacte de privacitat i exercici de drets: [info@jordigarcia.eu](mailto:info@jordigarcia.eu). Identitat i contacte facilitats expressament pel titular per a publicació. El projecte és una iniciativa cívica independent i no institucional. No es publica cap altra dada personal del responsable.

## Finalitat i funcionament

SobiranIA proporciona una demostració documental i computacional experimental i gratuïta. Les fitxes són orientatives i els escenaris són ficticis. No executa tràmits ni pren decisions administratives. L'aplicació no demana un compte propi, no implementa historial persistent de consultes ni analítica pròpia. La consulta de text lliure i el JSON d'expedients es processen al servidor del Space; en el perfil validat no s'envien a models d'IA externs. No introduïu dades personals, confidencials o secrets.

Per reduir la comunicació de consultes a un servei allotjat, podeu [descarregar la pre-release RC.5](https://github.com/gcjordi/sobirania/releases/tag/v0.8.0-rc.5) i executar-la localment. En aquest cas l'operador de la vostra infraestructura controla les seves condicions de tractament.

## Allotjament i destinataris

Hugging Face allotja els Spaces i rep el trànsit necessari per prestar el servei. Pot tractar IP, dades de connexió, dispositiu i altres dades segons la seva [política de privacitat](https://huggingface.co/privacy). La ubicació del runtime, la retenció específica de logs i cossos HTTP, els destinataris/subencarregats i les garanties contractuals i de transferència aplicables al pla concret no estan acreditats. Les [regions del Hub](https://huggingface.co/docs/hub/storage-regions) no garanteixen una residència exclusiva a la UE per al compte personal. No es promet anonimat ni absència de registres del proveïdor.

## Drets i contacte

Podeu adreçar al contacte indicat sol·licituds d'accés, rectificació, supressió, limitació, oposició i, quan sigui aplicable, portabilitat. Podeu presentar una reclamació davant l'autoritat de protecció de dades competent, com ara l'[AEPD](https://www.aepd.es/). No publiqueu dades personals en issues o discussions. Per a vulnerabilitats utilitzeu preferentment el [canal de seguretat del repositori](https://github.com/gcjordi/sobirania/security). No es demana informació identificativa excessiva.

## Condicions pendents abans d'exposició

Cal concretar i documentar la base jurídica de cada tractament, els rols del proveïdor, destinataris i garanties internacionals, la retenció de comunicacions i el procediment efectiu de gestió de drets. No hi ha una política de retenció concreta de la bústia verificada; les dades de contacte s'han de limitar a la resposta, gestió de drets i obligacions aplicables. No s'infereix el consentiment pel simple ús de la demo. Els requisits de l'article 13 i altres articles aplicables del [RGPD](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng) no queden satisfets només amb aquesta nota. Revisió independent no realitzada. Abans d'una eventual obertura, fer aquesta informació accessible des de la interfície i completar les condicions aplicables. Vegeu [nota tècnica](PRIVACITAT.md) i [decisió d'exposició](DECISIO_EXPOSICIO_RC5.md).

## Accés des de la interfície RC.5

Verificat al fitxer web/index.html del commit immutable ccf74f5581bfaa3c154c5df60b8739b6fc29cf67: la navegació ràpida inclou «Privacitat i transparència» i la secció enllaça directament a docs/PRIVACITAT.md de main. Aquesta nota inclou ara el responsable, contacte i enllaç a AVIS_PRIVACITAT.md a la capçalera. Per tant, la ruta d'accés documental existeix sense alterar HTML, runtime, tag ni paquet. Comprovació del codi i destinació, no prova autenticada del clic en navegador. No equival a un avís visible abans de cada enviament, ni a compliment complet de l'article 13 del RGPD. Les condicions de base jurídica, rols, retenció, transferències i gestió de drets continuen pendents; no es declara aptitud pública. No s'ha contactat amb tercers.

## Continuïtat Docker i requisits restants

El titular confirma conservar Docker. Vegeu [contrast del DPA i proposta operativa pròpia](DECISIO_EXPOSICIO_RC5.md). DPA públic localitzat, però aplicabilitat a PRO/Docker Spaces no acreditada. Bases i retenció pròpies proposades, no adoptades; procediment de drets preparat pendent d'implantació. No s'ha contactat amb tercers ni autoritzat l'obertura del Space. La pre-release immutable continua intacta.

## Abast de la demostració pública prevista — 13/12/2026

SobiranIA Online és una demostració tècnica experimental per conèixer i provar les funcionalitats amb consultes i escenaris ficticis. No està destinada a gestionar expedients reals, dades personals, dades sensibles ni informació confidencial. No és un servei institucional, assessorament jurídic ni sistema de producció. L'allotjament temporal a Hugging Face no implica garanties de residència exclusiva a la UE ni certificació de compliment normatiu; l'aplicabilitat de les garanties contractuals específiques al compte PRO no s'ha verificat independentment. El titular preveu una revisió de les condicions d'allotjament, seguretat i privacitat abans d'una ampliació de l'abast o de l'escala. L'execució local del programari continua disponible. Contacte de privacitat: info@jordigarcia.eu.

## Obertura pública executada — 13/12/2026

El titular confirma el canvi de visibilitat autoritzat. Contrast API Hugging Face: SobiranIA public, RUNNING, Docker, CPU Basic actual/sol·licitada, commit 5ccf739338f51036b9a77cc576a9d3deeca8c204 intacte. SobiranIA-PILOT private, RUNNING, Docker, CPU Basic, commit 966b1c6a915dd3a2ed77fb163a5f38c0c32ce28a intacte. Release GitHub v0.8.0-rc.5 publicada, prerelease=true, immutable=true. [Demo pública](https://huggingface.co/spaces/gcjordi/SobiranIA). No s'han contractat recursos nous ni modificat el codi. La verificació HTTP anònima del visor i /api/estat amb l'eina web ha fallat per impossibilitat d'accés de l'eina, no és evidència d'una fallada del servei; resta la comprovació funcional en un navegador sense sessió. No s'ha provat l'accés anònim al PILOT. Es manté l'abast de demostració experimental amb dades fictícies, sense casos reals, generatiu desactivat segons configuració validada anteriorment, garanties contractuals no verificades i revisions independents no realitzades. No és release estable ni servei de producció.

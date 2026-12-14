# Nota tècnica de privacitat — candidat documental i computacional

**Informació del projecte i contacte de privacitat (13/12/2026).** Responsable: Jordi Garcia Castillón, persona física. Contacte: [info@jordigarcia.eu](mailto:info@jordigarcia.eu). Consulteu l'[avís ampliat de privacitat i transparència](https://github.com/gcjordi/sobirania/blob/b446e44962c56a3160b1183a57c08433ac03f3a1/docs/AVIS_PRIVACITAT.md) per a les finalitats, el tractament tècnic, l'allotjament, els drets i el contacte. **No introduïu dades personals, confidencials ni credencials.** Les consultes es processen al servidor del Space; no s'implementa historial propi persistent ni s'envien a models externs en el perfil validat. Les condicions específiques de retenció i transferència del proveïdor no estan acreditades. La distribució del programari és pública, els dos Spaces continuen privats.

**Abast:** SobiranIA és un projecte cívic independent en fase de pilot privat, no un servei institucional. Aquesta nota descriu l'arquitectura pròpia, no constitueix una declaració de compliment jurídic ni una política completa de tractament d'un servei públic.

## Flux de dades

| Dada | Tractament propi | Persistència pròpia prevista |
|---|---|---|
| Consulta lliure | POST JSON al servidor; detecció lingüística local en mode estricte, cerca documental | Cap historial implementat |
| Hipòtesis numèriques | POST JSON; càlcul determinista | Cap historial implementat |
| Expedient JSON | Enviament del fitxer compacte en verificar-lo; límit de cos de 8192 bytes | Cap registre persistent d'expedients |
| Resultats descarregats | Descàrrega al dispositiu de la persona usuària | Fitxers sota el seu control |
| Control de trànsit | Comptador global en memòria; no identifica usuaris | Cap perfil individual |
| Corpus | Fitxes, manifest i guia distribuïts amb el codi | Fitxers del projecte |
| Quarantena experimental | Captures de fonts públiques per operació local explícita, separades de les consultes | Magatzem local opcional |

Els formularis no demanen identitat, correu, document d'identitat ni credencials. No introduïu dades personals, secrets o informació confidencial en consultes o expedients. El codi del servidor no implementa historial persistent de consultes ni registre HTTP propi de peticions; això no impedeix que el sistema operatiu, el proxy, el proveïdor o el navegador conservin dades. Els resultats i hipòtesis continuen en memòria mentre són necessaris; no s'acredita esborrament físic de memòria ni del dispositiu.

El perfil documental provat no envia consultes a models remots. Lingua s'executa localment. L'adaptador generatiu experimental es manté desactivat. Els enllaços externs són opcionals i poden aplicar les seves pròpies condicions. No hi ha JavaScript de tercers, galetes pròpies ni emmagatzematge persistent de navegador implementat en aquest perfil. Les proves de navegador comproven absència de galetes, localStorage i sessionStorage després dels fluxos provats i absència de peticions externes automàtiques; no equivalen a una auditoria de tots els fluxos.

## Allotjament i operació

El Space privat usa un proveïdor extern. No s'ha verificat la configuració efectiva dels registres, retenció, ubicació de tractament, subencarregats ni controls d'accés del proveïdor. La validació local no substitueix aquesta comprovació. Abans d'obrir un servei públic cal identificar l'operador responsable, les finalitats, el règim jurídic aplicable, les condicions del proveïdor, la retenció, els drets i el contacte efectiu. No s'atribueixen garanties jurídiques no verificades.

Per a execució pròpia es recomana un entorn aïllat, només lectura, usuari no root i sense xarxa externa quan no sigui necessària. Les descàrregues queden sota control local. El fitxer de quarantena només es genera per ordre explícita i no incorpora consultes. No s'activa cap captura automàtica des de la web.

La nota es revisarà quan canviïn els fluxos de dades, l'allotjament o l'abast. La porta de privacitat resta pendent de validació jurídica i operativa.

La comprovació funcional autenticada del Space resta pendent: el context del navegador connectat no està disponible. La revisió del proveïdor i les dades d'accés no es poden deduir de l'arquitectura local. Vegeu [expedient de decisió](DECISIO_RC_080.md).

## Estat RC.3 — 13/12/2026

La consulta documental allotjada real ha estat confirmada amb dades sintètiques; el generatiu es mostra desactivat. [Acta de transferència i acceptació parcial](https://github.com/gcjordi/sobirania/blob/baf5677fbf7b7df84d45fa28bfda2d9e112eac20/docs/TRANSFERENCIA_PRIVADA_RC3.md). Aquesta evidència actualitza l'estat històric anterior, però no acredita tots els fluxos ni les condicions efectives del proveïdor. La porta jurídica i operativa no es dona per superada.

## Estat RC.5 — comprovació administrativa

L'acceptació funcional prevista i la inspecció visual de Settings dels dos Spaces privats han estat completades. No hi ha variables ni secrets personalitzats ni buckets muntats visibles. Aquesta observació no acredita la retenció, el tractament de dades, la ubicació o les condicions contractuals del proveïdor. Vegeu [LLANCAMENT.md](LLANCAMENT.md) i [TANCAMENT_RC5.md](https://github.com/gcjordi/sobirania/blob/b446e44962c56a3160b1183a57c08433ac03f3a1/docs/TANCAMENT_RC5.md). La validació jurídica i els controls del proveïdor continuen pendents; no es declara aptitud per a un servei públic.

## Decisió d'exposició RC.5

[Informe de decisió pública](https://github.com/gcjordi/sobirania/blob/b446e44962c56a3160b1183a57c08433ac03f3a1/docs/DECISIO_EXPOSICIO_RC5.md): revisió de documentació pública del proveïdor i requisits de privacitat, riscos residuals i opcions de distribució. El titular no vol contactar amb tercers ni sol·licitar auditories externes; no s'acrediten revisions independents. Distribució de codi publicada, exposició dels Spaces no autoritzada ni executada. Cal definir responsable i contacte efectiu i resoldre les condicions aplicables abans de l'exposició. No es modifica el candidat immutable ni s'afegeixen costos.

## Identificació del responsable — 13/12/2026

El titular confirma la titularitat personal i autoritza publicar el nom i contacte indicats a [Privacitat i transparència](https://github.com/gcjordi/sobirania/blob/b446e44962c56a3160b1183a57c08433ac03f3a1/docs/AVIS_PRIVACITAT.md). Subcontrol d'identificació i designació de contacte completat; no s'ha enviat cap missatge ni comprovat el lliurament de correu. La informació és pública al repositori, no desplegada al visor. Resten base jurídica, rols/transferències, retenció, procediment de drets, garanties d'allotjament i disposició de les portes internes. No s'autoritza obertura del Space ni es declara conformitat. No es modifica el candidat immutable.

## Accés des de la interfície RC.5

Verificat al fitxer web/index.html del commit immutable ccf74f5581bfaa3c154c5df60b8739b6fc29cf67: la navegació ràpida inclou «Privacitat i transparència» i la secció enllaça directament a docs/PRIVACITAT.md de main. Aquesta nota inclou ara el responsable, contacte i enllaç a AVIS_PRIVACITAT.md a la capçalera. Per tant, la ruta d'accés documental existeix sense alterar HTML, runtime, tag ni paquet. Comprovació del codi i destinació, no prova autenticada del clic en navegador. No equival a un avís visible abans de cada enviament, ni a compliment complet de l'article 13 del RGPD. Les condicions de base jurídica, rols, retenció, transferències i gestió de drets continuen pendents; no es declara aptitud pública. No s'ha contactat amb tercers.

## Abast de la demostració pública prevista — 13/12/2026

SobiranIA Online és una demostració tècnica experimental per conèixer i provar les funcionalitats amb consultes i escenaris ficticis. No està destinada a gestionar expedients reals, dades personals, dades sensibles ni informació confidencial. No és un servei institucional, assessorament jurídic ni sistema de producció. L'allotjament temporal a Hugging Face no implica garanties de residència exclusiva a la UE ni certificació de compliment normatiu; l'aplicabilitat de les garanties contractuals específiques al compte PRO no s'ha verificat independentment. El titular preveu una revisió de les condicions d'allotjament, seguretat i privacitat abans d'una ampliació de l'abast o de l'escala. L'execució local del programari continua disponible. Contacte de privacitat: info@jordigarcia.eu.

## Obertura pública executada — 13/12/2026

El titular confirma el canvi de visibilitat autoritzat. Contrast API Hugging Face: SobiranIA public, RUNNING, Docker, CPU Basic actual/sol·licitada, commit 5ccf739338f51036b9a77cc576a9d3deeca8c204 intacte. SobiranIA-PILOT private, RUNNING, Docker, CPU Basic, commit 966b1c6a915dd3a2ed77fb163a5f38c0c32ce28a intacte. Release GitHub v0.8.0-rc.5 publicada, prerelease=true, immutable=true. [Demo pública](https://huggingface.co/spaces/gcjordi/SobiranIA). No s'han contractat recursos nous ni modificat el codi. La verificació HTTP anònima del visor i /api/estat amb l'eina web ha fallat per impossibilitat d'accés de l'eina, no és evidència d'una fallada del servei; resta la comprovació funcional en un navegador sense sessió. No s'ha provat l'accés anònim al PILOT. Es manté l'abast de demostració experimental amb dades fictícies, sense casos reals, generatiu desactivat segons configuració validada anteriorment, garanties contractuals no verificades i revisions independents no realitzades. No és release estable ni servei de producció.

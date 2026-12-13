# Decisió de llançament — estat operatiu RC.3

Data: 13/12/2026. Candidat original GitHub be64fe3bfd99358646d98d03a4845191155b8f28, ZIP 4cb41fc3e7c5807efd36711049cd2634d4dd82cca382ad230a445286b766d852. HF f255df7e615af276300690abb4a4c7043befd2c6, private, Docker, CPU Basic actual i sol·licitada, RUNNING per metadades. Nucli del commit documental 8101e25f55ba71fe99de1227d99342bf0ea3fa84: [49162117286](https://github.com/gcjordi/sobirania/actions/runs/49162117286) success. API de releases: cap release. main protegida. Cap canvi del runtime, maquinari, permisos o visibilitat.

## Portes operatives, situació consolidada

| Control | Evidència disponible | Disposició |
|---|---|---|
| Nucli, corpus, seguretat, dependències | Nou workflows del candidat; 361 proves originals, zero troballes en reconstrucció CI; 364 proves en commit documental posterior | Superat dins l'abast CI, no escaneig HF |
| Distribució | 83 fitxers, manifest i paquet verificats; bateria de navegador des del ZIP a 320 px | Superat |
| Governança | Configuració A1–A5 i decisió de conservar Apps del titular | Decisió administrativa resolta, no auditoria exhaustiva de credencials o proveïdors |
| Consulta i B1 | Captures de consulta i guia | Superat en els casos provats |
| B2 | Fitxa revisada correcta amb perfil jurídic explícit | Parcial: selecció automàtica i missatge ambigu; no amagar incidència |
| B3 | Càlcul i presentació fiscal; botó JSON disponible | Superat per càlcul/visualització; no s'ha inspeccionat la descàrrega fiscal |
| B4 | Exportació compacta aportada pel titular i reproducció local registrada | Reimportació a la UI allotjada encara no observada |
| B5 | Visibilitat privada, CPU Basic, generatiu desactivat segons visor | Parcial: configuració efectiva, accessos, proxy/TLS, registres i proveïdor pendents |
| C | Revisions independents d'accessibilitat, editorial i privacitat | Pendents |

Vegeu TRANSFERENCIA_PRIVADA_RC3.md, VERIFICACIO_FINAL.md i TANCAMENT_RC3.md. Els documents històrics no es consideren estats actuals si han estat actualitzats per actes posteriors.

## Contrast de documentació del proveïdor (13/12/2026)

- [Visibilitat de Spaces](https://huggingface.co/docs/hub/spaces-overview): un Space privat limita codi i aplicació a titular i col·laboradors. Un Space protected manté el codi restringit, però l'aplicació és accessible públicament mitjançant la URL d'incrustació. No és una alternativa d'accés privat a l'aplicació.
- [Política de privacitat](https://huggingface.co/privacy), apartats 4B i 6: retenció segons necessitats del servei, seguretat, obligacions i interessos legítims; possibilitat de tractament als EUA i altres països. No identifica termini concret dels logs HTTP d'aquest Space ni acredita el tractament dels cossos de peticions.
- [Regions d'emmagatzematge](https://huggingface.co/docs/hub/storage-regions): els controls de selecció de regions documentats per a organitzacions Team/Enterprise permeten seleccionar regió de Spaces i afecten emmagatzematge i runtime. No hi ha evidència d'una regió UE contractualment garantida per aquest Space personal.
- [Seguretat del Hub](https://huggingface.co/docs/hub/en/security): el proveïdor anuncia disponibilitat de DPA en Enterprise. No es pressuposa una DPA aplicable a l'actual pla ni que una contractació addicional sigui necessària o suficient per a aquest ús.

Conclusió: la documentació pública no resol B5/C. L'arquitectura local no implementa historial propi, però això no exclou tractament de dades de connexió o contingut pel proveïdor. No introduir dades personals ni confidencials. No incrementar costos.

## Preguntes concretes per al proveïdor (esborrany, no enviat)

Contacte publicat: privacy@huggingface.co. Consultar abans d'exposar una aplicació Docker pública CPU Basic:
1. Are HTTP request bodies, response bodies, headers, IP addresses or access logs retained by the Space reverse proxy, platform or subprocessors? What are the retention periods and deletion controls?
2. Which jurisdictions are used for processing and storage for a personal-account Docker Space on CPU Basic? Can any location commitment be made under the current plan?
3. What controller/processor terms, DPA availability, transfer safeguards and subprocessor list apply to a public demo hosted under the current plan?
4. Which access, incident-response and abuse-management controls are available for this configuration?

No s'envia el nom del compte, expedients, credencials o altres detalls privats en aquest esborrany genèric. El titular haurà de confirmar identitat del responsable i contacte efectiu amb assessorament competent.

## Decisió recomanada (no autorització)

Congelar funcionalitats del candidat. No reiterar tests superats ni obrir nous laboratoris sense una incidència concreta. Completar la reimportació allotjada de l'expedient existent i revisar Settings sense exposar secrets. Preparar revisió humana d'accessibilitat i editorial independent; resoldre el tractament del proveïdor i les incidències UX abans de declarar una release estable o exposar el servei.

Separar en dues decisions una eventual distribució del programari i una eventual demostració pública allotjada. Si el titular vol una pre-release de codi font amb abast explícit de prototip tècnic i sense declaracions de compliment, cal acordar aquest abast i les portes aplicables abans de publicar-la, no anomenar-la estable ni substituir les portes existents unilateralment. No crear tag o release, ni fer públic/protected el Space, sense autorització específica. El GitHub font ja és públic. No es declara infraestructura institucional ni generativa operativa.

## Actualització de B4 i proposta d'entorns

Reimportació allotjada B4 confirmada per captura del titular; vegeu TRANSFERENCIA_PRIVADA_RC3.md. Es proposa mantenir PILOT privat com a entorn de validació i crear en el futur un Space públic separat per a la demostració validada, mantenint GitHub com a font de veritat. Proposta, no decisió autoritzada. CPU Basic no té cost per hora; la documentació actual del proveïdor exigeix subscripció per crear o duplicar Spaces Docker en CPU Basic (https://huggingface.co/docs/hub/en/spaces-overview). Cal verificar elegibilitat del pla existent, nom disponible i absència de costos nous abans de crear un segon Space. No crear-lo ni obrir el PILOT sense autorització específica; no replicar secrets. Cap canvi de visibilitat, hardware o permisos. Les portes de privacitat, allotjament i revisió independent continuen pendents.

## Separació d'entorns executada

Titular conforme amb la proposta. [Acta d'entorns](ENTORNS_SOBIRANIA.md): nou Space SobiranIA creat privat amb CPU Basic, 83 fitxers del paquet verificat i .gitattributes idèntic; PILOT intacte. Resta arrencada/acceptació específica i portes prèvies a exposició; no es publica release o servei encara.

## Actualització de candidat RC.4

La incidència B2 s'ha corregit i validat al PILOT allotjat. Promoció privada seqüencial a SobiranIA executada amb integritat verificada. Vegeu [acta RC.4](TRANSFERENCIA_PRIVADA_RC4.md). Aquest document conserva els antecedents RC.3; les evidències RC.4 corresponen al nou commit i paquet, no s'equiparen a la imatge allotjada. Queda la prova de fum específica del segon Space, B5, revisions independents i decisió de release/exposició. No cal repetir l'acceptació B2 del PILOT ni tornar a autoritzar la promoció ja completada.

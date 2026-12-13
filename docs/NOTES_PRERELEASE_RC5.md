# SobiranIA v0.8.0-rc.5 — candidat tècnic documental i computacional

Primera pre-release tècnica de SobiranIA, una iniciativa cívica independent i de codi obert (AGPL-3.0). No és un servei institucional ni una versió estable.

## Funcionalitats disponibles

- Recuperació documental local en català i guia de 19 preguntes basades en 16 fitxes revisades.
- Cinc perfils documentals deterministes i coordinador transversal.
- Simulacions hipotètiques de país, comparació d'escenaris i anàlisi de sensibilitat.
- Expedients d'estudi exportables i reproduïbles.
- Execució local amb Docker i eines de verificació de la integritat.

RC.4 va corregir l'encaminament jurídic i la distinció entre corpus. RC.5 resol el bloqueig del visor dels dos Spaces autoritzats, amb protecció d'emmarcat restrictiva fora d'aquests.

## Evidències tècniques

373 proves unitàries, 9 workflows integrals i 19/19 grups Guardian superats. L'escaneig de dependències de la imatge reconstruïda en CI no va detectar vulnerabilitats en el seu abast i moment d'execució. No acredita absència de vulnerabilitats ni auditoria de la imatge allotjada. Acceptació funcional prevista al PILOT i prova de fum al segon Space completades segons les actes.

## Limitacions

Motor generatiu experimental desactivat. El detector estricte de català pot rebutjar consultes legítimes. Les simulacions són fictícies; les fitxes no acrediten vigència jurídica ni constitueixen assessorament. Els hashes no són signatures d'autoria. Revisions independents d'accessibilitat, jurídica/editorial i privacitat, i validació pública pendents. No introduïu dades personals ni confidencials. Els dos Spaces romanen privats.

## Integritat i distribució

- Commit font: `ccf74f5581bfaa3c154c5df60b8739b6fc29cf67`
- Paquet: `sobirania-v0.8.0-rc.5.zip`, 85 fitxers
- SHA-256: `6f0449452eb02ed2f76107198e68cad01cd5c9703c6bbacd549326642980ac8e`
- El manifest del paquet original manté els indicadors d'absència d'autorització pública del servei i d'acceptació de risc; no s'han reescrit. La distribució d'aquesta pre-release de codi font s'ha autoritzat separadament.
- [Preflight RC.5](https://github.com/gcjordi/sobirania/blob/main/docs/PREFLIGHT_RC_080_5.md)
- [Acceptació RC.5](https://github.com/gcjordi/sobirania/blob/main/docs/TRANSFERENCIA_PRIVADA_RC5.md)
- [Tancament RC.5](https://github.com/gcjordi/sobirania/blob/main/docs/TANCAMENT_RC5.md)

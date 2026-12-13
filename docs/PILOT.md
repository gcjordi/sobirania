# Pilot privat de SobiranIA

GitHub (gcjordi/sobirania) és l'única font de veritat. Space previst: gcjordi/SobiranIA-PILOT, Docker, visibilitat privada, CPU Basic, sense GPU, emmagatzematge de pagament, secrets, captures o pesos. La versió es distribueix a partir d'un commit concret del repositori GitHub, no es modifica el codi directament al Space. El motor generatiu està desactivat i el detector estricte activat. No s'autoritza cap dada personal o sensible.

Proves abans d'obrir-lo: CI del nucli, contenidor real, estat del Space i CPU Basic, navegació real i consultes en català i altres llengües, simuladors, exportació i revisió de seguretat. L'iframe oficial és una excepció específica a CSP només amb l'identificador de pilot. L'acceptació local no substitueix la verificació del runtime allotjat. No canviar visibilitat fins a completar les comprovacions i acordar una obertura.

No s'ha configurat sincronització automàtica; una nova distribució ha de verificar la versió i copiar únicament fitxers públics del commit revisat. La llicència AGPL s'inclou. La dependència Lingua està fixada per versió, no hashes de roda; la base Python queda fixada pel digest de la prova real i cal mantenir-la actualitzada. No hi ha una auditoria de vulnerabilitats completa.

Consolidació: el candidat Trixie corregit disposa d'inventari i escaneig Trivy (49137907113), però la porta estricta no està superada. El [registre de risc residual](RISC_RESIDUAL.md) identifica les troballes i les condicions de distribució/reversió. La frase anterior sobre auditoria incompleta es refereix a l'estat inicial del pilot; no s'ha auditat el runtime allotjat. El Space continua en la versió 0.6.7 anterior.

El candidat 0.7.0-rc.1 incorpora un paquet verificable i protocol de distribució/reversió (DISTRIBUCIO.md). No s'ha autoritzat desplegar-lo al pilot.

## RC.3: runtime mínim

[Notes del candidat](RC_080_3.md). La variant multi-stage del laboratori 49155060062 ha superat Guardian 19/19 i Trivy (41 components, zero troballes). Pip només s'actualitza al builder; el runtime desinstal·la pip i retira ensurepip, copia Lingua verificat amb hashes i conserva metadades. Inventari via importlib.metadata, cobertura OS/Python sense exclusions. Resultats de la imatge reconstruïda del candidat pendents; no es modifica el llindar HIGH/CRITICAL ni s'accepta risc. La RC.2 privada continua allotjada i no s'autoritza cap actualització ni obertura automàtica del Space. Resten les portes humanes, jurídiques i operatives.

RC.5 proposa estendre l'excepció d'emmarcat a l'identificador exacte del segon Space; no canvia la política per defecte, ni permisos ni visibilitat. Vegeu [RC.5](RC_080_5.md).

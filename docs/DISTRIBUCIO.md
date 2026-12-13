# Distribució candidata verificable

Versions 0.7.0-rc.1 i 0.8.0-rc.1: candidates de desenvolupament, no releases estables ni aprovacions de desplegament públic. El pilot actual es manté en 0.6.7.

L'eina local lab/distribucio.py genera un ZIP de fitxers explícitament enumerats a partir d'un commit Git complet, sense llegir la còpia de treball. No inclou laboratoris, proves, repositori Git, captures, pesos, configuració privada ni credencials. Genera ORIGEN.json i MANIFEST.json (SHA-256 i mida de cada fitxer, inclòs ORIGEN però no el manifest mateix). La verificació torna a obtenir els bytes del commit font, comprova conjunt exacte de fitxers i rebutja extres, duplicats i tipus no ordinaris. No extreu fitxers del ZIP. Límit de 2 MiB per fitxer i 12 MiB totals. No sobreescriu el paquet. Dues construccions en el mateix entorn CI han de coincidir byte a byte; això no garanteix compressió idèntica amb altres versions de zlib.

Execució des d'una còpia Git que contingui el commit:
    python lab/distribucio.py crea COMMIT_COMPLET sobirania-candidat.zip
    python lab/distribucio.py verifica COMMIT_COMPLET sobirania-candidat.zip

El paquet és una còpia de distribució, no tot el repositori font. El codi complet, laboratoris i eines locals es mantenen a GitHub amb AGPL. L'empremta no és una signatura ni prova la identitat de l'autor. La reproducció del ZIP no garanteix reproducció binària del contenidor Docker, perquè els repositoris de paquets del sistema (APT o APK) poden variar.

## Protocol de desplegament

1. Identificar el commit candidat i verificar proves de nucli, navegador, Docker i Guardian del mateix commit. Obtenir resultat de l'auditoria, incloses troballes residuals. No confondre paquet verificat amb risc acceptat.
2. Revisar individualment les CVE i registrar decisió explícita sobre abast privat; la porta pública exigeix zero altes/crítiques en l'escaneig del candidat concret, sense exclusions. No canviar visibilitat.
3. Verificar el manifest i el HEAD esperat del Space privat. Distribuir només fitxers verificats, conservar els fitxers de configuració del proveïdor necessaris i documentar qualsevol excepció. No copiar credencials ni activar maquinari de pagament.
4. Verificar coherència de fitxers, runtime, i executar acceptació funcional autenticada del Space. RUNNING no és prova funcional.
5. Davant de fallada, revertir a la còpia anterior identificada: HF ce8a496628dbfdcb8a50f0225a2e3938517cdb1f, GitHub 059129a8d7fc815ca0b6e28b2ce36a9875491a67. La reconstrucció del contenidor pot variar; comprovar runtime i funcionalitat de nou.

El workflow genera un artefacte temporal de CI, no una release ni publicació de servei. El paquet porta explícitament risc_acceptat=false i autoritzacio_publica=false.

El paquet 0.8.0-rc.1 incorpora les eines experimentals locals d'interoperabilitat i la documentació dels laboratoris, però exclou el codi de transport de laboratori i les dades de confiança, claus i recepció. Utilitzeu l'eina d'empaquetatge del commit concret; la llista de fitxers evoluciona entre versions. Vegeu [notes RC](RC_080.md).

0.8.0-rc.2: migració Alpine i revalidació pendent. El ZIP de l'edició inclou l'expedient de decisió històric, el contrast editorial i les notes del candidat nou, per evitar referències documentals trencades. No es modifiquen els ZIP dels commits anteriors.

## RC.3: runtime mínim

[Notes del candidat](RC_080_3.md). La variant multi-stage del laboratori 49155060062 ha superat Guardian 19/19 i Trivy (41 components, zero troballes). Pip només s'actualitza al builder; el runtime desinstal·la pip i retira ensurepip, copia Lingua verificat amb hashes i conserva metadades. Inventari via importlib.metadata, cobertura OS/Python sense exclusions. Resultats de la imatge reconstruïda del candidat pendents; no es modifica el llindar HIGH/CRITICAL ni s'accepta risc. La RC.2 privada continua allotjada i no s'autoritza cap actualització ni obertura automàtica del Space. Resten les portes humanes, jurídiques i operatives.

## Preparació de la distribució posterior a RC.3

Verificació independent del ZIP original RC.3: 83 fitxers, 82 empremtes del manifest correctes, SHA-256 4cb41fc3e7c5807efd36711049cd2634d4dd82cca382ad230a445286b766d852. Set referències Markdown relatives apuntaven a documents exclosos; es corregeixen en main amb permalinks de GitHub i s'afegeix una comprovació de destinacions relatives simples a l'eina d'empaquetatge. No es modifica l'artefacte original ni el Space. La comprovació no acredita ancoratges, enllaços remots ni tota la sintaxi Markdown. Qualsevol paquet nou s'identificarà pel commit i la seva pròpia empremta; no és una release estable autoritzada.

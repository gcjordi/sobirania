# Expedient de decisió de desplegament — 0.8.0-rc.1

Data: 13/12/2026. Candidat immutable de referència: cb2a5d9988ef560a3308b1949895b18d4a50a999. Pilot actual: 0.6.7, HF ce8a496628dbfdcb8a50f0225a2e3938517cdb1f. Aquest document no autoritza una actualització ni accepta risc en nom de l'operador.

## Evidències disponibles

- 361 proves del nucli, 19 grups Guardian, Docker, Chromium, paquet verificat de 78 fitxers i laboratoris mTLS i multinode: set de vuit workflows del candidat superats. [Notes RC](RC_080.md).
- [Auditoria 49144397497](https://github.com/gcjordi/sobirania/actions/runs/49144397497): 43 troballes altes, 11 CVE diferents, zero crítiques; cap correcció indicada per Trivy. És una reconstrucció local, no una auditoria del Space.
- [Inventari 49145228988](https://github.com/gcjordi/sobirania/actions/runs/49145228988): mount/umount, homectl i systemd-homed no observats al PATH; nsenter, infocmp i perl presents. SQLite té FTS5 i SESSION.
- [Confinament 49146495455](https://github.com/gcjordi/sobirania/actions/runs/49146495455): 19/19 grups Guardian; 11 sondes explícites sys.audit denegades; zero denegacions durant la bateria, 715 mostres de mapes sense biblioteques objectiu observades. Commit del laboratori bc24d3ca2d7d2d99a6ef67c090d6607f0fe4874c. Els audit hooks no són una sandbox, no són al servidor distribuït i les sondes no són explotacions reals. Mostreig finit, no cobertura exhaustiva.

## Disposició individual del risc

Fonts: fitxes de Debian Security Tracker verificades de nou el 13/12/2026. Les onze continuen vulnerables a Trixie; el tracker marca no-dsa o postponed. No es modifica el recompte Trivy ni s'emet VEX.

| CVE | Condició general segons avís | Evidència local favorable | Incertesa i disposició |
|---|---|---|---|
| [2026-76642](https://security-tracker.debian.org/tracker/CVE-2026-76642) | Operacions de muntatge privilegiat | mount retirat; no root, capabilities retirades al lab | Altres consumidors possibles; oberta |
| [2026-78408](https://security-tracker.debian.org/tracker/CVE-2026-78408) | nsenter privilegiat | Perfil provat sense execució de processos; confinament local | Binari present, host no verificat; oberta |
| [2026-78409](https://security-tracker.debian.org/tracker/CVE-2026-78409) | Muntatge autoritzat localment | mount retirat; confinament local | Biblioteques restants; oberta |
| [2026-78410](https://security-tracker.debian.org/tracker/CVE-2026-78410) | Muntatge bind privilegiat | mount retirat; confinament local | Biblioteques restants; oberta |
| [2026-54369](https://security-tracker.debian.org/tracker/CVE-2026-54369) | Operacions ACL per un consumidor privilegiat | No root; libacl no observada a les mostres | Consumidors indirectes i entorn host; oberta |
| [2025-69720](https://security-tracker.debian.org/tracker/CVE-2025-69720) | Processament de dades amb infocmp | Perfil provat sense subprocessos | Binari present; oberta |
| [2026-119373](https://security-tracker.debian.org/tracker/CVE-2026-119373) | Operacions FTS5 | Sense SQL a l'API; SQLite no observat als mapes; restricció compatible | FTS5 present, ús natiu o futur; oberta |
| [2026-119374](https://security-tracker.debian.org/tracker/CVE-2026-119374) | Processament d'un índex FTS5 malmès | No s'accepten bases SQLite via HTTP; mostres sense SQLite | FTS5 present; oberta |
| [2026-119379](https://security-tracker.debian.org/tracker/CVE-2026-119379) | Aplicació de changesets SQLite | Cap ruta d'aplicació de changesets; mostres sense SQLite | SESSION present; oberta |
| [2026-16742](https://security-tracker.debian.org/tracker/CVE-2026-16742) | Servei systemd-homed i usuari gestionat | No observat al PATH; servidor Python, no systemd com a procés d'aplicació | Configuració efectiva del host desconeguda; oberta |
| [2026-9538](https://security-tracker.debian.org/tracker/CVE-2026-9538) | Processament de tar amb Archive::Tar | No s'accepten arxius tar a l'API; perfil provat sense subprocessos | Perl present; presència del mòdul no establerta; oberta |

La reducció de superfície és favorable només sota els controls realment verificats. No es dedueix que cap CVE sigui no aplicable. La prioritat del fabricant i la severitat de l'escàner són dimensions diferents.

## Decisió proposada (no aprovada)

A. Mantenir el pilot privat actual mentre es completen revisió editorial, accessibilitat i verificació operativa. És la recomanació actual; no implica que 0.6.7 sigui més segur. La versió candidata té correccions observades que no són al pilot anterior. No ampliar accés al pilot existent.

B. Preparar una substitució privada controlada del pilot per la RC. Requereix autorització explícita de l'operador limitada al commit, ús privat, persones autoritzades, dades sintètiques, CPU Basic i sense augment d'exposició. La decisió sobre les 43 troballes ha de ser expressa, revocable i amb revisió com a màxim set dies després d'una eventual autorització; abans si hi ha correccions, canvis de dependències o incidents. El termini és una proposta, no un consentiment. El paquet i la porta pública conserven risc_acceptat=false i autoritzacio_publica=false. No alterar la política de zero HIGH/CRITICAL de la CI.

C. Obertura pública: no recomanada ni autoritzada. La porta de dependències és vermella i resten les portes editorial, humana, d'allotjament i privacitat. No es trasllada l'acceptació privada a l'abast públic.

## Condicions per a B

1. Confirmar commit, manifest, paquet i evidència de CI. Documentar una nova reconstrucció amb inventari i auditoria si canvien dependències. Comparar fitxers contra origen i conservar el commit anterior.
2. Verificar Space privat, llista d'accés i configuració efectiva de xarxa, privilegis, proxy i dades; si un control obligatori no és verificable, registrar-lo com a desconegut, no com a superat. Els controls locals no són garanties del proveïdor.
3. Fer l'acceptació autenticada amb dades sintètiques: portada en català i versió correcta, estat Guardian i motor generatiu desactivat, consulta de guia, consulta d'agent, simulador fiscal, exportació i verificació d'un expedient, secció de privacitat i errors esperats. Comprovar que no es fa cap connexió externa automàtica des del navegador. La ruta de contracte ha de declarar 28 operacions. No provar càrrega ni explotacions contra el Space.
4. Si el resultat és incorrecte, interrompre l'acceptació i revertir a la còpia privada anterior d'acord amb DISTRIBUCIO.md. Verificar de nou després de la reversió. Si no es pot confirmar el control d'accés, aturar l'exposició en lloc de reobrir-la.
5. Conservar acta amb evidències, data, operador, abast, resultat i controls desconeguts. No publicar captures sensibles, cookies, tokens o claus.

## Bloquejos operatius

El connector de GitHub confirma permís d'administració al repositori però no exposa l'estat ni l'acció d'habilitar la notificació privada de vulnerabilitats. La configuració de la pestanya Seguretat resta pendent de verificació. L'accés al navegador autenticat ha fallat perquè la sessió no disposa del context del navegador connectat. No s'ha verificat funcionalment el Space ni els seus controls efectius. No s'ha fet cap petició al Space ni alterat la visibilitat per evitar aquest bloqueig.

## Estat

Decisió de l'operador: pendent. Acceptació de risc: no. Actualització del pilot: no autoritzada. Obertura pública: no autoritzada. Prioritat següent: revisió editorial de les 16 fitxes i 19 preguntes i preparació de l'acceptació humana, sense noves funcionalitats ni una nova versió per defecte.

# Registre de risc residual — candidat documental

Referència: auditoria Trivy del 2026-12-13T17:03:51.851559+00:00; [execució 49137907113](https://github.com/gcjordi/sobirania/actions/runs/49137907113), commit a10330e8507cb22a7b9cb8dc757a97f7ba790b9e. 43 troballes altes, 11 CVE diferents, zero crítiques; cap versió corregida indicada per l'escàner. Són resultats observats en una reconstrucció, no una confirmació independent de l'avís del fabricant ni del runtime de Hugging Face. El fitxer [risc_residual.json](https://github.com/gcjordi/sobirania/blob/baf5677fbf7b7df84d45fa28bfda2d9e112eac20/lab/risc_residual.json) preserva les 43 entrades amb versions i objectius.

| Identificador observat | Paquets afectats segons Trivy | Troballes | Disposició |
|---|---|---:|---|
| CVE-2026-76642 | bsdutils, libblkid1, liblastlog2-2, libmount1, libsmartcols1, libuuid1, login, util-linux | 8 | Pendent de contrast i aplicabilitat |
| CVE-2026-78408 | bsdutils, libblkid1, liblastlog2-2, libmount1, libsmartcols1, libuuid1, login, util-linux | 8 | Pendent de contrast i aplicabilitat |
| CVE-2026-78409 | bsdutils, libblkid1, liblastlog2-2, libmount1, libsmartcols1, libuuid1, login, util-linux | 8 | Pendent de contrast i aplicabilitat |
| CVE-2026-78410 | bsdutils, libblkid1, liblastlog2-2, libmount1, libsmartcols1, libuuid1, login, util-linux | 8 | Pendent de contrast i aplicabilitat |
| CVE-2026-54369 | libacl1 | 1 | Pendent de contrast i aplicabilitat |
| CVE-2025-69720 | libncursesw6, libtinfo6, ncurses-base, ncurses-bin | 4 | Pendent de contrast i aplicabilitat |
| CVE-2026-119373 | libsqlite3-0 | 1 | Pendent de contrast i aplicabilitat |
| CVE-2026-119374 | libsqlite3-0 | 1 | Pendent de contrast i aplicabilitat |
| CVE-2026-119379 | libsqlite3-0 | 1 | Pendent de contrast i aplicabilitat |
| CVE-2026-16742 | libsystemd0, libudev1 | 2 | Pendent de contrast i aplicabilitat |
| CVE-2026-9538 | perl-base | 1 | Pendent de contrast i aplicabilitat |

## Tractament

Per cada CVE cal contrastar l'avís oficial, l'abast de versions, la disponibilitat de fix, les condicions d'explotació i l'exposició del perfil documental. Registrar la font i la data, el control aplicable, la prova, la decisió de l'operador i la data de revisió. No s'ha fet aquest contrast individual en aquesta fase. L'absència d'una biblioteca al mapa de memòria després d'una bateria no demostra que sigui inabastable. Les proves de confinament locals 49137389066 són evidència de defensa en profunditat, no una excepció de CVE. No hi ha cap exclusió, VEX de no afectació ni acceptació de risc.

L'auditoria genera ara comparacio-risc.json amb troballes afegides, no observades com a altes/crítiques, canvis de versió/severitat i correccions indicades. Una desaparició no es denomina correcció fins a verificar-ne la causa. Si canvia l'objectiu escanejat, la comparació pot presentar entrades noves i absents sense un canvi real de CVE. La porta de zero altes/crítiques continua estricta i no s'autoritza cap llançament públic. El registre és una referència històrica, no un estat actualitzat automàticament ni un calendari de revisió.

## Distribució privada i reversió

Pilot anterior: HF ce8a496628dbfdcb8a50f0225a2e3938517cdb1f, font GitHub 059129a8d7fc815ca0b6e28b2ce36a9875491a67. Mantenir privat i CPU Basic; no publicar secrets ni captures. El candidat corregit té menys troballes observades, però no s'ha acceptat la porta de dependències. Abans d'actualitzar el pilot cal un commit candidat identificat, proves funcionals i de seguretat del candidat, decisió explícita sobre el risc residual per a l'abast privat, manifest de fitxers i comprovació funcional allotjada. Conservar el commit anterior per revertir; verificar el HEAD esperat abans de qualsevol escriptura. Un estat RUNNING no acredita acceptació funcional. No s'adopta una data de llançament ni s'obre el servei automàticament.

Cinquena auditoria 49139388190: cap afegida, cap absent, cap canvi, cap correcció indicada; 43 altes i 11 CVE diferents. Comparador i nucli 49139388090 superats. No s'accepta el risc. Candidat 0.7.0-rc.1 en validació.

## Contrast oficial — 13/12/2026, candidat 0.8.0-rc.1

Font: Debian Security Tracker, consultat el 13/12/2026; totes onze entrades indiquen Trixie vulnerable. La versió a la taula és la publicada pel tracker, no necessàriament el binari instal·lat (per exemple libacl1 2.3.2-2+b1). Les correccions d'unstable no són una recomanació d'instal·lar paquets sid en stable. Les notes no-dsa/postponed no són una exempció de risc ni una afirmació de no afectació.

| CVE i font oficial | Paquet font | Trixie | Nota Trixie | Correcció indicada a unstable | Hipòtesi d'aplicabilitat a contrastar |
|---|---|---|---|---|---|
| [CVE-2026-76642](https://security-tracker.debian.org/tracker/CVE-2026-76642) | util-linux | 2.41.5-0+deb13u1 | no-dsa | 2.42.3-1 | Operacions privilegiades de muntatge i hooks; mount retirat en candidat; revisar executables i biblioteques restants. |
| [CVE-2026-78408](https://security-tracker.debian.org/tracker/CVE-2026-78408) | util-linux | 2.41.5-0+deb13u1 | no-dsa | 2.42.4-1 | Ús privilegiat de nsenter amb cgroups; revisar presència del binari i controls de privilegis. |
| [CVE-2026-78409](https://security-tracker.debian.org/tracker/CVE-2026-78409) | util-linux | 2.41.5-0+deb13u1 | no-dsa | 2.42.3-1 | Muntatge autoritzat via fstab; revisar absència de mount i superfície restant. |
| [CVE-2026-78410](https://security-tracker.debian.org/tracker/CVE-2026-78410) | util-linux | 2.41.5-0+deb13u1 | no-dsa | 2.42.3-1 | Muntatge bind privilegiat; revisar absència de mount i superfície restant. |
| [CVE-2026-54369](https://security-tracker.debian.org/tracker/CVE-2026-54369) | acl | 2.3.2-2 | no-dsa | 2.4.0-1 | Operacions ACL privilegiades sobre camins manipulables; revisar consumidors de libacl. Debian preveu actualització de versió, no un backport individual. |
| [CVE-2025-69720](https://security-tracker.debian.org/tracker/CVE-2025-69720) | ncurses | 6.5+20250216-2 | no-dsa | 6.6+20251231-1 | Eina CLI infocmp; verificar inventari i si el perfil HTTP la invoca. |
| [CVE-2026-119373](https://security-tracker.debian.org/tracker/CVE-2026-119373) | sqlite3 | 3.46.1-7+deb13u2 | no-dsa | 3.54.1-1 | Índex FTS5; verificar importació del mòdul SQLite al servidor i opcions de compilació. |
| [CVE-2026-119374](https://security-tracker.debian.org/tracker/CVE-2026-119374) | sqlite3 | 3.46.1-7+deb13u2 | no-dsa | 3.54.1-1 | Tractament d'índex FTS5 malmès; revisar si hi ha acceptació de bases SQLite al perfil HTTP. |
| [CVE-2026-119379](https://security-tracker.debian.org/tracker/CVE-2026-119379) | sqlite3 | 3.46.1-7+deb13u2 | no-dsa | 3.54.1-1 | Extensió session i aplicació de changesets; verificar opcions de compilació i rutes. |
| [CVE-2026-16742](https://security-tracker.debian.org/tracker/CVE-2026-16742) | systemd | 257.13-1~deb13u1 | no-dsa | 261.2-1 | Servei systemd-homed i usuari local gestionat; verificar presència del servei, no confondre amb biblioteques. |
| [CVE-2026-9538](https://security-tracker.debian.org/tracker/CVE-2026-9538) | perl | 5.40.1-6+deb13u1 | postponed | 5.42.3-1 | Mòdul Perl Archive::Tar i arxius no fiables; verificar presència del mòdul i invocacions. Debian difereix fins a estabilitzar regressions upstream. |

Auditoria exacta RC: [49144397497](https://github.com/gcjordi/sobirania/actions/runs/49144397497), commit cb2a5d9988ef560a3308b1949895b18d4a50a999, 2026-12-13T18:04:52.233447+00:00. 192 troballes (0 crítiques, 43 altes, 63 mitjanes, 70 baixes, 16 desconegudes); 89 components SBOM, 86 paquets OS. Comparador: 0 altes noves, 0 absents, 0 canvis, 0 correccions indicades. [Artefacte](https://github.com/gcjordi/sobirania/actions/runs/49144397497/artifacts/16688028817). Contrast de font complet, aplicabilitat encara pendent. No es declara cap CVE no afectant ni s'accepta risc. El laboratori d'inventari afegeix evidència de presència de components, sense executar explotacions. Reavaluar si canvia la imatge, la base de dades o les fonts oficials.

## Evidència d'inventari 49145228988

Execució superada, nucli 49145229025 superat. [Artefacte](https://github.com/gcjordi/sobirania/actions/runs/49145228988/artifacts/16689121959). No s'observen mount/umount, homectl o systemd-homed en PATH; nsenter, infocmp i perl sí. SQLite 3.46.1 té ENABLE_FTS5 i ENABLE_SESSION, entre altres; sqlite3, _sqlite3 i tarfile no importats inicialment pel servidor. La sonda no inventaria tot el sistema de fitxers i no acredita absència de codi. La segona prova executa Guardian en un procés separat amb audit hooks Python que deneguen execució de processos, connexions sortints, importació de SQLite/tarfile i connexió SQLite, i mostreig de mapes de memòria. És una prova de compatibilitat amb restriccions, no un sandbox ni un control desplegat. No s'elimina cap paquet essencial, no es canvia la porta. Les correccions d'unstable de la taula anterior són referències de correcció, no necessàriament la versió actual de sid; no es barregen repositoris. Les onze fitxes del tracker s'han tornat a consultar el 13/12/2026. No s'accepta risc.

Confinament 49146495455 i nucli 49146495428 superats: 19/19 grups Guardian, 11/11 sondes sintètiques sys.audit, zero denegacions durant la bateria i 715 mostres sense biblioteques objectiu observades. [Artefacte](https://github.com/gcjordi/sobirania/actions/runs/49146495455/artifacts/16690046771). No és una sandbox ni un control desplegat. [Expedient de decisió](DECISIO_RC_080.md): disposició individual oberta de les onze CVE, condicions d'una eventual actualització privada i bloquejos operatius. No es modifica la porta ni s'accepta risc.

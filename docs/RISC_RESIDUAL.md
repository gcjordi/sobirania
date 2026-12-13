# Registre de risc residual — candidat documental

Referència: auditoria Trivy del 2026-12-13T17:03:51.851559+00:00; [execució 49137907113](https://github.com/gcjordi/sobirania/actions/runs/49137907113), commit a10330e8507cb22a7b9cb8dc757a97f7ba790b9e. 43 troballes altes, 11 CVE diferents, zero crítiques; cap versió corregida indicada per l'escàner. Són resultats observats en una reconstrucció, no una confirmació independent de l'avís del fabricant ni del runtime de Hugging Face. El fitxer [risc_residual.json](../lab/risc_residual.json) preserva les 43 entrades amb versions i objectius.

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

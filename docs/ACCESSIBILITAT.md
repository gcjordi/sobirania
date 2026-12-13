# Accessibilitat del candidat

Primera intervenció de consolidació: enllaç de salt al contingut principal, índex de dotze seccions amb destinacions accessibles per teclat, focus visible, noms accessibles de regions de desplaçament i taules, capçaleres de fila i columna, avís de nova pestanya als enllaços externs, ajust de separació i amplades. No es canvien càlculs, corpus ni contractes HTTP. El pilot privat no es modifica.

Les proves Chromium existents de 1440 i 390 píxels incorporen comprovacions de focus amb Tab/Enter, destinacions, noms i semàntica de les taules generades, etiquetes de controls visibles i focus de taula. Es manté la comprovació de desbordament horitzontal, l'absència d'errors JS i la prohibició de peticions externes en els fluxos provats.

Aquesta és una revisió parcial automatitzada, no una auditoria WCAG ni una declaració de conformitat. Resten pendents la revisió amb lector de pantalla, contrast de tots els estats i continguts, zoom/reflow, navegació manual completa per teclat i validació humana amb persones usuàries. No s'incorporen llibreries externes ni serveis nous.

Regressió 49138366026: les proves van arribar a la comprovació de focus de taula a 1440 px, però el contorn calculat era none. Es corregeix amb :focus explícit i contorn de 3 px; no es relaxa l'assert original i s'afegeix el gruix mínim. L'índex incorpora una tretzena secció, privacitat. Nova validació pendent.

Correcció validada: Chromium 49138747911 superat a 1440 i 390 px, incloent focus i comprovacions de privacitat. Nucli 49138748874 superat. L'acceptació continua parcial, sense conformitat WCAG acreditada.

## RC.2 — consolidació

Chromium [49150922755](https://github.com/gcjordi/sobirania/actions/runs/49150922755) superat a 1440 i 390 px sobre el candidat 074d5d3573f2ca6f475a49a70ac0083a447309ba. La captura de l'operador acredita ús real de la consulta documental en una tauleta, però no una auditoria humana d'accessibilitat. Es prepara una execució addicional de la mateixa bateria completa a 320 píxels CSS, amb font fixada al commit candidat, incloent desbordament horitzontal de pàgina, taules desplaçables i navegació. No és una prova de zoom real, de lector de pantalla ni una declaració de conformitat WCAG. Resultat pendent.

Resultat [49152810129](https://github.com/gcjordi/sobirania/actions/runs/49152810129): bateria completa a 320 píxels CSS, font RC.2 fixada, navegació, català/anglès, agents, coordinador, cinc simuladors i quatre exportacions, sense errors JS, desbordament horitzontal de pàgina ni peticions externes en els fluxos provats. Nucli 49152810159 superat. L'acceptació humana completa i la conformitat WCAG resten pendents.

## RC.3 — acceptació del paquet real

Es prepara una única prova de tancament sobre el ZIP original de la RC.3, commit be64fe3bfd99358646d98d03a4845191155b8f28, SHA-256 4cb41fc3e7c5807efd36711049cd2634d4dd82cca382ad230a445286b766d852. Verifica el paquet abans d'extreure només els fitxers enumerats, construeix el contenidor des d'aquesta distribució sense laboratori ni .git i executa la bateria E2E a 320 píxels CSS amb el mateix script de prova del commit font. Resultat pendent. No modifica cap fitxer operatiu ni el Space. No és acceptació allotjada ni auditoria humana WCAG.

Resultat [49160296415](https://github.com/gcjordi/sobirania/actions/runs/49160296415): success. ZIP original 83 fitxers, SHA-256 4cb41fc3e7c5807efd36711049cd2634d4dd82cca382ad230a445286b766d852 verificat; contenidor construït només des del paquet. Chromium 320 px: navegació, català/anglès, agents, coordinador, 5 simuladors i 4 exportacions, cap error JS o petició externa en els fluxos provats. [Artefacte](https://github.com/gcjordi/sobirania/actions/runs/49160296415/artifacts/16695229549), SHA-256 exterior eae3ec7aa7efc6a65440e972a70f4320d2ae500264055237b29876621cf43eef. Nucli 49160296562 superat. No és acceptació humana completa ni auditoria WCAG.

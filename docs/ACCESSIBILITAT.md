# Accessibilitat del candidat

Primera intervenció de consolidació: enllaç de salt al contingut principal, índex de dotze seccions amb destinacions accessibles per teclat, focus visible, noms accessibles de regions de desplaçament i taules, capçaleres de fila i columna, avís de nova pestanya als enllaços externs, ajust de separació i amplades. No es canvien càlculs, corpus ni contractes HTTP. El pilot privat no es modifica.

Les proves Chromium existents de 1440 i 390 píxels incorporen comprovacions de focus amb Tab/Enter, destinacions, noms i semàntica de les taules generades, etiquetes de controls visibles i focus de taula. Es manté la comprovació de desbordament horitzontal, l'absència d'errors JS i la prohibició de peticions externes en els fluxos provats.

Aquesta és una revisió parcial automatitzada, no una auditoria WCAG ni una declaració de conformitat. Resten pendents la revisió amb lector de pantalla, contrast de tots els estats i continguts, zoom/reflow, navegació manual completa per teclat i validació humana amb persones usuàries. No s'incorporen llibreries externes ni serveis nous.

Regressió 49138366026: les proves van arribar a la comprovació de focus de taula a 1440 px, però el contorn calculat era none. Es corregeix amb :focus explícit i contorn de 3 px; no es relaxa l'assert original i s'afegeix el gruix mínim. L'índex incorpora una tretzena secció, privacitat. Nova validació pendent.

Correcció validada: Chromium 49138747911 superat a 1440 i 390 px, incloent focus i comprovacions de privacitat. Nucli 49138748874 superat. L'acceptació continua parcial, sense conformitat WCAG acreditada.

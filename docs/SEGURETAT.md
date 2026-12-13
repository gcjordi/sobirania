# Seguretat i límits

Aquesta versió és un prototip local, no un servei institucional. Per defecte escolta només a l'adreça de bucle local. No desa consultes; els proveïdors d'allotjament o servidors intermedis poden tenir els seus propis registres.

Controls actuals: llista tancada de rutes i mòduls, límit de cos JSON, validació numèrica, cap execució de consultes, cap HTML generat a partir de text d'usuari, cap recurs web extern carregat automàticament, cap dependència Python externa.

Pendents abans d'un pilot públic: servidor de producció amb límits de concurrència i temps d'espera, limitació de peticions, TLS, revisió de capçaleres compatible amb l'allotjament, proves de càrrega i auditoria de dependències i desplegament. No utilitzar dades personals, credencials o informació classificada. No hi ha garantia de disponibilitat ni de qualitat de la informació. Els enllaços externs es mostren com a referències, no com a proves d'una consulta en directe.

El futur motor generatiu haurà de tractar qualsevol document recuperat com a dada no fiable, separar instruccions de contingut, evitar eines amb permisos d'escriptura i validar les respostes. Els mecanismes de seguretat cognitiva no es consideren integrats en aquesta versió.

## Actualització v0.2.0

Adaptador generatiu opcional desactivat per defecte; vegeu MOTOR_GENERATIU.md. Els controls no substitueixen una auditoria adversària amb pesos reals. El mode documental no valida encara la llengua de les consultes.

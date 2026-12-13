# Cobertura explícita v0.6.1

Nou contracte de resposta acotada: nou preguntes editorials seleccionables sobre les sis fitxes existents. No s'han afegit nous fets jurídics ni verificat de nou la vigència. Cada pregunta està vinculada a un identificador de fitxa, l'empremta SHA-256 observada en la validació E5 i frases completes literals del resum, no del text legal. La pertinença de la pregunta i les frases és una decisió editorial del desenvolupador, no una prova automàtica d'implicació ni revisió jurídica independent.

GET /api/coneixement/guia enumera les preguntes i àmbits. POST /api/coneixement/guia/respon accepta exclusivament id. Identificadors desconeguts: abstenció sense resposta. No accepta text lliure ni inferència d'intencions. La validació rebutja fitxes modificades, fragments inventats o parcials, duplicacions i reordenacions. L'empremta obliga a revisar les vinculacions quan canvia la fitxa, no acredita autenticitat per si sola. Es mostren la font, article, data i manca de certificació de vigència. El cercador anterior continua sent un directori de resums relacionats; la guia no converteix els seus resultats en respostes automàtiques.

La prova de navegador comprova la selecció i la presentació del fragment. Els motors E5, híbrid i generatiu continuen fora del pilot. No es considera resolt el problema general d'answerability. Cal ampliar cobertura, revisió editorial independent i avaluació reservada abans d'un encaminament semàntic automàtic a aquestes preguntes. El pilot actual segueix v0.6.0 fins a validar aquesta revisió.

## Ampliació v0.6.2

Sis noves preguntes editorials i sis resums documentals vinculats amb SHA-256, preservant intactes les nou preguntes anteriors. Es manté el contracte tancat d'identificadors i fragments. El selector web queda limitat a l'amplada disponible; la prova Chromium conserva el criteri original de desbordament i hi afegeix comprovació del selector i una nova pregunta. No s'ha rebaixat cap criteri de validació.

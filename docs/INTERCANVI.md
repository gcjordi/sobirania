# Intercanvi documental — format experimental sobirania-corpus-1

Versió 0.8.0-dev.3. Primer pas cap a interoperabilitat entre instàncies, fora de línia. No és una federació desplegada. L'eina exporta només l'edició local registrada: les fitxes revisades i les preguntes de cobertura amb els seus fragments i manifest. No exporta consultes, expedients d'usuaris, captures en quarantena, credencials ni pesos. No té accés de xarxa ni rutes HTTP d'importació.

El JSON porta format, esquema, idioma declarat, versió declarada del programa, manifest del corpus, fitxes i preguntes ordenades, i sha256_paquet. L'empremta és SHA-256 de la representació canònica de l'objecte sense aquest camp, segons registre.digest. El manifest vincula els identificadors i empremtes individuals; la guia vincula cada pregunta amb una fitxa i fragments literals del resum. Es reutilitzen els validadors locals i es rebutgen camps inesperats, duplicats, tipus no admesos, caràcters de control i formats incompatibles. Límit de 512 KiB, 40.000 nodes i 12 nivells. L'idioma és metadada declarada, no una verificació lingüística independent del text rebut.

```sh
python -m sobirania.intercanvi exporta corpus.json
python -m sobirania.intercanvi verifica corpus.json
```

L'exportació no sobreescriu fitxers. La verificació no extreu ni escriu contingut i compara el manifest amb l'edició local. Els estats són coincident, conflicte_mateixa_edicio, edicio_declarada_superior i edicio_declarada_inferior. Inclou les altes, baixes i modificacions per identificador. Una edició superior declarada no té prioritat automàtica. El codi de sortida 0 indica verificació interna correcta, no acceptació de contingut; cal consultar estat i avisos. El codi 1 indica rebuig o error.

Un emissor pot recalcular totes les empremtes després d'una alteració coherent. El format no autentica origen, no certifica drets, autoria o vigència, no prova que la informació sigui veraç i no acredita que el node remot sigui fiable. Cap paquet rebut es converteix en corpus operatiu. Tot canvi requereix revisió editorial independent i incorporació explícita a Git. La futura federació haurà d'abordar identitats, signatures, confiança, revocació, transport autenticat i conflictes, sense incorporar claus de tercers per defecte.

[Identitat criptogràfica experimental](IDENTITAT.md): signatura separada Ed25519. No canvia el format del corpus ni activa importació automàtica.

# Identitat criptogràfica experimental

0.8.0-dev.4. Eina CLI local Linux amb /usr/bin/openssl (Ed25519). No s'implementen primitives criptogràfiques pròpies, no s'afegeixen dependències Python ni rutes HTTP. OpenSSL ja és present al candidat Docker; l'entorn local requereix un executable compatible. Cap clau de producció es genera en CI; només claus efímeres dins de directoris temporals.

```sh
python -m sobirania.identitat genera /ruta/privada/identitat-nova
python -m sobirania.identitat signa corpus.json /ruta/privada/identitat-nova/privada.pem signatura.json
python -m sobirania.identitat verifica corpus.json signatura.json /ruta/confiada/publica.der
```

El directori nou és 0700; la clau privada PEM és 0600, sense xifratge al disc. No es sobreescriuen fitxers. Cal mantenir claus fora del repositori i de contextos Docker, sota control de l'operador. No és un gestor de claus, HSM, còpia de seguretat, recuperació o protecció contra un procés local compromès. Una generació fallida pot deixar un directori parcial que cal revisar abans de repetir. La clau pública és DER SubjectPublicKeyInfo Ed25519 de 44 bytes. L'identificador és SHA-256 dels bytes DER.

Signatura separada JSON: format sobirania-signatura-1, algorisme Ed25519, id_clau, sha256_paquet, signatura hexadecimal de 64 bytes. Es signa el prefix de domini SobiranIA/corpus/Ed25519/v1 seguit d'un byte zero i el JSON ASCII canònic de les quatre metadades sense signatura. El paquet complet es valida abans de signar i verificar. El verificador requereix una clau pública aportada separadament; no accepta claus incloses dins del paquet o la signatura. La clau s'ha de contrastar per un canal independent. La verificació no declara confiança de l'operador ni identitat institucional. No hi ha registre de confiança, revocació, timestamps verificats ni defensa contra la repetició de paquets vàlids. Cap importació, publicació o connexió de xarxa.

S'utilitza OpenSSL amb arguments fixos, sense shell, configuració heretada ni entrada interactiva, límits de lectura i timeout. Els fitxers de clau privada han de ser ordinaris, propietat de l'usuari i sense permisos de grup o altres. Les còpies temporals s'eliminen en acabar, sense garantia d'esborrament físic. Linux/POSIX és l'abast validat inicial; no es declara compatibilitat Windows. Una signatura no acredita veracitat, vigència ni drets. No és encara una federació operativa.

## Evolució 0.8.0-dev.5

[Registre local de confiança i revocació](CONFIANCA.md). La verificació original de signatura conserva el seu significat; la nova eina afegeix autorització explícita local i marques de revocació, sense confiança transitiva ni importació.

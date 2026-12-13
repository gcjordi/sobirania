# Laboratori demogràfic v0.4.2

Model agregat fictici amb quatre grups (0–14, 15–64, 65–79 i 80+), dues trajectòries i horitzó d'1 a 30 anys. No és una projecció oficial, ni una simulació per edat simple o sexe.

## Mètode demografia-grups-1

En cada pas anual: (1) calcular naixements amb taxa bruta per mil sobre població inicial; (2) restar defuncions per mil de cada grup inicial; (3) transferir simultàniament 1/15, 1/50 i 1/15 dels supervivents dels grups tancats al grup següent; el grup 80+ és obert; (4) afegir naixements al primer grup; (5) aplicar migració neta anual signada per grup. Arrodoniment a persones amb Decimal i ROUND_HALF_UP. Si la migració deixa un grup negatiu, es rebutja l'escenari sencer; no es retallen fluxos silenciosament. Identitat de població: total final = total inicial + naixements − defuncions + migració neta. Les transferències internes no modifiquen el total.

Dependència jove = 0–14 / 15–64 × 100; gran = 65+ / 15–64 × 100; total = (0–14 + 65+) / 15–64 × 100. No equival a dependència laboral, jubilació o demanda efectiva de serveis. Denominador zero: null. Percentatge 65+ i 80+ respecte del total, null si total zero. Any zero sense fluxos inventats.

L'envelliment assumeix distribució uniforme dins dels grups a cada pas, no cohort-component per edat simple. Les taxes es mantenen constants; no hi ha fecunditat específica, mortalitat de nadons nascuts durant l'any, sexe, mortalitat per edat simple ni model causal de migració. No s'infereixen necessitats sanitàries, educatives o prestacions. Cal calibrar amb dades oficials abans de qualsevol ús analític real.

## API i reproducció

GET /api/laboratori/demografia/exemple; POST /api/laboratori/demografia/simula. El resultat retorna trajectòries, fluxos, grups, ràtios, diferències B−A, hipòtesis normalitzades, petició numèrica reproduïble i empremta SHA-256 del mètode i les hipòtesis. No és una signatura. La web mostra comparacions i exporta JSON. No utilitza dades externes ni el LLM. Els simuladors previs romanen compatibles. Validació visual en navegador pendent.

# Laboratori fiscal v0.4.1

Model comptable fictici, independent de l'anterior. Cap dada oficial ni previsió. Dues trajectòries de 1–15 anys amb punt de partida comú. L'any zero indica nivells i existències; els fluxos no introduïts són nuls (JSON null).

## Equacions

Imports en M€. PIB i despesa primària reals en euros de l'any zero. A cada any:
- Índex de preus = índex anterior × (1 + inflació/100).
- PIB real i despesa primària real creixen segons taxes exògenes; nominals = reals × índex (base 1).
- Ingressos = PIB nominal × proporció d'ingressos. Interessos = deute a l'inici de l'any × tipus anual.
- Saldo primari = ingressos − despesa primària; saldo total = primari − interessos.
- Dèficit: primer es consumeixen reserves disponibles, després s'emet deute per la resta.
- Superàvit: primer s'amortitza deute, després es doten reserves. Cap existència negativa.
- Identitat: canvi de deute menys reserves = −saldo total. El deute/PIB es calcula sobre PIB nominal.

Aritmètica Decimal, precisió 40, arrodoniment a dos decimals dels fluxos i nivells monetaris; índex de preus intern sense arrodoniment anual. No confondre IPC i deflactor del PIB: aquí s'assumeix un únic factor de preus com a simplificació, no una equivalència estadística real. Les reserves no rendeixen interessos. No hi ha venciments, refinançament, valoració d'actius, ajustos estoc-flux, comportament econòmic, multiplicadors ni inferència de solvència. No es recomana cap política.

## Sensibilitat

Per cada escenari, es repeteix el càlcul amb cadascun dels cinc paràmetres augmentat o reduït un punt percentual, mantenint la resta constant. Fins a 20 trajectòries alternatives en total; variants fora de rang no s'executen i s'etiqueten. Diferències finals respecte del cas central, no probabilitats, intervals de confiança ni efectes causals. En ràtios la diferència és en punts percentuals.

## API i reproducció

GET /api/laboratori/fiscal/exemple proporciona la petició fictícia. POST /api/laboratori/fiscal/simula retorna els escenaris, sensibilitat, limitacions i peticio_reproduible (esquema numèric directament reutilitzable). El SHA-256 identifica mètode i hipòtesis normalitzades, no signa ni acredita l'origen. La web mostra comparació, trajectòria de deute/PIB i sensibilitat; exportació JSON. El simulador anterior manté l'API i el mètode originals. Pendent validació visual en navegador i calibració amb fonts oficials.

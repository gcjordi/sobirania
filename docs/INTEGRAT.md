# Laboratori integrat v0.4.3

Model integrat unidireccional: demografia → costos hipotètics de serveis → despesa primària → saldo, deute i reserves. Dos escenaris amb horitzó comú d'1–15 anys. Reutilitza demografia-grups-1 i les equacions de fiscal-real-1 sense modificar-ne el contracte ni els resultats independents. No integra el comparador pressupostari plurianual com a tercer motor independent; hi comparteix les convencions decimals i de comparació.

## Costos i prevenció de doble comptabilitat

Els costos reals (euros de l'any zero) són anuals, constants i comuns als dos escenaris. Salut: suma de població per grup × cost per persona del grup; educació: població 0–14 × cost per persona; protecció social: població 65+ × cost per persona. Es divideix per un milió per obtenir M€. Són proxies comptables, no estimacions de demanda efectiva, elegibilitat o cobertura. No equivalen a nombre d'estudiants o pensionistes. Les poblacions de final d'any aproximen l'exposició anual. Cada categoria s'arrodoneix a dos decimals abans de sumar.

Altres despeses inicials = despesa primària inicial − suma de costos inicials de serveis. Si és negativa, es rebutja la petició. Les altres despeses evolucionen segons la taxa real de despesa del formulari fiscal. La despesa primària real de cada any és la suma de les tres categories i altres despeses; s'introdueix al motor fiscal en substitució de la trajectòria exògena de despesa anterior, mai com un suplement. El mateix índex de preus simplificat converteix la despesa real total a nominal. Amb costos unitaris zero es recupera exactament el model fiscal original.

El PIB real continua creixent a una taxa exògena: no hi ha efecte causal de població sobre PIB o ingressos. No hi ha retroacció de fiscalitat sobre demografia o serveis, capacitats físiques, productivitat, incidència distributiva, calibració ni validació empírica. Les reserves i el deute segueixen la regla comptable del model fiscal. No es fan recomanacions de política pública.

## API i interfície

GET /api/laboratori/integrat/exemple; POST /api/laboratori/integrat/simula. Esquema: demografia i fiscal (mateixos esquemes dels models originals, horitzó coincident), serveis (salut_eur_per_grup, educacio_eur_per_jove, proteccio_eur_per_gran). Retorna trajectòries anuals, comparació final, petició reproduïble i empremta del mètode i les hipòtesis. La web llegeix les hipòtesis dels formularis fiscal i demogràfic actuals i substitueix els horitzons particulars per l'horitzó comú del formulari integrat. No cal executar prèviament els models individuals. Exportació JSON. Els resultats no es desen al servidor. Pendent validació visual en navegador i calibració amb fonts oficials.

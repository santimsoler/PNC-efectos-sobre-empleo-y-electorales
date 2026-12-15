# Pensiones no contributivas por invalidez: ¿menos empleo registrado y más votos?

Evidencia por departamento con los censos 2001, 2010 y 2022 y las elecciones nacionales 2005-2023  
Lic. Santiago Martínez Soler · Desarrollo Económico Aplicado · Maestría en Economía Aplicada (FCE-UBA)  
Datos y código: [github.com/santimsoler/PNC-efectos-sobre-empleo-y-electorales](https://github.com/santimsoler/PNC-efectos-sobre-empleo-y-electorales)

## 1. De dónde viene la pregunta

Las pensiones no contributivas (PNC) por invalidez laboral se pagan a personas sin aportes que tienen una incapacidad total y permanente (según los requisitos publicados en argentina.gob.ar, se presume total cuando la capacidad laboral se reduce en 66% o más) y que no cuentan con ingresos suficientes. Son incompatibles con un empleo registrado. Desde mediados de los 2000 se multiplicaron, sobre todo durante el segundo gobierno de Cristina Fernández de Kirchner, y se concentraron en las provincias del norte.

En los censos se ve con claridad (figura 1). En 2010, 2,2% de las personas de 18 a 59 años cobraba solo una PNC; en 2022, 4,2%. En Formosa y Santiago del Estero la proporción llega al 11%; en la Ciudad de Buenos Aires no llega al 2%.

Alrededor de esta expansión hay tres críticas habituales en el debate público, sobre todo desde la oposición al kirchnerismo:

- **Reparto.** Las pensiones se habrían otorgado más por la situación social de cada lugar que por la discapacidad, que es el requisito legal.
- **Trabajo.** Como la pensión se pierde al conseguir un empleo registrado, desalentaría el trabajo formal.
- **Voto.** La expansión habría servido para ganar votos donde más se repartieron.

Este trabajo pone a prueba las tres afirmaciones comparando departamentos de una misma provincia.

![Figura 1](../figuras/fig1_pnc_provincias.png)

**Figura 1.** Proporción de personas de 18 a 59 años que cobran solo una pensión no contributiva, por provincia (sin las mujeres con 7 hijos o más, para aproximar las pensiones por invalidez, y sin quienes declaran un empleo registrado). Fuente: censos 2010 y 2022 (INDEC).

## 2. Datos

La unidad de análisis es el departamento (partido en Buenos Aires; la Ciudad de Buenos Aires se toma como una unidad). Quedan 505 departamentos de 23 provincias: Tierra del Fuego queda afuera porque sus departamentos cambiaron de código entre los censos. Las bases procesadas, el dofile de Stata y los scripts que las construyen están en el repositorio [github.com/santimsoler/PNC-efectos-sobre-empleo-y-electorales](https://github.com/santimsoler/PNC-efectos-sobre-empleo-y-electorales).

- **Censos 2010 y 2022 (INDEC):** proporción de personas de 18 a 59 años que cobran solo una PNC y proporción de personas de 18 a 64 con empleo registrado (asalariados con descuento jubilatorio y cuentapropistas que aportan). La PNC se aproxima sin las mujeres con 7 hijos o más (que pueden cobrar la pensión a madres de 7 hijos) y sin quienes declaran un empleo registrado: son el 17% de los pensionados en 2010 y el 8% en 2022 y, como la pensión es incompatible con ese empleo, lo más probable es que sean errores de declaración o pensiones mal clasificadas.
- **Discapacidad (censo 2010):** personas de 18 a 59 años con alguna dificultad o limitación permanente para ver, oír, caminar, agarrar objetos o entender. Es una medida amplia, que incluye dificultades leves; la pensión exige una incapacidad mucho más severa.
- **Pensionados por edad (censos 2010 y 2022) y discapacidad por edad (censo 2010):** para comparar a los menores con los adultos. La PNC por invalidez también se otorga a menores: son el 17% de quienes cobran solo una PNC en 2010 y el 15% en 2022.
- **Discapacidad por región (INDEC):** prevalencia de la Encuesta Nacional de Personas con Discapacidad 2002-2003 y del Estudio Nacional sobre el Perfil de las Personas con Discapacidad 2018, y proporción con certificado de discapacidad en 2018. Las dos encuestas relevan localidades de 5.000 habitantes y más, y publican resultados por región, no por departamento.
- **Situación de cada departamento en 2001 (censo 2001):** personas en hogares con necesidades básicas insatisfechas (NBI), proporción de adultos de 25 a 59 años con secundario completo, de ocupados en el sector agropecuario y en el sector público, y de población rural. Son anteriores a la expansión de las PNC.
- **Elecciones presidenciales 2007-2023 y de diputados nacionales 2005-2017 (DINE):** resultados provisorios por mesa, agregados por departamento. Voto K: porcentaje de votos positivos del Frente para la Victoria, el Frente de Todos y Unión por la Patria; en diputados, la lista kirchnerista de cada provincia.

### ¿Por qué no la Encuesta Permanente de Hogares?

La EPH es la fuente habitual para estudiar el empleo registrado, pero para esta pregunta tiene tres problemas:

- **Mira donde hay menos pensiones.** Solo releva los grandes aglomerados urbanos, y las PNC se concentran en el interior y en las zonas rurales. Según el censo 2022, en la parte urbana de los departamentos que forman los aglomerados de la EPH vive el 66% de la población de 18 a 59 años, pero solo el 51% de los pensionados: la tasa de PNC es 3,6% ahí y 6,7% en el resto del país.
- **No distingue la pensión no contributiva.** Hasta 2023 registra un único ingreso por jubilación o pensión.
- **Pocos casos.** Hay pocos pensionados por aglomerado y trimestre, así que las estimaciones salen imprecisas.

Los censos cubren todos los departamentos del país, incluido el interior donde se concentran las pensiones.

## 3. Estrategia

Se comparan departamentos que tuvieron aumentos distintos de PNC, con cuatro recaudos:

- **Diferencias largas.** Se compara el cambio entre censos o entre elecciones, no el nivel. Lo que hace distinto a un departamento y no cambia se cancela.
- **Efectos fijos de provincia.** Cada departamento se compara solo con otros de su provincia. Lo que le pasó a toda la provincia (su gobierno, su economía, su producto bruto geográfico) queda afuera de la comparación.
- **Controles de 2001.** Se comparan departamentos con la misma pobreza, educación, estructura productiva, empleo público y ruralidad antes de la expansión.
- **Placebos.** Si la asociación es genuina, debe aparecer después de la expansión y no antes. Por eso se estima lo mismo con el cambio previo (empleo 2001-2010; voto presidencial 2007-2011, diputados 2005-2009).

$$\Delta Y_d = \alpha_p + \beta\,\Delta PNC_d^{2010\text{-}22} + \gamma\,X_d^{2001} + \delta\,Y_d^{\text{inicial}} + \varepsilon_d$$

$\alpha_p$ son los efectos fijos de provincia y $X^{2001}$ los controles de 2001. Las regresiones de empleo se ponderan por la población de 2010 y las de voto por los votos positivos de 2011; los errores se agrupan por provincia. El diseño no aísla un efecto causal: muestra asociaciones que no se explican por la situación inicial de cada departamento ni por tendencias previas. Lo que no se observa puede seguir influyendo.

## 4. ¿Siguieron las pensiones a la discapacidad o a la pobreza?

Si el reparto siguió la norma, las PNC deberían crecer donde había más discapacidad, y la pobreza no debería agregar nada cuando se comparan departamentos con la misma discapacidad. La tabla 1 muestra lo contrario.

| Aumento de PNC 2010-2022 | Discapacidad 2010 | Pobreza (NBI 2001) |
|---|---|---|
| Cada una por separado | 0,24 (< 0,001) | 0,10 (0,006) |
| Las dos juntas | 0,03 (0,409) | 0,09 (0,010) |
| Elegibles según la ley* y pobreza, con las PNC de 2010 | −0,15 (0,001) | 0,08 (< 0,001) |

**Tabla 1.** Coeficientes (pp de PNC por punto de cada variable) y p-valor. Efectos fijos de provincia, ponderado por población, errores agrupados por provincia. *Personas de 18 a 59 años con discapacidad, sin jubilación ni pensión y sin empleo registrado en 2010.

Por separado, las dos parecen importar. Pero cuando se comparan departamentos con la misma pobreza, la discapacidad deja de predecir el aumento de las pensiones, y la pobreza sigue haciéndolo: un desvío más de pobreza se asocia con 1,2 puntos más de PNC. Los elegibles según la ley, que ya incluyen el requisito de no tener ingresos, predicen incluso menos pensiones.

La figura 2 compara, departamento por departamento, los pensionados de 2022 con las personas con alguna discapacidad en 2010. En 249 de los 505 departamentos los pensionados superan a quienes en 2010 tenían discapacidad y no cobraban pensión ni tenían empleo registrado. En 14 superan a *todas* las personas de 18 a 59 años con alguna discapacidad declarada, aunque la medida del censo incluye dificultades leves y la pensión exige una incapacidad de 66% o más: Minas (Córdoba), San Roque (Corrientes), Pilagás (Formosa), Silípica (Santiago del Estero), Feliciano (Entre Ríos), Guasayán (Santiago del Estero), Lavalle (Corrientes), Laishi (Formosa), Patiño (Formosa), Graneros (Tucumán), Copo (Santiago del Estero), Matacos (Formosa), Santa Rosa (Catamarca), General Güemes (Chaco). Casi todos son departamentos rurales con alrededor de 40% de la población en hogares con NBI.

![Figura 2](../figuras/fig2_pnc_discapacidad.png)

**Figura 2.** Pensionados (2022) y personas con alguna discapacidad (2010) de 18 a 59 años, por departamento. Los puntos por encima de la línea tienen más pensionados que personas con discapacidad. Color: terciles de pobreza de 2001.

Dos cuidados: entre 2010 y 2022 aparecen discapacidades nuevas y la población envejece, así que la comparación de cantidades es aproximada; y la discapacidad del censo es autodeclarada. Ninguno de los dos afecta el resultado de la tabla 1, que compara cambios entre departamentos.

### Antes y después: la discapacidad por región

Las encuestas de discapacidad de INDEC no llegan al departamento, pero permiten ver si las regiones con más pensiones tenían más discapacidad antes de la expansión (tabla 1b). No la tenían. En 2002-2003 la discapacidad iba de 6,0% a 8,9% según la región, y el Noreste estaba por debajo del promedio del país (6,6% contra 7,1%); en 2018 iba de 9,0% a 11,0%, con una definición distinta. La proporción de personas con discapacidad que tienen el certificado, que exige la evaluación de una junta, también es parecida (de 31% a 40%). Las pensiones, en cambio, eran en 2022 tres veces más frecuentes en el Noreste que en el Gran Buenos Aires.

| Región | Discapacidad 2002-03 | Discapacidad 2018 | Con certificado 2018 | PNC 2010 | PNC 2022 |
|---|---|---|---|---|---|
| Gran Buenos Aires | 6,0 | 10,3 | 31,0 | 1,4 | 2,8 |
| Noroeste | 7,6 | 9,6 | 35,4 | 3,8 | 7,0 |
| Noreste | 6,6 | 10,0 | 34,2 | 5,3 | 9,0 |
| Cuyo | 8,9 | 11,0 | 35,8 | 2,2 | 4,5 |
| Pampeana | 7,9 | 10,3 | 34,2 | 1,9 | 3,6 |
| Patagonia | 6,9 | 9,0 | 39,5 | 1,2 | 2,9 |

**Tabla 1b.** Porcentajes. Discapacidad: población con discapacidad en localidades de 5.000 habitantes y más (2002-03: toda la población, ENDI; 2018: 6 años y más, con mucha dificultad o que no puede hacerlo). Certificado: personas con discapacidad con certificado vigente. PNC: personas de 18 a 59 años que cobran solo una PNC (censos). Fuentes: INDEC (2003, 2018) y censos 2010 y 2022.

A nivel nacional, la ENDI encontró que en 2002-2003 solo el 7,2% de las personas con discapacidad cobraba una pensión por su discapacidad; en el censo 2010, el 23,7% cobraba una PNC por invalidez (INDEC, 2006 y 2014). Las dos fuentes miden la discapacidad de manera distinta, pero la cobertura se triplicó en siete años mientras la discapacidad seguía siendo pareja entre regiones.

### Los menores como comparación

En los menores no hay pensión a madres de 7 hijos ni empleo, así que quien cobra solo una PNC es casi seguro un pensionado por invalidez. Entre los chicos de 6 a 17 años, las PNC pasaron de 1,9% en 2010 a 2,7% en 2022. Ese aumento también sigue a la pobreza y no a la discapacidad infantil (0,020 por punto de NBI, p = 0,002; discapacidad 0,015, p = 0,660), pero con una magnitud chica: un desvío de pobreza equivale a 0,19 puntos, sobre un aumento medio de 0,8.

La diferencia con los adultos está en la relación entre pensionados y personas con discapacidad (tabla 1c). En los adultos se duplica al pasar de los departamentos menos pobres a los más pobres; en los menores casi no cambia. En los 14 departamentos con más pensionados adultos que adultos con discapacidad, la relación en los menores es 0,50, igual que en el resto del país (0,49). La desviación respecto de la norma se concentra en la pensión de adultos en edad de trabajar. Comparando dentro de cada provincia, la brecha entre adultos y menores crece con la pobreza, pero no es significativa (p = 0,149): el contraste es sobre todo entre provincias.

| Pobreza 2001 (terciles de NBI) | Adultos 18-59 | Menores 6-17 |
|---|---|---|
| Baja | 0,30 | 0,47 |
| Media | 0,37 | 0,51 |
| Alta | 0,61 | 0,52 |

**Tabla 1c.** Pensionados en 2022 por cada persona con alguna discapacidad en 2010, en el mismo grupo de edad. Promedio de los departamentos de cada tercil, ponderado por población.

### ¿Un reparto dirigido políticamente?

Un modelo de aprendizaje automático (bosque aleatorio con validación cruzada) predice el aumento de PNC de cada departamento con los indicadores previos de discapacidad y situación socioeconómica, y explica el 61% de la variación. Lo que crece por encima de esa predicción se concentra en pocas provincias, sobre todo Santiago del Estero (1,9 puntos más de lo predicho), San Luis y Catamarca. Ese exceso no se relaciona con el voto kirchnerista de 2007 ni entre provincias (correlación −0,01) ni entre departamentos de una misma provincia (p = 0,64). El patrón no sigue la afinidad partidaria con el gobierno nacional, lo que es compatible con una gestión local del acceso a la pensión, independiente de quién gobernara la provincia. Los datos no permiten identificar quién la gestionó.

## 5. PNC y empleo registrado

Comparando departamentos de la misma provincia y con la misma situación en 2001, donde más crecieron las PNC el empleo registrado cayó más: **−0,98 puntos por cada punto de PNC** (p = 0,004). Antes de la expansión, entre 2001 y 2010, esos departamentos no venían perdiendo empleo registrado (0,74; p = 0,214). Controlando además por la tendencia previa de cada departamento, la asociación es de −0,72 (p < 0,001).

![Figura 3](../figuras/fig3_empleo.png)

**Figura 3.** Cambio del empleo registrado (2010-2022) y cambio de las PNC, después de sacar las diferencias entre provincias y los controles de 2001. Cada punto agrupa un 5% de la población; la recta tiene la pendiente de la regresión.

La magnitud depende mucho de los controles (sección 7): sin los controles de 2001 es el doble, porque buena parte de la relación refleja la pobreza previa de esos departamentos. Lo que se mantiene en todas las especificaciones es el signo, la significación y la ausencia de tendencia previa.

## 6. PNC y voto

El voto se mide en cada par de elecciones. Si la expansión generó apoyo, la asociación debería aparecer en los años de mayor crecimiento de las pensiones y no antes. En las elecciones de diputados aparece justo entre 2009 y 2013: **1,34 puntos de voto K por cada punto de PNC** (p = 0,014), sin asociación en 2005-2009 ni en 2013-2017. En las presidenciales, la asociación de 2011-2015 es menor y está en el límite de la significación (0,42; p = 0,051); en 2007-2011, 2015-2019 y 2019-2023 es nula.

| Cambio de voto K | Coeficiente | p | N |
|---|---|---|---|
| Presidente 2007 → 2011 (antes) | 0,22 | 0,555 | 504 |
| Presidente 2011 → 2015 | 0,42 | 0,051 | 504 |
| Presidente 2015 → 2019 | −0,20 | 0,395 | 505 |
| Presidente 2019 → 2023 | 0,07 | 0,674 | 505 |
| Diputados 2005 → 2009 (antes) | −0,03 | 0,942 | 458 |
| Diputados 2009 → 2013 | 1,34 | 0,014 | 485 |
| Diputados 2013 → 2017 | −0,33 | 0,343 | 499 |

**Tabla 2.** Variable dependiente: cambio del porcentaje de votos positivos del kirchnerismo (pp). Controles: voto inicial, PNC y empleo registrado de 2010 y controles de 2001. Efectos fijos de provincia, ponderado por votos positivos de 2011, errores agrupados por provincia.

![Figura 4](../figuras/fig4_voto.png)

**Figura 4.** Cambio del voto K a diputados (2009-2013) y cambio de las PNC, después de sacar las diferencias entre provincias y los controles.

![Figura 5](../figuras/fig5_coeficientes.png)

**Figura 5.** Coeficiente de ΔPNC e intervalo de confianza del 95%, con todos los controles. A: empleo registrado. B: voto presidencial al kirchnerismo. C: voto a diputados.

Que el oficialismo retenga más votos donde crecieron las pensiones es compatible con clientelismo, pero también con voto retrospectivo: los votantes premian una política que los benefició. La literatura sobre transferencias en América Latina encuentra sobre todo lo segundo (De La O, 2013; Araújo, 2021). Este diseño no distingue entre las dos.

## 7. Robustez

La tabla 3 repite los resultados principales con otras especificaciones, incluido double machine learning, que trata los controles de forma flexible (Chernozhukov y otros, 2018).

| Resultado | Principal | Sin controles 2001 | Solo NBI | NBI y educación | Todos los pensionados | Double ML |
|---|---|---|---|---|---|---|
| Empleo 2010-22 | −0,98 (0,004) | −2,01 (< 0,001) | −0,61 (0,001) | −0,38 (0,057) | −0,73 (0,004) | −1,13 (< 0,001) |
| Placebo empleo 2001-10 | 0,74 (0,214) | 0,25 (0,453) | 0,17 (0,573) | 0,20 (0,530) | 0,29 (0,412) | 0,70 (0,154) |
| Empleo con tendencia previa | −0,72 (< 0,001) | −0,75 (< 0,001) | −0,45 (0,003) | −0,47 (0,007) | −0,56 (< 0,001) | — |
| Presidente 2011-15 | 0,42 (0,051) | 0,79 (0,003) | 0,67 (0,002) | 0,72 (0,001) | 0,28 (0,197) | 0,34 (0,156) |
| Diputados 2009-13 | 1,34 (0,014) | 1,52 (< 0,001) | 1,67 (0,002) | 1,49 (0,011) | 1,16 (0,014) | 0,97 (0,013) |

**Tabla 3.** Coeficiente de ΔPNC y p-valor. Principal: con todos los controles de 2001. Double ML: bosque aleatorio, validación cruzada en 5 partes, dentro de provincia (script src/48_ml_robustez.py).

La asociación con el empleo registrado se mantiene en todas las especificaciones, con magnitudes de entre −0,4 y −2,0, y el placebo nunca es significativo. La de diputados 2009-2013 también se mantiene (entre 1,0 y 1,7). La presidencial de 2011-2015 es la más frágil: pierde significación al contar a todos los pensionados y con double ML.

## 8. Qué dice y qué no dice la evidencia

- **Reparto:** es el resultado más claro. Las pensiones por invalidez crecieron donde había más pobreza, no donde había más discapacidad, y en algunos departamentos hay más pensionados que personas con discapacidad. El reparto no siguió el criterio que fija la norma. Las regiones con más pensiones no tenían más discapacidad antes de la expansión, y la desviación se concentra en los adultos: en los menores, las pensiones siguen a la discapacidad de manera pareja.
- **Empleo:** donde más crecieron las PNC cayó más el empleo registrado, también comparando departamentos con la misma situación en 2001 y sin tendencia previa. La magnitud es moderada y sensible a los controles.
- **Voto:** hay una asociación positiva en los años de expansión, nítida en diputados (2009-2013) y débil en las presidenciales (2011-2015). No hay asociación antes ni después, ni en 2023.
- **Quién y por qué:** el exceso de pensiones no sigue la afinidad partidaria con el gobierno nacional. Es compatible con una gestión local del acceso a la pensión, pero los datos no permiten atribuirla.
- **Límites:** son asociaciones, no efectos causales; la PNC se mide entre 2010 y 2022, así que mezcla la expansión con los recortes de 2017 y lo ocurrido entre 2020 y 2022; y la discapacidad y la pensión del censo son autodeclaradas.

## Referencias

- Araújo, V. (2021). Do anti-poverty policies sway voters? Evidence from a meta-analysis of Conditional Cash Transfers. *Research & Politics*, 8.
- Chernozhukov, V., Chetverikov, D., Demirer, M., Duflo, E., Hansen, C., Newey, W. y Robins, J. (2018). Double/debiased machine learning for treatment and structural parameters. *The Econometrics Journal*, 21(1), C1-C68.
- De La O, A. L. (2013). Do Conditional Cash Transfers Affect Electoral Behavior? Evidence from a Randomized Experiment in Mexico. *American Journal of Political Science*, 57(1), 1-14.
- INDEC. Censos Nacionales de Población, Hogares y Viviendas 2001, 2010 y 2022.
- INDEC (2003). Primeros resultados de la Encuesta Nacional de Personas con Discapacidad 2002-2003. *Aquí se cuenta*, 14.
- INDEC (2006). *Principales resultados de la primera Encuesta Nacional de Personas con Discapacidad (ENDI), complementaria del Censo 2001*.
- INDEC (2014). *Censo Nacional de Población, Hogares y Viviendas 2010. Población con dificultad o limitación permanente*.
- INDEC (2018). *Estudio Nacional sobre el Perfil de las Personas con Discapacidad. Resultados definitivos 2018*.
- Dirección Nacional Electoral. Resultados provisorios por mesa, elecciones presidenciales 2007-2023 y de diputados nacionales 2005-2017 (vía PoliticaArgentina/data_warehouse y cnavarreteliz/atlas-elections-data).

# Pensiones no contributivas por invalidez: ¿menos empleo registrado y más votos?

Evidencia por departamento con los censos 2001, 2010 y 2022 y las elecciones nacionales 2005-2023  
Lic. Santiago Martínez Soler · Desarrollo Económico Aplicado · Maestría en Economía Aplicada (FCE-UBA)  
Datos y código: [github.com/santimsoler/PNC-efectos-sobre-empleo-y-electorales](https://github.com/santimsoler/PNC-efectos-sobre-empleo-y-electorales)

## 1. De dónde viene la pregunta

Las pensiones no contributivas (PNC) por invalidez laboral se pagan a personas sin aportes que tienen una incapacidad total y permanente (según los requisitos publicados en argentina.gob.ar, se presume total cuando la capacidad laboral se reduce en 66% o más) y que no cuentan con ingresos suficientes. Hasta la reforma de 2026 eran incompatibles con un empleo registrado.

Según los registros administrativos, las PNC por invalidez pasaron de 80.593 en 2003 a 504.946 en 2010 y a 1.058.835 en 2015 (Mareño Sempertegui y Britos, 2020). El mayor aumento ocurrió entre 2009 y 2013, cuando pasaron de 372.715 a 917.394. En los censos se ve la misma expansión: en 2010, 2,2% de las personas de 18 a 59 años cobraba solo una PNC; en 2022, 4,2%. En Formosa y Santiago del Estero la proporción llega al 11%; en la Ciudad de Buenos Aires no llega al 2%.

La figura 1 muestra la proporción por provincia en los dos censos. Las diferencias son muy grandes: en 2022 va de 1,3% en la Ciudad de Buenos Aires a 11,1% en Formosa y en Santiago del Estero. El aumento tampoco fue parejo: en Santiago del Estero la proporción pasó de 4,7% a 11,1% (6,4 puntos más), mientras que en Santa Fe subió 1,4 puntos. Entre departamentos la dispersión es todavía mayor: en 2022 la proporción va de 1,2% a 24,9%, supera el 10% en 97 departamentos, y en 79 aumentó más de 5 puntos entre 2010 y 2022.

![Figura 1](../figuras/fig1_pnc_provincias.png)

**Figura 1.** Proporción de personas de 18 a 59 años que cobran solo una pensión no contributiva, por provincia (sin las mujeres con 7 hijos o más, para aproximar las pensiones por invalidez, y sin quienes declaran un empleo registrado). Fuente: censos 2010 y 2022 (INDEC).

Alrededor de esta expansión circulan en el debate público tres críticas, formuladas sobre todo desde la oposición a los gobiernos de ese período:

- **Reparto.** Las pensiones se habrían otorgado más por la situación social de cada lugar que por la discapacidad, que es el requisito legal.
- **Trabajo.** Como la pensión era incompatible con un empleo registrado, desalentaría la formalidad laboral, entendida como el empleo con aportes a la seguridad social. Garganta y Gasparini (2015) estudian un desincentivo de este tipo para la Asignación Universal por Hijo. En las PNC sería más fuerte: la AUH se vuelve a cobrar si el trabajador vuelve a la informalidad, mientras que la pensión dada de baja por un empleo registrado no se recuperaba sin un nuevo trámite y una nueva evaluación. Para el pensionado, pasar a la formalidad era un camino de ida. Así fue hasta la reciente reforma: la Ley de Fortalecimiento, Sostenibilidad y Eficiencia Permanente del Sistema de Discapacidad, sancionada en noviembre de 2026, permite cobrar la pensión con un empleo registrado mientras los ingresos no superen dos salarios mínimos; si los superan, la pensión se suspende y se rehabilita cuando termina el empleo. El período estudiado es anterior a ese cambio.
- **Voto.** La expansión habría servido para ganar votos donde más se repartieron.

Buscaremos responder estas preguntas:

- ¿Las PNC por invalidez crecieron donde había más discapacidad o donde había más pobreza?
- ¿Donde más crecieron, cayó más el empleo registrado?
- ¿Donde más crecieron, mejoró más el voto del Frente para la Victoria, el Frente de Todos y Unión por la Patria (en adelante, FdT)?

## 2. Datos y cómo se mide cada cosa

La unidad de análisis es el departamento (partido en Buenos Aires; la Ciudad de Buenos Aires se toma como una unidad). Quedan 505 departamentos de 23 provincias: Tierra del Fuego queda afuera porque sus departamentos cambiaron de código entre los censos. Los links a cada base, al repositorio con las bases procesadas, el dofile de Stata y los scripts están al final del informe (sección «Bases de datos»).

- **Pensiones (censos 2010 y 2022, INDEC).** El censo pregunta si la persona cobra jubilación o pensión y de qué tipo; se cuenta a quienes cobran *solo* una pensión no contributiva. El censo no distingue la PNC por invalidez de las demás, así que se aproxima con dos exclusiones. Primero, se sacan las mujeres con 7 hijos o más, que pueden cobrar la pensión a madres de 7 hijos. Segundo, se sacan quienes declaran un empleo registrado: son el 17% de los pensionados en 2010 y el 8% en 2022 y, como la pensión era incompatible con ese empleo, lo más probable es que sean errores de declaración o pensiones mal clasificadas. La medida principal es la proporción de personas de 18 a 59 años que cumplen estas condiciones. Como control, la sección 7 repite todo contando a todos los pensionados, incluidos quienes declaran empleo registrado.
- **Empleo registrado (censos 2001, 2010 y 2022).** Una persona tiene empleo registrado si está ocupada y es asalariada con descuento jubilatorio o trabaja por cuenta propia y hace sus aportes. Es la definición de formalidad por aportes a la seguridad social que usan Garganta y Gasparini (2015). La medida es la proporción de toda la población de 18 a 64 años con empleo registrado (no de los ocupados), para que no cambie solo porque cambia la cantidad de gente que trabaja o busca trabajo.
- **Discapacidad (censo 2010).** Personas con alguna dificultad o limitación permanente para ver, oír, caminar, agarrar objetos o entender. Es una medida amplia, que incluye dificultades leves; la pensión exige una incapacidad mucho más severa.
- **Pensionados y discapacidad por edad (censos 2010 y 2022).** Para comparar a los menores con los adultos. La PNC por invalidez también se otorga a menores: son el 17% de quienes cobran solo una PNC en 2010 y el 15% en 2022.
- **Discapacidad y pensiones por región antes de 2010.** Prevalencia de la discapacidad de la Encuesta Nacional de Personas con Discapacidad 2002-2003 (ENDI) y del Estudio Nacional sobre el Perfil de las Personas con Discapacidad 2018, y proporción con certificado de discapacidad en 2018 (INDEC). Las dos encuestas relevan localidades de 5.000 habitantes y más y publican resultados por región, no por departamento. Las PNC por invalidez de 2006 por provincia salen de la Cuenta de Inversión del Ministerio de Economía.
- **Situación de cada departamento en 2001 (censo 2001).** Se usan cinco indicadores, anteriores a la expansión de las PNC: la proporción de la población que vive en hogares con necesidades básicas insatisfechas (NBI); la proporción de adultos de 25 a 59 años con secundario completo (desde los 25 años la mayoría ya terminó de estudiar, y hasta los 59 se cubre la edad de trabajar); la proporción de ocupados en el sector agropecuario; la de asalariados del sector público; y la de población rural.
- **Elecciones presidenciales 2007-2023 y de diputados nacionales 2005-2021 (Dirección Nacional Electoral).** Resultados provisorios por mesa, agregados por departamento. Se mide el porcentaje de votos positivos del FdT: Frente para la Victoria (2005-2015), Frente de Todos (2019) y Unión por la Patria (2023). En diputados se toma la lista de ese espacio en cada provincia. Se usan las elecciones legislativas sin elección presidencial simultánea (2005, 2009, 2013, 2017 y 2021).

### ¿Por qué no la Encuesta Permanente de Hogares?

La EPH es la fuente habitual para estudiar el empleo registrado, pero para esta pregunta tiene tres problemas:

- **Mira donde hay menos pensiones.** Solo releva los grandes aglomerados urbanos, y las PNC se concentran en el interior y en las zonas rurales. Según el censo 2022, en la parte urbana de los departamentos que forman los aglomerados de la EPH vive el 66% de la población de 18 a 59 años, pero solo el 51% de los pensionados: la tasa de PNC es 3,6% ahí y 6,7% en el resto del país.
- **No distingue la pensión no contributiva.** Hasta 2023 registra un único ingreso por jubilación o pensión.
- **Pocos casos.** Hay pocos pensionados por aglomerado y trimestre, así que las estimaciones salen imprecisas.

Los censos cubren todos los departamentos del país, incluido el interior donde se concentran las pensiones.

## 3. Estrategia

Se realiza un estudio de heterogeneidad territorial con efectos fijos de provincia y controles. Para ello se comparan departamentos de una misma provincia con distinto aumento de las PNC entre 2010 y 2022, y se estima si el empleo registrado y el voto evolucionaron de manera distinta según ese aumento. La especificación tiene cuatro componentes:

- **Diferencias largas.** La variable dependiente es el cambio del empleo registrado entre censos, o del voto entre elecciones, y no su nivel. Así se eliminan las características de cada departamento que no cambian en el tiempo.
- **Efectos fijos de provincia.** La comparación se hace dentro de cada provincia, de modo que los shocks comunes a toda la provincia (su gobierno, su economía, su producto bruto geográfico) no inciden en la estimación.
- **Controles de 2001.** Se condiciona en la pobreza, la educación, la estructura productiva, el empleo público y la ruralidad previos a la expansión, y en el nivel inicial de la variable dependiente.
- **Placebos.** Se estima la misma regresión con el cambio de un período anterior (empleo 2001-2010, voto presidencial 2007-2011 y diputados 2005-2009). Si las pensiones explican la asociación, el aumento de 2010-2022 no debería relacionarse con lo ocurrido antes.

$$\Delta Y_d = \alpha_p + \beta\,\Delta PNC_d^{2010\text{-}22} + \gamma\,X_d^{2001} + \delta\,Y_d^{\text{inicial}} + \varepsilon_d$$

$\Delta Y_d$ es el cambio del empleo registrado o del voto en el departamento d; $\Delta PNC_d$, el aumento de las PNC entre 2010 y 2022, en puntos porcentuales; $\alpha_p$, los efectos fijos de provincia; $X^{2001}$, los controles de 2001; e $Y^{\text{inicial}}$, el nivel de partida. β se lee así: cuántos puntos más (o menos) cambió el empleo o el voto en un departamento donde las PNC crecieron un punto más que en otro de su provincia. Las regresiones de empleo se ponderan por la población de 2010 y las de voto por los votos positivos de 2011; los errores estándar se agrupan por provincia.

**Por qué no se estima un efecto causal.** Identificar un efecto causal exige una fuente de variación de las PNC que no dependa de cómo venía evolucionando cada departamento: por ejemplo, la apertura de oficinas locales de atención en distintas fechas, las bajas de 2017 o reglas de asignación que cambiaran según un umbral. Se buscó esa variación, pero no hay datos públicos por departamento de altas, bajas ni oficinas, y la norma que regula la pensión es nacional y no cambió de manera distinta entre departamentos. La discapacidad registrada en el censo tampoco sirve como fuente de variación, porque no predice el aumento de las pensiones (sección 4). Por eso los resultados se presentan como asociaciones: no se explican por la situación inicial de cada departamento ni por las diferencias entre provincias, pero cualquier otro cambio ocurrido en los mismos departamentos y al mismo tiempo puede seguir influyendo.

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

### Antes y después: discapacidad y pensiones por región

Las encuestas de discapacidad de INDEC no llegan al departamento, pero permiten ver si las regiones con más pensiones tenían más discapacidad antes de la expansión (tabla 1b). No la tenían. En 2002-2003 la discapacidad iba de 6,0% a 8,9% según la región, y el Noreste estaba por debajo del promedio del país (6,6% contra 7,1%); en 2018 iba de 9,0% a 11,0%, con una definición distinta. La proporción de personas con discapacidad que tienen el certificado, que exige la evaluación de una junta, también es parecida (de 31% a 40%). Las pensiones, en cambio, ya en 2006 eran más del triple en el Noreste que en el Gran Buenos Aires, y la brecha se mantuvo en 2010 y en 2022.

| Región | Discap. 2002-03 | Discap. 2018 | Con certificado 2018 | PNC 2006 (registro) | PNC 2010 (censo) | PNC 2022 (censo) |
|---|---|---|---|---|---|---|
| Gran Buenos Aires | 6,0 | 10,3 | 31,0 | 0,25 | 1,4 | 2,8 |
| Noroeste | 7,6 | 9,6 | 35,4 | 0,68 | 3,8 | 7,0 |
| Noreste | 6,6 | 10,0 | 34,2 | 0,85 | 5,3 | 9,0 |
| Cuyo | 8,9 | 11,0 | 35,8 | 0,53 | 2,2 | 4,5 |
| Pampeana | 7,9 | 10,3 | 34,2 | 0,28 | 1,9 | 3,6 |
| Patagonia | 6,9 | 9,0 | 39,5 | 0,42 | 1,2 | 2,9 |

**Tabla 1b.** Porcentajes. Discapacidad: población con discapacidad en localidades de 5.000 habitantes y más (2002-03: toda la población, ENDI; 2018: 6 años y más, con mucha dificultad o que no puede hacerlo). Certificado: personas con discapacidad con certificado vigente. PNC 2006: pensiones por invalidez (promedio anual, registro administrativo) cada 100 habitantes de todas las edades; la provincia de Buenos Aires se reparte entre el Gran Buenos Aires y la región Pampeana con la distribución de sus pensionados en el censo 2010 (61% en los 24 partidos). PNC 2010 y 2022: personas de 18 a 59 años que cobran solo una PNC (censos); no son comparables en nivel con 2006. Fuentes: INDEC (2004, 2018), Cuenta de Inversión 2006 y censos.

A nivel nacional, la ENDI encontró que en 2002-2003 solo el 7,2% de las personas con discapacidad cobraba una pensión por su discapacidad; en el censo 2010, el 23,7% cobraba una PNC por invalidez (INDEC, 2006 y 2014, citados por Mareño Sempertegui y Britos, 2020). Las dos fuentes miden la discapacidad de manera distinta, pero la cobertura se triplicó en siete años mientras la discapacidad seguía siendo pareja entre regiones.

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

Para ver dónde las pensiones crecieron más de lo que la situación de cada lugar justificaba, se entrenó un modelo de aprendizaje automático (un bosque aleatorio) que predice el aumento de PNC de cada departamento a partir de su discapacidad, pobreza, educación, estructura productiva, ruralidad, empleo registrado y PNC previas. Cada departamento se predice con un modelo que no lo usó para entrenarse (validación cruzada), y la diferencia entre el aumento real y el predicho es el *exceso*. El modelo explica el 61% de la variación. El exceso se concentra en pocas provincias, sobre todo Santiago del Estero (1,9 puntos más de lo predicho), San Luis y Catamarca. No se relaciona con el voto al FdT de 2007, ni entre provincias (correlación −0,01) ni entre departamentos de una misma provincia (p = 0,64). El patrón no sigue la afinidad partidaria con el gobierno nacional, lo que es compatible con una gestión local del acceso a la pensión, independiente de quién gobernara la provincia. Los datos no permiten identificar quién la gestionó.

## 5. PNC y empleo registrado

Comparando departamentos de la misma provincia y con la misma situación en 2001, donde más crecieron las PNC el empleo registrado cayó más: **−0,98 puntos por cada punto de PNC** (p = 0,004). Controlando además por la tendencia previa de cada departamento (el cambio del empleo registrado entre 2001 y 2010), la asociación es de −0,72 (p < 0,001).

El placebo no encuentra una asociación significativa entre el aumento posterior de las PNC y el cambio del empleo registrado entre 2001 y 2010 (0,74; p = 0,214). Esto no demuestra que no hubiera tendencias previas distintas: el coeficiente es positivo y no es chico, y un solo período previo, de nueve años, tiene poca capacidad para detectarlas. No es posible comparar varios períodos previos porque el censo es la única fuente con empleo registrado por departamento antes de 2010: la serie de puestos de trabajo registrados por departamento del CEP XXI empieza en 2014, cuando la expansión ya estaba avanzada. Por eso la especificación que controla por la tendencia 2001-2010 de cada departamento es importante, y el resultado se mantiene con ella.

![Figura 3](../figuras/fig3_empleo.png)

**Figura 3.** Cambio del empleo registrado (2010-2022) y cambio de las PNC, después de sacar las diferencias entre provincias y los controles de 2001. Cada punto agrupa un 5% de la población; la recta tiene la pendiente de la regresión.

La magnitud depende de los controles (sección 7): sin los controles de 2001 es −2,01, porque buena parte de la relación refleja la pobreza previa de esos departamentos; con pobreza y educación como únicos controles baja a −0,38 y deja de ser significativa al 5% (p = 0,057). El signo negativo se repite en todas las especificaciones. Es el resultado más sólido del trabajo sobre empleo, pero es una asociación, no un efecto causal.

## 6. PNC y voto

El voto se mide en cada par de elecciones. Si la expansión generó apoyo, la asociación debería aparecer en los años de mayor crecimiento de las pensiones y no antes. En las elecciones de diputados aparece entre 2009 y 2013: **1,34 puntos de voto al FdT por cada punto de PNC** (p = 0,014), sin asociación en 2005-2009, 2013-2017 ni 2017-2021. En las presidenciales, la asociación de 2011-2015 es menor y está en el límite de la significación (0,42; p = 0,051); en 2007-2011, 2015-2019 y 2019-2023 es nula.

Hay un desfase de tiempos que conviene tener presente. Las PNC por departamento solo se observan en los censos, así que se usa el aumento 2010-2022 como medida de cuánto se expandieron en cada lugar. Según los registros, la mayor parte de ese aumento ocurrió entre 2010 y 2015 (de 504.946 a 1.058.835 pensiones), y el mayor crecimiento anual, entre 2009 y 2013, justo el período en que aparece la asociación con el voto a diputados. Pero la medida incluye cambios posteriores a esas elecciones, y para 2015-2019 y 2019-2023 se compara el voto con una expansión que ya había ocurrido en su mayor parte. Los coeficientes no deben leerse como el efecto de las pensiones otorgadas antes de cada elección.

| Cambio del voto al FdT | Coeficiente | p | N |
|---|---|---|---|
| Presidente 2007 → 2011 (antes) | 0,22 | 0,555 | 504 |
| Presidente 2011 → 2015 | 0,42 | 0,051 | 504 |
| Presidente 2015 → 2019 | −0,20 | 0,395 | 505 |
| Presidente 2019 → 2023 | 0,07 | 0,674 | 505 |
| Diputados 2005 → 2009 (antes) | −0,03 | 0,942 | 458 |
| Diputados 2009 → 2013 | 1,34 | 0,014 | 485 |
| Diputados 2013 → 2017 | −0,33 | 0,343 | 499 |
| Diputados 2017 → 2021 | −0,06 | 0,868 | 502 |

**Tabla 2.** Variable dependiente: cambio del porcentaje de votos positivos del FdT (pp). Controles: voto inicial, PNC y empleo registrado de 2010 y controles de 2001. Efectos fijos de provincia, ponderado por votos positivos de 2011, errores agrupados por provincia.

![Figura 4](../figuras/fig4_voto.png)

**Figura 4.** Cambio del voto al FdT a diputados (2009-2013) y cambio de las PNC, después de sacar las diferencias entre provincias y los controles.

![Figura 5](../figuras/fig5_coeficientes.png)

**Figura 5.** Coeficiente de ΔPNC e intervalo de confianza del 95%, con todos los controles. A: empleo registrado. B: voto presidencial al FdT. C: voto al FdT a diputados.

Que el oficialismo retenga más votos donde crecieron las pensiones es compatible con clientelismo, pero también con voto retrospectivo: los votantes premian una política que los benefició. Los estudios sobre transferencias condicionadas en América Latina encuentran que aumentan el apoyo al oficialismo (De La O, 2013; Araújo, 2021). Este diseño no permite distinguir entre las dos explicaciones.

## 7. Robustez

La especificación principal incluye efectos fijos de provincia, el nivel inicial de la variable (empleo registrado de 2010, o voto al FdT en la elección inicial) y los cinco controles de 2001: proporción en hogares con NBI, con secundario completo, de ocupados agropecuarios, de asalariados públicos y de población rural. En las regresiones de voto se agregan además las PNC y el empleo registrado de 2010. La tabla 3 repite los cinco resultados principales cambiando, de a una, estas decisiones. Cada columna responde a una pregunta:

- **Sin controles de 2001.** ¿Qué pasa si solo se compara dentro de provincia y con el nivel de partida, sin igualar la situación de 2001?
- **Solo NBI** y **NBI y educación.** ¿Cuál de los controles de 2001 mueve el coeficiente?
- **Todos los pensionados.** En el censo, una parte de quienes dicen cobrar solo una PNC declara a la vez un empleo con descuento jubilatorio o aportes, algo incompatible con la pensión (17% de los pensionados en 2010 y 8% en 2022). La medida principal los excluye, por considerarlos errores de declaración o pensiones mal clasificadas. Esta columna los incluye.
- **Double machine learning** (Chernozhukov y otros, 2018). La especificación principal supone que los controles de 2001 influyen de forma lineal. Este método no lo supone: un bosque aleatorio predice, a partir de los controles, tanto el cambio del empleo (o del voto) como el aumento de las PNC; después se estima la relación entre lo que cada uno no logra predecir. Cada departamento se predice con un modelo entrenado sin él (validación cruzada en 5 partes), y todo se hace dentro de cada provincia. En el placebo se saca el empleo registrado de 2010 de los controles, porque forma parte de la variable a explicar.

| Resultado | Principal | Sin controles 2001 | Solo NBI | NBI y educación | Todos los pensionados | Double ML |
|---|---|---|---|---|---|---|
| Empleo 2010-22 | −0,98 (0,004) | −2,01 (< 0,001) | −0,61 (0,001) | −0,38 (0,057) | −0,73 (0,004) | −1,13 (< 0,001) |
| Placebo empleo 2001-10 | 0,74 (0,214) | 0,25 (0,453) | 0,17 (0,573) | 0,20 (0,530) | 0,29 (0,412) | 0,70 (0,154) |
| Empleo con tendencia previa | −0,72 (< 0,001) | −0,75 (< 0,001) | −0,45 (0,003) | −0,47 (0,007) | −0,56 (< 0,001) | — |
| FdT presidente 2011-15 | 0,42 (0,051) | 0,79 (0,003) | 0,67 (0,002) | 0,72 (0,001) | 0,28 (0,197) | 0,34 (0,156) |
| FdT diputados 2009-13 | 1,34 (0,014) | 1,52 (< 0,001) | 1,67 (0,002) | 1,49 (0,011) | 1,16 (0,014) | 0,97 (0,013) |

**Tabla 3.** Coeficiente de ΔPNC y p-valor. Principal: con todos los controles de 2001. Double ML: script src/48_ml_robustez.py; no se estima con tendencia previa.

En el empleo registrado, el signo negativo se repite en todas las columnas, con magnitudes de −0,4 a −2,0; es significativo al 5% en todas salvo con NBI y educación (p = 0,057). El placebo no es significativo en ninguna. La asociación con el voto a diputados 2009-2013 se mantiene en todas (de 1,0 a 1,7). La presidencial de 2011-2015 es la más frágil: pierde significación al contar a todos los pensionados y con double machine learning.

## 8. Qué dice y qué no dice la evidencia

- **Reparto:** es el resultado más claro. Las pensiones por invalidez crecieron donde había más pobreza, no donde había más discapacidad, y en algunos departamentos hay más pensionados que personas con discapacidad. Las regiones con más pensiones no tenían más discapacidad antes de la expansión, y la desviación se concentra en los adultos: en los menores, las pensiones siguen a la discapacidad de manera pareja. El reparto no siguió el criterio que fija la norma; los datos no permiten decir si en cada caso hubo irregularidades.
- **Empleo:** donde más crecieron las PNC cayó más el empleo registrado, también comparando departamentos con la misma situación en 2001 y controlando por la tendencia previa. La magnitud es sensible a los controles, y el placebo, aunque no significativo, no descarta tendencias previas distintas.
- **Voto:** hay una asociación positiva con el voto al FdT en los años de mayor expansión, nítida en diputados (2009-2013) y débil en las presidenciales (2011-2015). No aparece antes ni después, ni en 2021 ni en 2023. La medida de expansión (2010-2022) no coincide exactamente con los períodos electorales.
- **Quién y por qué:** el exceso de pensiones no sigue la afinidad partidaria con el gobierno nacional. Es compatible con una gestión local del acceso a la pensión, pero los datos no permiten atribuirla.
- **Límites:** son asociaciones, no efectos causales, porque no hay datos públicos que permitan aislar una variación de las PNC ajena a la evolución de cada departamento (sección 3); la PNC se mide entre 2010 y 2022, así que mezcla la expansión con los recortes de 2017 y lo ocurrido entre 2020 y 2022; y la discapacidad y la pensión del censo son autodeclaradas.

## Bases de datos

- Censos 2001, 2010 y 2022 (INDEC), microdatos en formato abierto: [github.com/pachadotdev/redatam-microdata (versión 2.0.2)](https://github.com/pachadotdev/redatam-microdata/releases/tag/2.0.2).
- Elecciones presidenciales 2007-2019 y de diputados 2005-2017, resultados por mesa: [github.com/PoliticaArgentina/data_warehouse](https://github.com/PoliticaArgentina/data_warehouse/tree/master/electorAr/data/escrutinios_provisorios).
- Elecciones legislativas 2021, resultados por mesa (Dirección Nacional Electoral): [datos.gob.ar/dataset/interior-resultados-provisionales-elecciones-2021](https://datos.gob.ar/dataset/interior-resultados-provisionales-elecciones-2021).
- Elección presidencial 2023, resultados por mesa: [github.com/cnavarreteliz/atlas-elections-data](https://github.com/cnavarreteliz/atlas-elections-data/blob/main/data_output/Argentina/2023_first_round_polling_station.csv.gz).
- Encuesta Nacional de Personas con Discapacidad 2002-2003 (INDEC, *Aquí se cuenta* 14): [indec.gob.ar/micro_sitios/webcenso/aquisecuenta/aqui14.pdf](https://www.indec.gob.ar/micro_sitios/webcenso/aquisecuenta/aqui14.pdf).
- Estudio Nacional sobre el Perfil de las Personas con Discapacidad 2018 (INDEC): [indec.gob.ar/ftp/cuadros/poblacion/estudio_discapacidad_12_18.pdf](https://www.indec.gob.ar/ftp/cuadros/poblacion/estudio_discapacidad_12_18.pdf).
- Pensiones no contributivas por provincia, 2006 (Cuenta de Inversión 2006, Ministerio de Desarrollo Social): [economia.gob.ar/hacienda/cgn/cuenta/2006/tomoii/16jur85.htm](https://www.economia.gob.ar/hacienda/cgn/cuenta/2006/tomoii/16jur85.htm).
- Bases procesadas, dofile y scripts: [github.com/santimsoler/PNC-efectos-sobre-empleo-y-electorales](https://github.com/santimsoler/PNC-efectos-sobre-empleo-y-electorales).

## Referencias

- Araújo, V. (2021). Do anti-poverty policies sway voters? Evidence from a meta-analysis of Conditional Cash Transfers. *Research & Politics*, 8.
- Chernozhukov, V., Chetverikov, D., Demirer, M., Duflo, E., Hansen, C., Newey, W. y Robins, J. (2018). Double/debiased machine learning for treatment and structural parameters. *The Econometrics Journal*, 21(1), C1-C68.
- De La O, A. L. (2013). Do Conditional Cash Transfers Affect Electoral Behavior? Evidence from a Randomized Experiment in Mexico. *American Journal of Political Science*, 57(1), 1-14.
- Garganta, S. y Gasparini, L. (2015). The impact of a social program on labor informality: The case of AUH in Argentina. *Journal of Development Economics*, 115, 99-110.
- INDEC (2004). Primeros resultados de la Encuesta Nacional de Personas con Discapacidad, 2002-2003. *Aquí se cuenta*, 14.
- INDEC (2006). *Principales resultados de la primera Encuesta Nacional de Personas con Discapacidad (ENDI) complementaria del Censo 2001*. Serie Estudios, 42.
- INDEC (2014). *Censo Nacional de Población, Hogares y Viviendas 2010. Censo del Bicentenario. Población con dificultad o limitación permanente*. Serie C.
- INDEC (2018). *Estudio Nacional sobre el Perfil de las Personas con Discapacidad. Resultados definitivos 2018*.
- Mareño Sempertegui, M. y Britos, N. (2020). Transformaciones normativas recientes en el derecho a la seguridad social de las personas con discapacidad en Argentina. *GAPP. Gestión y Análisis de Políticas Públicas*, 24, 86-105.
- Ministerio de Economía. *Cuenta de Inversión 2006*, Tomo II, Jurisdicción 85: Ministerio de Desarrollo Social.

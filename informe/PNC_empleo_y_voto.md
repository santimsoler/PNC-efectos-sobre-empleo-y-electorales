# Pensiones no contributivas por invalidez: ¿menos empleo registrado y más votos?

Evidencia por departamento con los censos 2001, 2010 y 2022 y las elecciones nacionales y provinciales 2003-2023  
Lic. Santiago Martínez Soler · Desarrollo Económico Aplicado · Maestría en Economía Aplicada (FCE-UBA)  
Datos y código: [github.com/santimsoler/PNC-efectos-sobre-empleo-y-electorales](https://github.com/santimsoler/PNC-efectos-sobre-empleo-y-electorales)

## 1. De dónde viene la pregunta

Las pensiones no contributivas (PNC) por invalidez laboral, creadas por el artículo 9 de la Ley 13.478 y reglamentadas por el Decreto 432/97, se pagan a personas sin cobertura previsional que tienen una incapacidad total y permanente y que no cuentan con ingresos suficientes. Durante el período estudiado, el Decreto 432/97 presumía total la incapacidad cuando reducía la capacidad laborativa en 76% o más; el Decreto 843/2024 fijó ese umbral en 66%. La pensión era incompatible con un empleo registrado. Hubo intentos de compatibilizarla con el trabajo, con escaso sustento normativo, y la compatibilidad recién quedó establecida por ley en 2026.

Según los registros administrativos, las PNC por invalidez pasaron de 80.593 en 2003 a 504.946 en 2010 y a 1.058.835 en 2015 (Mareño Sempertegui y Britos, 2020). El mayor aumento ocurrió entre 2009 y 2013, cuando pasaron de 372.715 a 917.394. En los censos se observa la misma expansión: en 2010, 2,2% de las personas de 18 a 59 años cobraba solo una PNC; en 2022, 4,2%.

La figura 1 muestra la proporción por provincia en los dos censos. Las diferencias son muy grandes: en 2022 va de 1,3% en la Ciudad de Buenos Aires a 11,1% en Formosa y en Santiago del Estero. El aumento tampoco fue homogéneo: en Santiago del Estero la proporción pasó de 4,7% a 11,1% (6,4 puntos más), mientras que en Santa Fe subió 1,4 puntos. Entre departamentos la dispersión es todavía mayor: en 2022 la proporción va de 1,2% a 24,9%, supera el 10% en 97 departamentos, y en 79 aumentó más de 5 puntos entre 2010 y 2022.

![Figura 1](../figuras/fig1_pnc_provincias.png)

**Figura 1.** Proporción de personas de 18 a 59 años que cobran solo una pensión no contributiva, por provincia (sin las mujeres con 7 hijos o más, para aproximar las pensiones por invalidez, y sin quienes declaran un empleo registrado). Fuente: censos 2010 y 2022 (INDEC).

Alrededor de esta expansión circulan en el debate público tres críticas, formuladas sobre todo desde la oposición a los gobiernos de ese período:

- **Reparto.** Las pensiones se habrían otorgado más por la situación social de cada lugar que por la discapacidad, que es el requisito legal.
- **Trabajo.** Como la pensión era incompatible con un empleo registrado, desalentaría la formalidad laboral, entendida como el empleo con aportes a la seguridad social. Garganta y Gasparini (2015) estudian un desincentivo de este tipo para la Asignación Universal por Hijo. En las PNC sería más fuerte: la AUH se vuelve a cobrar si el trabajador vuelve a la informalidad, mientras que la pensión dada de baja por un empleo registrado no se recuperaba sin un nuevo trámite y una nueva evaluación. Para el pensionado, pasar a la formalidad era un camino de ida. El régimen cambió después del período estudiado: la Ley de Fortalecimiento, Sostenibilidad y Eficiencia Permanente del Sistema de Discapacidad, sancionada en noviembre de 2026, permite cobrar la pensión con un empleo registrado mientras los ingresos no superen dos salarios mínimos; si los superan, la pensión se suspende y se rehabilita cuando termina el empleo.
- **Voto.** La expansión habría servido para ganar votos donde más se repartieron.

La literatura sobre las PNC por invalidez es principalmente normativa y de política social. Describe una etapa de expansión de la cobertura entre 2003 y 2015 y otra de suspensiones y bajas desde 2016 (Mareño Sempertegui y Britos, 2020), discute la tensión entre protección social y empleo en la definición de la pensión (Danel y Gabrinetti, 2018) y debate si el número de pensiones es excesivo en relación con la población con discapacidad (ACIJ, 2024). La expansión forma parte de un crecimiento más amplio de las pensiones no contributivas en América Latina (Rofman, Apella y Vezza, 2013). No se encontraron estudios cuantitativos sobre su distribución territorial ni sobre su relación con el empleo registrado o el voto.

Buscaremos responder estas preguntas:

- ¿Las PNC por invalidez crecieron donde había más discapacidad o donde había más pobreza?
- ¿Donde más crecieron, cayó más el empleo registrado?
- ¿Donde más crecieron, mejoró más el voto del Frente para la Victoria, el Frente de Todos y Unión por la Patria (en adelante, FdT)?

## 2. Datos y medición

La unidad de análisis es el departamento (partido en Buenos Aires; la Ciudad de Buenos Aires se toma como una unidad). Quedan 505 departamentos de 23 provincias: Tierra del Fuego queda afuera porque sus departamentos cambiaron de código entre los censos. Los links a cada base y al repositorio con las bases procesadas, los dofiles de Stata y los scripts están al final del informe (sección «Bases de datos»).

- **Pensiones (censos 2010 y 2022, INDEC).** El censo pregunta si la persona cobra jubilación o pensión y de qué tipo; se cuenta a quienes cobran *solo* una pensión no contributiva. El censo no distingue la PNC por invalidez de las demás, así que se aproxima con dos exclusiones. Primero, se excluye a las mujeres con 7 hijos o más, que pueden cobrar la pensión a madres de 7 hijos. Segundo, se excluye a quienes declaran un empleo registrado: son el 17% de los pensionados en 2010 y el 8% en 2022 y, como la pensión era incompatible con ese empleo, lo más probable es que sean errores de declaración o pensiones mal clasificadas. La medida principal es la proporción de personas de 18 a 59 años que cumplen estas condiciones; la sección 7 repite el análisis contando a todos los pensionados.
- **Cambio de categoría entre censos.** La pregunta no es idéntica en los dos censos. En 2010 se identifica a quienes cobran solo una pensión no contributiva; en 2022, a quienes cobran solo una pensión «de otro tipo», categoría que incluye a las no contributivas junto con otras. Una parte del aumento 2010-2022 puede deberse a esta diferencia y no a más pensiones. Los efectos fijos de provincia absorben la parte común a cada provincia, pero no las diferencias entre departamentos en la composición de esa categoría.
- **Empleo registrado (censos 2001, 2010 y 2022).** Una persona tiene empleo registrado si está ocupada y es asalariada con descuento jubilatorio o trabaja por cuenta propia y hace sus aportes. Es la definición de formalidad por aportes a la seguridad social que usan Garganta y Gasparini (2015). La medida es la proporción de toda la población de 18 a 64 años con empleo registrado (no de los ocupados), para que no varíe solo por cambios en la participación laboral.
- **Discapacidad (censo 2010).** Personas con alguna dificultad o limitación permanente para ver, oír, caminar, agarrar objetos o entender. Es una medida amplia, que incluye dificultades leves; la pensión exige una incapacidad mucho más severa.
- **Pensionados y discapacidad por edad (censos 2010 y 2022).** Para comparar a los menores con los adultos. La PNC por invalidez también se otorga a menores: son el 17% de quienes cobran solo una PNC en 2010 y el 15% en 2022.
- **Discapacidad y pensiones por región.** Prevalencia de la discapacidad de la Encuesta Nacional de Personas con Discapacidad 2002-2003 (ENDI) y del Estudio Nacional sobre el Perfil de las Personas con Discapacidad 2018, y proporción con certificado de discapacidad en 2018 (INDEC). Las dos encuestas relevan localidades de 5.000 habitantes y más y publican resultados por región, no por departamento. Las PNC por invalidez de 2006 por provincia provienen de la Cuenta de Inversión 2006.
- **Situación de cada departamento en 2001 (censo 2001).** Se usan cinco indicadores, anteriores a la expansión de las PNC: la proporción de la población que vive en hogares con necesidades básicas insatisfechas (NBI); la proporción de adultos de 25 a 59 años con secundario completo (desde los 25 años la mayoría ya concluyó su educación, y hasta los 59 se cubre la edad de trabajar); la proporción de ocupados en el sector agropecuario; la de asalariados del sector público; y la de población rural.
- **Elecciones presidenciales 2003-2023 y de diputados nacionales 2005-2021 (Dirección Nacional Electoral).** Resultados provisorios por mesa, agregados por departamento. Se mide el porcentaje de votos positivos del FdT: Frente para la Victoria (2003-2015), Frente de Todos (2019 y 2021) y Unión por la Patria (2023). En diputados se toma la lista de ese espacio en cada provincia y se usan las elecciones legislativas sin elección presidencial simultánea (2005, 2009, 2013, 2017 y 2021).
- **Pensiones por provincia y año, 2003-2023 (presupuesto).** Los censos dan las PNC solo en 2010 y 2022. Para seguir su expansión año a año se reconstruyó una serie provincial a partir de la ejecución presupuestaria anual (Dirección de Presupuesto, créditos anuales por jurisdicción). De 2018 a 2023 el presupuesto de la Agencia Nacional de Discapacidad separa la actividad de pensiones por invalidez de las demás pensiones no contributivas; de 2003 a 2017 el gasto del programa del Ministerio de Desarrollo Social mezcla todos los tipos, y se estima el peso provincial de la invalidez con dos puntos de anclaje (2006, Cuenta de Inversión; 2019, Agencia Nacional de Discapacidad) interpolados entre sí. La participación de cada provincia se aplica al total nacional de pensiones por invalidez (Mareño Sempertegui y Britos, 2020). En 2017 el gasto de la ANSES figura íntegramente en la Ciudad de Buenos Aires, y en 2005, 2006, 2011 y 2013 la distribución provincial es anómala (casi idéntica a la del año anterior), por lo que esos años se interpolan entre los vecinos. La serie coincide con las participaciones provinciales de los censos (correlación 0,97 en 2010 y 0,98 en 2022).
- **Pensiones por departamento y año.** Cada departamento sigue la serie de su provincia. Hasta 2010, el cambio de cada departamento es proporcional a su nivel de 2010; entre 2010 y 2022, se interpola entre los dos censos con la forma de la serie provincial. Esta aproximación permite medir el crecimiento de las pensiones en el mismo período que cada elección, pero tiene un límite importante: antes de 2010 el crecimiento y el nivel de cada departamento no se pueden separar dentro de una provincia (correlación de 0,9 o más).
- **Shock de demanda censal (Bartik).** La composición sectorial del empleo de cada departamento en 2010, ponderada por el crecimiento nacional de cada sector entre 2010 y 2022 (sin el propio departamento), según la clasificación de nueve grandes sectores: la clasificación de actividades por letra no es comparable entre los dos censos. Se usa para controlar por un posible shock de demanda local de empleo registrado (Goldsmith-Pinkham, Sorkin y Swift, 2020).
- **Elecciones a gobernador por departamento (Datina, CC BY 4.0).** Votos a la lista alineada con el FpV o el FdT en 12 provincias y 29 elecciones desde 2007. Faltan Formosa, Santiago del Estero, Misiones (antes de 2015) y Catamarca: los tribunales electorales publican la elección a gobernador solo como total provincial. Para los períodos de gobernadores claramente peronistas o del FpV (Buenos Aires, Chaco, Entre Ríos, Jujuy, La Pampa, Mendoza, Salta, San Juan y Tucumán) se estima por separado; la codificación del alineamiento es propia y los casos dudosos (Catamarca, Corrientes, Chubut, Río Negro, Tierra del Fuego y Córdoba) se excluyen de esa muestra.

### ¿Por qué no la Encuesta Permanente de Hogares?

La EPH es la fuente habitual para estudiar el empleo registrado, pero para esta pregunta presenta tres limitaciones:

- **Cobertura geográfica.** Solo releva los grandes aglomerados urbanos, y las PNC se concentran en el interior y en las zonas rurales. Según el censo 2022, en la parte urbana de los departamentos que forman los aglomerados de la EPH vive el 66% de la población de 18 a 59 años, pero solo el 51% de los pensionados: la tasa de PNC es 3,6% ahí y 6,7% en el resto del país.
- **Identificación de la pensión.** Hasta 2023 registra un único ingreso por jubilación o pensión, sin distinguir la no contributiva.
- **Tamaño muestral.** Hay pocos pensionados por aglomerado y trimestre, por lo que las estimaciones son imprecisas.

Los censos cubren todos los departamentos del país, incluido el interior donde se concentran las pensiones.

## 3. Estrategia

Se realiza un estudio de heterogeneidad territorial con efectos fijos de provincia y controles. Se comparan departamentos de una misma provincia con distinto crecimiento de las PNC y se estima si el empleo registrado y el voto evolucionaron de manera distinta según ese crecimiento. La especificación tiene cuatro componentes:

- **Diferencias largas.** La variable dependiente es el cambio del empleo registrado entre censos, o del voto entre elecciones, y no su nivel. Así se eliminan las características de cada departamento que no cambian en el tiempo.
- **Efectos fijos de provincia.** La comparación se hace dentro de cada provincia, de modo que los shocks comunes a toda la provincia (su gobierno, su economía, su producto bruto geográfico) no inciden en la estimación.
- **Controles elegidos por un algoritmo.** Se condiciona en las características previas de cada departamento que predicen el resultado o el crecimiento de las pensiones. Para no elegirlas a mano se usa la doble selección con LASSO (Belloni, Chernozhukov y Hansen, 2014): se eligen los controles que predicen el resultado y los que predicen la variable de interés, y la regresión final incluye la unión de ambos.
- **Placebos.** Se estima la misma regresión con el cambio de un período anterior. Si las pensiones explican la asociación, su crecimiento posterior no debería relacionarse con lo ocurrido antes. El placebo de empleo es el cambio 2001-2010. En el voto, el período más limpio es la elección presidencial 2003-2007, cuando las PNC pasaron de 81 mil a 201 mil.

$$\Delta Y_d = \alpha_p + \beta\,\Delta PNC_d + \gamma\,X_d + \varepsilon_d$$

$\Delta Y_d$ es el cambio del empleo registrado o del voto en el departamento d; $\Delta PNC_d$, el crecimiento de las PNC (para el empleo, entre 2010 y 2022; para el voto, en el mismo período que cada par de elecciones), en puntos porcentuales; $\alpha_p$, los efectos fijos de provincia; y $X_d$, los controles elegidos por el algoritmo. β indica cuántos puntos más (o menos) cambió el empleo o el voto en un departamento donde las PNC crecieron un punto más que en otro de su provincia. Las regresiones de empleo se ponderan por la población de 2010 y las de voto por los votos positivos de 2011.

**Selección de controles.** Los candidatos son: pobreza (NBI), educación, peso del sector agropecuario, empleo público y ruralidad de 2001; empleo registrado de 2001 y de 2010; discapacidad de 2010; PNC de 2010 (no en las regresiones de voto, por la razón de la sección 2); población; el voto inicial en las regresiones de voto; y los cuadrados de todos ellos. Primero se descuentan los efectos fijos de provincia. Después se estima un LASSO del resultado y otro de cada variable de interés sobre los candidatos, con la penalidad «rigurosa» de Belloni y otros, recomendada para inferencia y calculada con cargas robustas a heterocedasticidad (comando rlasso de Ahrens, Hansen y Schaffer, 2020). La validación cruzada elige casi todos los candidatos, por lo que no se usa. En el empleo, el algoritmo retiene pobreza, discapacidad, sector agropecuario, educación (al cuadrado) y las PNC de 2010; deja afuera el empleo público y la ruralidad, que formaban parte de la especificación anterior.

**Inferencia.** Los errores estándar se agrupan por provincia. Con solo 23 provincias, los errores agrupados convencionales tienden a subestimar la incertidumbre (Cameron, Gelbach y Miller, 2008), por lo que se informan también p-valores de *wild cluster bootstrap* restringido, con 9.999 repeticiones y pesos de Webb (Webb, 2023; en Stata, el comando boottest de Roodman y otros, 2019). Los p-valores no tienen en cuenta que los controles se eligieron con los mismos datos.

**Por qué no se estima un efecto causal.** Identificar un efecto causal exige una fuente de variación de las PNC que no dependa de cómo venía evolucionando cada departamento: por ejemplo, la apertura de oficinas locales de atención en distintas fechas, las bajas de 2017 o reglas de asignación que cambiaran según un umbral. Se buscó esa variación, pero no hay datos públicos por departamento de altas, bajas ni oficinas, y la norma que regula la pensión es nacional y no cambió de manera distinta entre departamentos. La discapacidad registrada en el censo tampoco sirve como fuente de variación (sección 4).

**Causalidad inversa.** La asociación puede ir en los dos sentidos. La pensión exige no tener ingresos ni empleo registrado: si en un departamento cae el empleo registrado, más personas se vuelven elegibles y las PNC aumentan. Como el crecimiento de las PNC y el cambio del empleo se miden en el mismo período, el diseño no distingue si las pensiones desalientan el empleo registrado o si la pérdida de empleo registrado empuja a pedir la pensión. Se aplicaron cuatro verificaciones: el placebo 2001-2010; la tendencia previa del empleo; el shock de demanda censal (Bartik), que controla por la pérdida de empleo registrado que habría ocurrido por la composición sectorial; y una prueba de falsación por nivel educativo (sección 5). Ninguna identifica la dirección causal. Por eso los resultados se presentan como asociaciones.

## 4. ¿Siguieron las pensiones a la discapacidad o a la pobreza?

Si el reparto siguió la norma, las PNC deberían crecer, y ser más altas, donde había más discapacidad, y la pobreza no debería agregar nada cuando se comparan departamentos con la misma discapacidad. La tabla 1 mide las dos cosas, con las variables en desvíos estándar (la discapacidad y la pobreza están muy correlacionadas, 0,75, así que los coeficientes por punto no se pueden comparar).

| Pensiones no contributivas | Aumento 2010-2022, controles elegidos | Aumento 2010-2022, sin controles | Nivel 2022, controles elegidos |
|---|---|---|---|
| Discapacidad 2010 (por desvío estándar) | 0,18 (0,209) | 0,11 (0,358) | 1,60 (< 0,001) |
| Pobreza, NBI 2001 (por desvío estándar) | 0,33 (0,306) | 1,17 (0,002) | 0,26 (0,558) |

**Tabla 1.** Coeficientes (pp de PNC por desvío estándar de cada variable) y p-valor de wild cluster bootstrap entre paréntesis. Las dos variables entran juntas. Efectos fijos de provincia, ponderado por población, errores agrupados por provincia. Controles elegidos por doble selección con LASSO entre educación, sector agropecuario, empleo público, ruralidad, empleo registrado y población de 2001, y la PNC de 2010 (en el aumento).

La respuesta depende de qué se mida:

- **Nivel de pensiones en 2022.** Entre departamentos de la misma provincia y con los mismos controles, hay más pensionados donde hay más discapacidad (1,6 puntos por desvío estándar), y la pobreza no agrega nada. En este margen, el reparto sigue a la discapacidad.
- **Aumento entre 2010 y 2022.** Sin controles, solo la pobreza se asocia con el aumento (1,2 puntos por desvío estándar; la discapacidad, 0,1). Con los controles que elige el algoritmo, que incluyen el nivel de 2010 y el empleo registrado de 2001, ninguna de las dos es significativa. El nivel de 2010 predice el aumento (0,33 puntos por punto de PNC de 2010, p = 0,001, con la discapacidad y la pobreza en la regresión): los departamentos con más pensiones en 2010, que son también los más pobres y los de mayor discapacidad (correlaciones de 0,68 y 0,57), siguieron creciendo más. El aumento reprodujo la distribución que ya existía, y la discapacidad y la pobreza, muy correlacionadas entre sí (0,75), no agregan información una vez que se descuenta ese punto de partida.

Con esto, la pregunta no tiene una respuesta limpia: no hay evidencia de que el aumento siguiera a la discapacidad, pero tampoco de que siguiera a la pobreza una vez descontado el punto de partida. Las comparaciones siguientes, que son descriptivas, muestran una brecha entre las pensiones y la discapacidad declarada.

La figura 2 compara, departamento por departamento, los pensionados de 2022 con las personas con alguna discapacidad en 2010. En 249 de los 505 departamentos los pensionados superan a quienes en 2010 tenían discapacidad y no cobraban pensión ni tenían empleo registrado. En 14 superan a *todas* las personas de 18 a 59 años con alguna discapacidad declarada, aunque la medida del censo incluye dificultades leves y la pensión exigía una incapacidad de 76% o más: Minas (Córdoba), San Roque (Corrientes), Pilagás (Formosa), Silípica (Santiago del Estero), Feliciano (Entre Ríos), Guasayán (Santiago del Estero), Lavalle (Corrientes), Laishi (Formosa), Patiño (Formosa), Graneros (Tucumán), Copo (Santiago del Estero), Matacos (Formosa), Santa Rosa (Catamarca), General Güemes (Chaco). Casi todos son departamentos rurales con alrededor de 40% de la población en hogares con NBI.

![Figura 2](../figuras/fig2_pnc_discapacidad.png)

**Figura 2.** Pensionados (2022) y personas con alguna discapacidad (2010) de 18 a 59 años, por departamento. Los puntos por encima de la línea tienen más pensionados que personas con discapacidad. Color: terciles de pobreza de 2001.

Dos salvedades: entre 2010 y 2022 aparecen discapacidades nuevas y la población envejece, por lo que la comparación de cantidades es aproximada; y la discapacidad del censo es autodeclarada.

### Discapacidad y pensiones por región

Las encuestas de discapacidad de INDEC no llegan al departamento, pero permiten una comparación descriptiva por región (tabla 1b). En 2002-2003 la discapacidad iba de 6,0% a 8,9% según la región, y el Noreste estaba por debajo del promedio del país (6,6% contra 7,1%); en 2018 iba de 9,0% a 11,0%, con una definición distinta. La proporción de personas con discapacidad que tienen el certificado también es parecida entre regiones (de 31% a 40%). Las pensiones, en cambio, ya en 2006 eran más del triple en el Noreste que en el Gran Buenos Aires, y la diferencia se mantuvo en 2010 y en 2022.

Esta comparación tiene límites importantes: son seis regiones; las encuestas cubren solo localidades de 5.000 habitantes y más, mientras que las pensiones se concentran en zonas rurales; la medida de 2006 usa otra población de referencia que la de los censos; y el dato de la provincia de Buenos Aires se reparte entre dos regiones por imputación. Es compatible con que la brecha regional de pensiones no responda a una brecha de discapacidad, pero no permite medir cuánto se apartó el reparto de la norma.

| Región | Discap. 2002-03 | Discap. 2018 | Con certificado 2018 | PNC 2006 (registro) | PNC 2010 (censo) | PNC 2022 (censo) |
|---|---|---|---|---|---|---|
| Gran Buenos Aires | 6,0 | 10,3 | 31,0 | 0,25 | 1,4 | 2,8 |
| Noroeste | 7,6 | 9,6 | 35,4 | 0,68 | 3,8 | 7,0 |
| Noreste | 6,6 | 10,0 | 34,2 | 0,85 | 5,3 | 9,0 |
| Cuyo | 8,9 | 11,0 | 35,8 | 0,53 | 2,2 | 4,5 |
| Pampeana | 7,9 | 10,3 | 34,2 | 0,28 | 1,9 | 3,6 |
| Patagonia | 6,9 | 9,0 | 39,5 | 0,42 | 1,2 | 2,9 |

**Tabla 1b.** Porcentajes. Discapacidad: población con discapacidad en localidades de 5.000 habitantes y más (2002-03: toda la población, ENDI; 2018: 6 años y más, con mucha dificultad o que no puede hacerlo). Certificado: personas con discapacidad con certificado vigente. PNC 2006: pensiones por invalidez (promedio anual, registro administrativo) cada 100 habitantes de todas las edades; la provincia de Buenos Aires se reparte entre el Gran Buenos Aires y la región Pampeana con la distribución de sus pensionados en el censo 2010 (61% en los 24 partidos). PNC 2010 y 2022: personas de 18 a 59 años que cobran solo una PNC (censos); no son comparables en nivel con 2006. Fuentes: INDEC (2004, 2018), Cuenta de Inversión 2006 y censos.

A nivel nacional, la ENDI encontró que en 2002-2003 solo el 7,2% de las personas con discapacidad cobraba una pensión por su discapacidad; en el censo 2010, el 23,7% cobraba una PNC por invalidez (INDEC, 2006 y 2014, citados por Mareño Sempertegui y Britos, 2020). Las dos fuentes miden la discapacidad de manera distinta, por lo que la comparación es solo orientativa.

### Los menores como comparación

En los menores no hay pensión a madres de 7 hijos ni empleo, así que quien cobra solo una PNC es casi con seguridad un pensionado por invalidez. Entre los menores de 6 a 17 años, las PNC pasaron de 1,9% en 2010 a 2,7% en 2022. Ese aumento (regresión descriptiva, sin selección de controles) también se asocia con la pobreza y no con la discapacidad infantil (0,020 por punto de NBI, p = 0,002; discapacidad 0,015, p = 0,660), pero con una magnitud reducida: un desvío de pobreza equivale a 0,19 puntos, sobre un aumento medio de 0,8.

La diferencia con los adultos está en la relación entre pensionados y personas con discapacidad (tabla 1c). En los adultos se duplica al pasar de los departamentos menos pobres a los más pobres; en los menores casi no cambia. En los 14 departamentos con más pensionados adultos que adultos con discapacidad, la relación en los menores es 0,50, igual que en el resto del país (0,49). La desviación respecto de la norma parece concentrarse en la pensión de adultos en edad de trabajar. Sin embargo, dentro de cada provincia la brecha entre adultos y menores crece con la pobreza pero no es significativa (p = 0,149): el contraste es sobre todo entre provincias.

| Pobreza 2001 (terciles de NBI) | Adultos 18-59 | Menores 6-17 |
|---|---|---|
| Baja | 0,30 | 0,47 |
| Media | 0,37 | 0,51 |
| Alta | 0,61 | 0,52 |

**Tabla 1c.** Pensionados en 2022 por cada persona con alguna discapacidad en 2010, en el mismo grupo de edad. Promedio de los departamentos de cada tercil, ponderado por población.

### Crecimiento no explicado por los indicadores previos

Como ejercicio complementario, un modelo de aprendizaje automático (bosque aleatorio) predice el aumento de PNC de cada departamento a partir de su discapacidad, pobreza, educación, estructura productiva, ruralidad, empleo registrado y PNC previas. Cada departamento se predice con un modelo que no lo usó para entrenarse (validación cruzada), y la diferencia entre el aumento observado y el predicho es el crecimiento no explicado. El modelo explica el 61% de la variación. Ese residuo no mide irregularidades: incluye errores de medición y todo lo que los indicadores no captan, como la capacidad administrativa local o el acceso a la certificación médica. El crecimiento no explicado se concentra en pocas provincias, sobre todo Santiago del Estero (1,9 puntos más de lo predicho), San Luis y Catamarca, y no se relaciona con el voto al FdT de 2007, ni entre provincias (correlación −0,01) ni entre departamentos de una misma provincia (p = 0,64). Los datos no permiten identificar qué lo explica.

## 5. PNC y empleo registrado

Comparando departamentos de la misma provincia y con controles elegidos por el algoritmo, donde más crecieron las PNC el empleo registrado cayó más: **−1,42 puntos por cada punto de PNC** (p = 0,004; wild bootstrap p = 0,001). La tabla 2 muestra esta estimación y las verificaciones de robustez que se aplicaron con la misma selección de controles.

| Análisis | Coeficiente | p | p (wild) | N |
|---|---|---|---|---|
| Principal, 2010-2022 | −1,42 | 0,004 | 0,001 | 505 |
| Placebo, empleo 2001-2010 | 0,64 | 0,274 | 0,370 | 505 |
| Con la tendencia 2001-2010 como candidata | −0,66 | < 0,001 | < 0,001 | 505 |
| Con todos los pensionados no contributivos | −0,68 | 0,019 | 0,004 | 505 |
| Con el shock de demanda censal (Bartik) | −0,88 | 0,001 | 0,002 | 505 |
| Pensiones a menores (6-17) como exposición | −1,51 | < 0,001 | 0,010 | 505 |
| Hasta secundario incompleto | −0,80 | 0,005 | 0,001 | 505 |
| Secundario completo a universitario incompleto | −0,55 | 0,001 | 0,001 | 493 |
| Universitario completo | −0,73 | 0,030 | 0,049 | 337 |
| Brecha baja educación − universitarios, sobre población | −0,61 | 0,455 | 0,712 | 337 |
| Brecha baja educación − universitarios, sobre ocupados | −1,03 | 0,235 | 0,396 | 337 |

**Tabla 2.** Coeficiente de ΔPNC sobre el cambio del empleo registrado 2010-2022 (pp). Efectos fijos de provincia, ponderado por población de 2010, errores agrupados por provincia; los controles de cada fila los elige la doble selección con LASSO. Las filas por nivel educativo y la brecha usan solo departamentos con al menos 200 personas del grupo en 2010 (el empleo registrado se mide sobre la población de 18 a 64 años de cada grupo; la brecha es el cambio del grupo de baja educación menos el de universitarios).

![Figura 3](../figuras/fig3_empleo.png)

**Figura 3.** Cambio del empleo registrado (2010-2022) y cambio de las PNC, una vez descontados los efectos fijos de provincia y los controles elegidos. Cada punto agrupa un 5% de la población; la recta tiene la pendiente de la regresión.

**Tendencias previas.** El placebo no encuentra una asociación significativa entre el aumento posterior de las PNC y el cambio del empleo registrado entre 2001 y 2010 (0,64; p = 0,274; wild bootstrap p = 0,370). Esto no demuestra que no hubiera tendencias previas distintas: el coeficiente es positivo y de magnitud considerable, y un solo período previo de nueve años tiene poca capacidad para detectarlas. No es posible comparar varios períodos previos porque el censo es la única fuente con empleo registrado por departamento antes de 2010: la serie de puestos de trabajo registrados por departamento del CEP XXI comienza en 2014, cuando la expansión ya estaba avanzada. Con la tendencia 2001-2010 entre los controles el coeficiente baja a −0,66 y sigue siendo significativo.

**Shock de demanda.** Una explicación alternativa es que los departamentos con más pensiones sean los que sufrieron un shock negativo de empleo registrado. El shock de demanda censal (composición sectorial de 2010 por el crecimiento nacional de cada sector) no predice el aumento de las PNC (p = 0,40); al incluirlo entre los candidatos, el coeficiente baja de −1,42 a −0,88 pero sigue siendo significativo.

**Pensiones a menores.** En los menores no hay pensión a madres de 7 hijos ni empleo, y la incompatibilidad con el empleo registrado no los alcanza. Se las usa como medida de la intensidad local con que se otorgan las pensiones, bajo el supuesto de que no responde a la caída del empleo de los adultos. Usadas como exposición, la asociación con el empleo registrado de adultos es de −1,51 (wild bootstrap p = 0,010). Esto no prueba que el efecto sea causal: una mayor intensidad de otorgamiento y menos empleo registrado pueden tener una causa común.

**Falsación por nivel educativo.** Si el resultado fuera un desincentivo de quienes pueden cobrar la pensión, debería ser más fuerte entre las personas de baja educación, que son las que acceden a ella, que entre los universitarios, que casi no la cobran. El empleo registrado cae en los tres grupos (−0,80, −0,55 y −0,73), y la brecha entre baja educación y universitarios tiene el signo esperado pero no se distingue de cero (−0,61 sobre población; −1,03 sobre ocupados). La prueba tiene poca potencia: en 2010 el departamento mediano tenía 417 universitarios de 18 a 64 años, 168 de los 505 departamentos tenían menos de 200 y el cuestionario ampliado del censo 2010 es una muestra en las localidades de 50.000 habitantes o más. Con otros umbrales de tamaño la brecha va de −1,0 a −3,6 con errores muy grandes. La falsación no confirma el desincentivo, pero tampoco lo descarta. Tampoco permite decir que la caída sea una característica general de los departamentos con más pensiones.

La magnitud del resultado depende de los controles (sección 7): con los cinco controles fijos de 2001 es −0,98; sin controles de 2001, −2,01; con pobreza y educación como únicos controles baja a −0,38. El signo negativo se repite en todas las especificaciones. Por la causalidad inversa descripta en la sección 3, el resultado no permite afirmar que las pensiones redujeron el empleo registrado.

## 6. PNC y voto

El voto se mide en cada par de elecciones. Para cada una, la variable explicativa es el crecimiento de las PNC en el mismo período (serie anual de la sección 2) y no el aumento 2010-2022. Si la expansión generó apoyo, la asociación debería aparecer en los años de mayor crecimiento y no antes ni después.

| Cambio del voto al FdT | Coeficiente | p | p (wild) | N |
|---|---|---|---|---|
| Presidente 2003 → 2007 (placebo) | 0,60 | 0,667 | 0,678 | 503 |
| Presidente 2007 → 2011 (inicio) | 0,34 | 0,512 | 0,523 | 504 |
| Presidente 2011 → 2015 | 0,43 | 0,218 | 0,234 | 504 |
| Presidente 2015 → 2019 | −1,50 | 0,009 | 0,404 | 505 |
| Presidente 2019 → 2023 | −0,50 | 0,681 | 0,690 | 505 |
| Diputados 2005 → 2009 (inicio) | −1,38 | 0,290 | 0,418 | 458 |
| Diputados 2009 → 2013 | 1,30 | 0,013 | 0,015 | 485 |
| Diputados 2013 → 2017 | −1,51 | 0,324 | 0,335 | 499 |
| Diputados 2017 → 2021 | −1,73 | 0,435 | 0,481 | 502 |

**Tabla 3.** Variable dependiente: cambio del porcentaje de votos positivos del FdT (pp). Variable explicativa: crecimiento de las PNC entre las dos elecciones (pp de la población de 18 a 59 años). Controles elegidos por doble selección con LASSO, entre los candidatos de la sección 3 y el voto inicial. Efectos fijos de provincia, ponderado por votos positivos de 2011. p: errores agrupados por provincia; p (wild): wild cluster bootstrap restringido, 9.999 repeticiones, pesos de Webb. «Inicio»: períodos que incluyen el comienzo de la expansión.

![Figura 4](../figuras/fig4_voto.png)

**Figura 4.** Cambio del voto al FdT a diputados (2009-2013) y crecimiento de las PNC en el mismo período, una vez descontados los efectos fijos de provincia y los controles elegidos.

El único resultado significativo con wild bootstrap es el de diputados 2009-2013, que coincide con los años de mayor expansión (de 372.715 pensiones en 2009 a 917.394 en 2013, según los registros): 1,30 puntos de voto al FdT por cada punto de PNC (wild p = 0,015). Las presidenciales no muestran asociación significativa en ningún período.

**Posible falso positivo.** Se estiman nueve comparaciones electorales, siete de ellas posteriores al inicio de la expansión. Si no hubiera ninguna asociación real, la probabilidad de encontrar por azar al menos un p-valor menor a 0,05 entre siete comparaciones sería de alrededor del 30%. Con la corrección de Bonferroni (0,05/7 ≈ 0,007) ningún resultado es significativo. El hecho de que el que sobresale caiga en los años de mayor expansión es coherente con un efecto, pero la evidencia es débil. El período 2015-2019 tiene un coeficiente significativo con errores agrupados (−1,50) que desaparece con wild bootstrap (p = 0,404).

![Figura 5](../figuras/fig5_coeficientes.png)

**Figura 5.** Coeficiente de ΔPNC e intervalo de confianza del 95% (errores agrupados por provincia), con controles elegidos por doble selección. A: empleo registrado. B: voto presidencial al FdT. C: voto al FdT a diputados.

### Stock y crecimiento

Es posible que el crecimiento de las pensiones actúe en el corto plazo y el stock acumulado, en el largo plazo: el agradecimiento por la pensión recibida, o el temor a perderla, dependería de cuántas haya, y el entusiasmo del momento, de cuánto aumentaron. La tabla 4 estima los dos a la vez: la variable dependiente es el voto de la elección contra la primera de la serie (2003, o 2005 en diputados), y se incluyen el stock de pensiones al inicio del período y el crecimiento durante el período.

| Elección | Stock | Crecimiento |
|---|---|---|
| Presidente 2011 | −1,09 (0,576) | 1,00 (0,302) |
| Presidente 2015 | 0,68 (0,064) | 0,37 (0,550) |
| Diputados 2013 | −0,08 (0,901) | 1,19 (0,132) |

**Tabla 4.** Coeficiente y p-valor de wild cluster bootstrap entre paréntesis. Todas las provincias, 23 grupos (22 en diputados). Controles elegidos por doble selección.

Antes de 2010, el stock y el crecimiento de cada departamento no se pueden separar (correlación de 0,9 en 2011), de modo que el resultado de 2011 no es interpretable. En 2015, que ya permite distinguirlos (correlación de 0,6), el stock se asocia positivamente con el voto (0,68; wild p = 0,064) y el crecimiento no; en diputados 2013, ocurre lo contrario. Es un patrón compatible con la hipótesis, pero ninguno de los coeficientes es significativo al 5% con wild bootstrap.

### Gobernador: una estimación por provincia y elección

En las elecciones provinciales el voto puede depender del gobernador, que es quien administra el vínculo con los pensionados, y no solo del gobierno nacional. Por eso se miden las elecciones a gobernador donde el gobierno provincial era claramente peronista o del FpV. Como cada provincia tiene un gobernador, un sistema de punteros y una historia distintos, cada elección se estima por separado, comparando departamentos dentro de la provincia, sin agrupar. La variable dependiente es el cambio del voto a la lista alineada con el FpV o el FdT respecto de la elección anterior, y la explicativa, el crecimiento de las PNC en ese intervalo (y el stock inicial, desde 2011). Los 29 resultados se resumen con un meta-análisis de efectos aleatorios (DerSimonian y Laird, 1986) y, para evitar que las elecciones de una misma provincia pesen más, con un conteo por provincia.

| Muestra | Estimaciones | Modelo simple | Con controles elegidos |
|---|---|---|---|
| Todas | 29 | 2,15 (< 0,001); 23 positivas | 1,09 (0,087); 18 positivas |
| Gobernador PJ-FpV | 16 | 3,18 (< 0,001); 16 positivas | 1,73 (0,001); 12 positivas |
| PJ-FpV sin Buenos Aires | 13 | 3,24 (< 0,001); 13 positivas | 1,95 (< 0,001); 10 positivas |
| Sin gobernador PJ-FpV | 13 | 0,81 (0,292); 7 positivas | −0,69 (0,634); 6 positivas |

**Tabla 5.** Media del coeficiente de crecimiento de las PNC (efectos aleatorios), p-valor y cantidad de estimaciones positivas. Modelo simple: crecimiento y voto inicial. Con controles elegidos: doble selección con LASSO, con el stock desde 2011. Errores robustos (HC3) en cada provincia.

![Figura 6](../figuras/fig6_gobernador.png)

**Figura 6.** Estadístico t del coeficiente de crecimiento de las PNC en cada provincia y elección a gobernador (modelo con controles elegidos). Las líneas punteadas marcan ±1,96.

Donde el gobernador era peronista o del FpV, las estimaciones son sistemáticamente positivas: las 16 con el modelo simple y 12 de 16 con los controles elegidos, y no dependen de Buenos Aires. Donde no, el promedio no se distingue de cero. Por provincia, las nueve provincias PJ-FpV tienen signo positivo con el modelo simple, y seis con los controles elegidos (el promedio de los estadísticos t, que trata a cada provincia como una observación, es significativo: p = 0,004 y p = 0,024). Estos resultados son más claros que los de las elecciones nacionales, pero tienen tres límites: el conjunto de provincias depende de una codificación propia del alineamiento y de los datos disponibles; antes de 2010, el «crecimiento» de cada departamento es proporcional a su nivel de 2010 dentro de la provincia, de modo que esos períodos miden sobre todo el stock; y los controles elegidos reducen a la mitad el coeficiente, de modo que parte de la asociación puede reflejar que los departamentos con más pensiones son también los más pobres.

Por el contrario, en las elecciones nacionales la asociación no es más fuerte donde gobernaba un aliado. Con controles fijos, en diputados 2009-2013 el coeficiente es de 1,27 en las provincias no alineadas (wild p = 0,017; 7 provincias) y de 1,22 en las alineadas (wild p = 0,084; 15 provincias); en la presidencial 2011-2015, de 1,15 (wild p = 0,031) en las no alineadas y de 0,39 (wild p = 0,34) en las alineadas. Los datos no permiten contrastar formalmente la hipótesis de los punteros.

Si el oficialismo retuvo más votos donde crecieron las pensiones, eso sería compatible con clientelismo, pero también con voto retrospectivo: los votantes premian una política que los benefició. Los estudios sobre transferencias condicionadas en América Latina encuentran que aumentan el apoyo al oficialismo (De La O, 2013; Araújo, 2021). Este diseño no permite distinguir entre las dos explicaciones.

## 7. Robustez

La especificación anterior incluía efectos fijos de provincia, el nivel inicial de la variable (empleo registrado de 2010, o voto al FdT en la elección inicial) y cinco controles fijos de 2001: proporción en hogares con NBI, con secundario completo, de ocupados agropecuarios, de asalariados públicos y de población rural; en las regresiones de voto se agregaban las PNC y el empleo registrado de 2010, y la explicativa era el aumento 2010-2022. La tabla 6 repite los resultados cambiando, de a una, esas decisiones, junto a la especificación principal. Cada columna responde a una pregunta:

- **Principal.** Controles elegidos por doble selección; para el voto, crecimiento en el mismo período. Es la especificación de las secciones 5 y 6.
- **Controles fijos.** Los cinco controles de 2001, el nivel inicial, y para el voto, el aumento 2010-2022.
- **Sin controles de 2001.** ¿Qué ocurre si solo se compara dentro de provincia y con el nivel de partida?
- **Solo NBI** y **NBI y educación.** ¿Cuál de los controles de 2001 mueve el coeficiente?
- **Todos los pensionados.** En el censo, una parte de quienes dicen cobrar solo una PNC declara a la vez un empleo registrado, algo incompatible con la pensión (17% de los pensionados en 2010 y 8% en 2022). La medida principal los excluye. Esta columna los incluye.
- **Double machine learning** (Chernozhukov y otros, 2018). Un bosque aleatorio predice, a partir de los controles, el cambio del empleo (o del voto) y el aumento de las PNC; después se estima la relación entre lo que cada uno no logra predecir (validación cruzada en 5 partes, dentro de cada provincia).

| Resultado | Principal | Controles fijos | Sin controles 2001 | Solo NBI | NBI y educación | Todos los pensionados | Double ML |
|---|---|---|---|---|---|---|---|
| Empleo 2010-22 | −1,42 (0,004) | −0,98 (0,004) | −2,01 (< 0,001) | −0,61 (0,001) | −0,38 (0,057) | −0,73 (0,004) | −1,13 (< 0,001) |
| Placebo empleo 2001-10 | 0,64 (0,274) | 0,74 (0,214) | 0,25 (0,453) | 0,17 (0,573) | 0,20 (0,530) | 0,29 (0,412) | 0,70 (0,154) |
| Empleo con tendencia previa | −0,66 (< 0,001) | −0,72 (< 0,001) | −0,75 (< 0,001) | −0,45 (0,003) | −0,47 (0,007) | −0,56 (< 0,001) | — |
| FdT presidente 2011-15 | 0,43 (0,218) | 0,42 (0,051) | 0,79 (0,003) | 0,67 (0,002) | 0,72 (0,001) | 0,28 (0,197) | 0,34 (0,156) |
| FdT diputados 2009-13 | 1,30 (0,013) | 1,34 (0,014) | 1,52 (< 0,001) | 1,67 (0,002) | 1,49 (0,011) | 1,16 (0,014) | 0,97 (0,013) |

**Tabla 6.** Coeficiente de ΔPNC y p-valor (errores agrupados por provincia). En la columna principal, la explicativa del voto es el crecimiento en el mismo período; en las demás, el aumento 2010-2022. Double ML: script src/48_ml_robustez.py; no se estima con tendencia previa.

En el empleo registrado, el signo negativo se repite en todas las columnas, con magnitudes de −0,4 a −2,0; es significativo al 5% en todas salvo con NBI y educación (p = 0,057). El placebo no es significativo en ninguna columna. La asociación con el voto a diputados 2009-2013 tiene el mismo signo en todas (de 1,0 a 1,7). La presidencial de 2011-2015 es la más frágil: no es significativa con los controles elegidos, ni con wild bootstrap en ninguna especificación.

## 8. Qué dice y qué no dice la evidencia

- **Reparto:** la respuesta depende de qué se mida. En el nivel de 2022, las pensiones son más altas donde hay más discapacidad, no donde hay más pobreza. En el aumento 2010-2022, con los controles elegidos, no se asocia con ninguna de las dos y hay una brecha entre pensionados y discapacidad declarada (en 249 departamentos los pensionados superan a los elegibles de 2010). Los datos no permiten decir si en cada caso hubo irregularidades.
- **Empleo:** donde más crecieron las PNC cayó más el empleo registrado (−1,42; wild p = 0,001), también con la tendencia previa, con todos los pensionados, con el shock de demanda censal y usando las pensiones a menores como exposición. La falsación por nivel educativo tiene poca potencia: no confirma el desincentivo ni lo descarta. La magnitud es sensible a los controles, el placebo no descarta tendencias previas distintas y la relación puede ir en los dos sentidos.
- **Voto:** la evidencia es débil en las elecciones nacionales y más clara en las provinciales. En diputados 2009-2013, el período de mayor expansión, hay una asociación positiva (1,30; wild p = 0,015) que no resiste la corrección por comparaciones múltiples; las presidenciales no muestran asociación. En las elecciones a gobernador, las estimaciones son positivas donde gobernaba el peronismo o el FpV (las nueve provincias con el modelo simple, seis con los controles elegidos), y no donde no. El stock y el crecimiento no se pueden separar antes de 2010, y desde entonces ninguno de los dos es significativo con wild bootstrap.
- **Límites:** son asociaciones, sin una dirección causal identificada, porque no hay datos públicos que permitan aislar una variación de las PNC ajena a la evolución de cada departamento (sección 3); la PNC departamental anual es una aproximación a partir de la serie provincial; la categoría censal de la pensión cambia entre 2010 y 2022; la discapacidad y la pensión del censo son autodeclaradas; los controles se eligieron con los mismos datos; faltan Formosa, Santiago del Estero, Misiones y Catamarca en el voto a gobernador; y los resultados de gobernador dependen de una codificación propia del alineamiento.

## Bases de datos

- Censos 2001, 2010 y 2022 (INDEC), microdatos en formato abierto: [github.com/pachadotdev/redatam-microdata (versión 2.0.2)](https://github.com/pachadotdev/redatam-microdata/releases/tag/2.0.2).
- Elecciones presidenciales 2003-2019 y de diputados 2005-2017, resultados por mesa: [github.com/PoliticaArgentina/data_warehouse](https://github.com/PoliticaArgentina/data_warehouse/tree/master/electorAr/data/escrutinios_provisorios).
- Elecciones legislativas 2021, resultados por mesa (Dirección Nacional Electoral): [datos.gob.ar/dataset/interior-resultados-provisionales-elecciones-2021](https://datos.gob.ar/dataset/interior-resultados-provisionales-elecciones-2021).
- Elección presidencial 2023, resultados por mesa: [github.com/cnavarreteliz/atlas-elections-data](https://github.com/cnavarreteliz/atlas-elections-data/blob/main/data_output/Argentina/2023_first_round_polling_station.csv.gz).
- Encuesta Nacional de Personas con Discapacidad 2002-2003 (INDEC, *Aquí se cuenta* 14): [indec.gob.ar/micro_sitios/webcenso/aquisecuenta/aqui14.pdf](https://www.indec.gob.ar/micro_sitios/webcenso/aquisecuenta/aqui14.pdf).
- Estudio Nacional sobre el Perfil de las Personas con Discapacidad 2018 (INDEC): [indec.gob.ar/ftp/cuadros/poblacion/estudio_discapacidad_12_18.pdf](https://www.indec.gob.ar/ftp/cuadros/poblacion/estudio_discapacidad_12_18.pdf).
- Pensiones no contributivas por provincia, 2006 (Cuenta de Inversión 2006, Ministerio de Desarrollo Social): [economia.gob.ar/hacienda/cgn/cuenta/2006/tomoii/16jur85.htm](https://www.economia.gob.ar/hacienda/cgn/cuenta/2006/tomoii/16jur85.htm).
- Ejecución presupuestaria anual de la Administración Nacional (Dirección de Presupuesto), una base por año: `dgsiaf-repo.mecon.gob.ar/repository/pa/datasets/AAAA/credito-anual-AAAA.zip` (reemplazar AAAA por el año, 2003-2023).
- Elecciones a gobernador por departamento (Datina, CC BY 4.0): [github.com/germanargsmart/datina](https://github.com/germanargsmart/datina).
- Bases procesadas, dofiles y scripts: [github.com/santimsoler/PNC-efectos-sobre-empleo-y-electorales](https://github.com/santimsoler/PNC-efectos-sobre-empleo-y-electorales).

## Referencias

- ACIJ (2024). *Pensiones por discapacidad. Algunos aportes a la discusión pública*. Asociación Civil por la Igualdad y la Justicia.
- Ahrens, A., Hansen, C. B. y Schaffer, M. E. (2020). lassopack: Model selection and prediction with regularized regression in Stata. *The Stata Journal*, 20(1), 176-235.
- Araújo, V. (2021). Do anti-poverty policies sway voters? Evidence from a meta-analysis of Conditional Cash Transfers. *Research & Politics*, 8.
- Belloni, A., Chernozhukov, V. y Hansen, C. (2014). Inference on treatment effects after selection among high-dimensional controls. *The Review of Economic Studies*, 81(2), 608-650.
- Cameron, A. C., Gelbach, J. B. y Miller, D. L. (2008). Bootstrap-based improvements for inference with clustered errors. *The Review of Economics and Statistics*, 90(3), 414-427.
- Chernozhukov, V., Chetverikov, D., Demirer, M., Duflo, E., Hansen, C., Newey, W. y Robins, J. (2018). Double/debiased machine learning for treatment and structural parameters. *The Econometrics Journal*, 21(1), C1-C68.
- Danel, P. M. y Gabrinetti, M. A. (2018). Pensiones no contributivas y personas en situación de discapacidad: tensiones entre protección social y capacitismo. Repositorio Institucional CONICET.
- De La O, A. L. (2013). Do Conditional Cash Transfers Affect Electoral Behavior? Evidence from a Randomized Experiment in Mexico. *American Journal of Political Science*, 57(1), 1-14.
- DerSimonian, R. y Laird, N. (1986). Meta-analysis in clinical trials. *Controlled Clinical Trials*, 7(3), 177-188.
- Garganta, S. y Gasparini, L. (2015). The impact of a social program on labor informality: The case of AUH in Argentina. *Journal of Development Economics*, 115, 99-110.
- Goldsmith-Pinkham, P., Sorkin, I. y Swift, H. (2020). Bartik instruments: What, when, why, and how. *American Economic Review*, 110(8), 2586-2624.
- INDEC (2004). Primeros resultados de la Encuesta Nacional de Personas con Discapacidad, 2002-2003. *Aquí se cuenta*, 14.
- INDEC (2006). *Principales resultados de la primera Encuesta Nacional de Personas con Discapacidad (ENDI) complementaria del Censo 2001*. Serie Estudios, 42.
- INDEC (2014). *Censo Nacional de Población, Hogares y Viviendas 2010. Censo del Bicentenario. Población con dificultad o limitación permanente*. Serie C.
- INDEC (2018). *Estudio Nacional sobre el Perfil de las Personas con Discapacidad. Resultados definitivos 2018*.
- Mareño Sempertegui, M. y Britos, N. (2020). Transformaciones normativas recientes en el derecho a la seguridad social de las personas con discapacidad en Argentina. *GAPP. Gestión y Análisis de Políticas Públicas*, 24, 86-105.
- Ministerio de Economía. *Cuenta de Inversión 2006*, Tomo II, Jurisdicción 85: Ministerio de Desarrollo Social.
- Rofman, R., Apella, I. y Vezza, E. (eds.) (2013). *Más allá de las pensiones contributivas. Catorce experiencias en América Latina*. Banco Mundial.
- Roodman, D., Nielsen, M. Ø., MacKinnon, J. G. y Webb, M. D. (2019). Fast and wild: Bootstrap inference in Stata using boottest. *The Stata Journal*, 19(1), 4-60.
- Webb, M. D. (2023). Reworking wild bootstrap-based inference for clustered errors. *Canadian Journal of Economics*, 56(3), 839-858.

## Normativa

- Ley 13.478, artículo 9 (pensiones a la vejez y por invalidez).
- Decreto 432/1997, reglamentario del artículo 9 de la Ley 13.478.
- Decreto 843/2024, modificatorio del Decreto 432/1997.
- Ley de Fortalecimiento, Sostenibilidad y Eficiencia Permanente del Sistema de Discapacidad (sancionada el 19 de noviembre de 2026).

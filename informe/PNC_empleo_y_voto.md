# Pensiones no contributivas por invalidez: ¿menos empleo registrado y más votos?

Evidencia por departamento con los censos 2001, 2010 y 2022 y las elecciones nacionales y provinciales 2003-2023  
Lic. Santiago Martínez Soler · Desarrollo Económico Aplicado · Maestría en Economía Aplicada (FCE-UBA)  
Datos y código: [github.com/santimsoler/PNC-efectos-sobre-empleo-y-electorales](https://github.com/santimsoler/PNC-efectos-sobre-empleo-y-electorales)

## 1. Introducción

Las pensiones no contributivas (PNC) por invalidez, creadas por el artículo 9 de la Ley 13.478 y reglamentadas por el Decreto 432/97, se pagan a personas sin cobertura previsional ni ingresos suficientes que tienen una incapacidad total y permanente. En el período estudiado la incapacidad se presumía total cuando reducía la capacidad laborativa en 76% o más (el Decreto 843/2024 bajó el umbral a 66%), y la pensión era incompatible con un empleo registrado: quien conseguía uno perdía la pensión y, para recuperarla, debía iniciar un nuevo trámite y pasar por una nueva evaluación. Hubo intentos de hacerla compatible con el trabajo, pero sin un sustento legal estable: el Decreto 566/2023 permitió cobrarla con un empleo registrado por debajo de un tope de ingresos y el Decreto 843/2024 volvió a la incompatibilidad; la ley de emergencia en discapacidad de 2025 la restableció hasta dos salarios mínimos, con vigencia hasta diciembre de 2026. Recién la Ley 27.829 (sancionada el 19 de noviembre de 2026 y publicada el 16 de diciembre) la establece de forma permanente: por encima de dos salarios mínimos la pensión se suspende y, cuando el ingreso baja o termina el empleo, puede rehabilitarse de inmediato, sin un nuevo trámite.

Según los registros administrativos, las PNC por invalidez pasaron de 80.593 en 2003 a 504.946 en 2010 y a 1.058.835 en 2015; el mayor aumento ocurrió entre 2009 y 2013 (Mareño Sempertegui y Britos, 2020). En los censos, la proporción de personas de 18 a 59 años que cobra solo una PNC pasó de 2,2% en 2010 a 4,2% en 2022. La expansión fue muy desigual (figura 1): en 2022 la proporción va de 1,3% en la Ciudad de Buenos Aires a 11,1% en Formosa y Santiago del Estero, y entre departamentos, de 1,2% a 24,9%.

![Figura 1](../figuras/fig1_pnc_provincias.png)

**Figura 1.** Proporción de personas de 18 a 59 años que cobran solo una pensión no contributiva, por provincia (sin las mujeres con 7 hijos o más y sin quienes declaran un empleo registrado). Fuente: censos 2010 y 2022 (INDEC).

En el debate público circulan tres críticas a esta expansión. La primera es que las pensiones se habrían repartido más por la situación social de cada lugar que por la incapacidad, que es el requisito legal. La segunda es que desalentarían el empleo registrado, entendido como el empleo con aportes a la seguridad social. Garganta y Gasparini (2015) estudian un desincentivo de este tipo para la Asignación Universal por Hijo; en las PNC sería más fuerte, porque la AUH se recupera si el trabajador vuelve a la informalidad, mientras que la pensión dada de baja por un empleo registrado no se recuperaba, hasta la ley de 2026, sin un nuevo trámite y una nueva evaluación. La tercera es que la expansión habría servido para ganar votos.

La literatura sobre las PNC por invalidez es principalmente normativa: describe la expansión de 2003-2015 y las bajas posteriores (Mareño Sempertegui y Britos, 2020), discute la tensión entre protección social y empleo (Danel y Gabrinetti, 2018) y debate si el número de pensiones es excesivo (ACIJ, 2024), en el marco del crecimiento de las pensiones no contributivas en América Latina (Rofman, Apella y Vezza, 2013). No se encontraron estudios cuantitativos sobre su distribución territorial ni sobre su relación con el empleo registrado o el voto. Este trabajo busca responder tres preguntas:

1. ¿Las PNC por invalidez son más altas y crecieron más donde había más personas con dificultades o donde había más pobreza?
2. ¿Donde más crecieron, cayó más el empleo registrado?
3. ¿Donde más crecieron, mejoró más el voto del Frente para la Victoria, el Frente de Todos y Unión por la Patria (en adelante, FdT)?

## 2. Datos y estrategia

La unidad de análisis es el departamento (partido en Buenos Aires; la Ciudad de Buenos Aires como una unidad): 505 departamentos de 23 provincias. Tierra del Fuego queda afuera porque sus departamentos cambiaron de código entre censos. Los links a cada base están al final del informe.

- **Pensiones (censos 2010 y 2022).** Personas de 18 a 59 años que cobran *solo* una pensión no contributiva. El censo no distingue la pensión por invalidez, así que se excluye a las mujeres con 7 hijos o más (pensión a madres de 7 hijos) y a quienes declaran un empleo registrado, incompatible con la pensión (17% de los pensionados en 2010 y 8% en 2022). La categoría censal cambia entre 2010 y 2022: en 2022 la pensión no contributiva queda dentro de «otro tipo», por lo que parte del aumento puede deberse a la pregunta.
- **Empleo registrado (censos 2001, 2010 y 2022).** Ocupados asalariados con descuento jubilatorio o por cuenta propia con aportes, como proporción de toda la población de 18 a 64 años: es la definición de formalidad por aportes de Garganta y Gasparini (2015).
- **Personas con alguna dificultad (censo 2010).** El censo pregunta si la persona tiene alguna dificultad o limitación permanente para ver (aun con anteojos), oír, caminar, agarrar objetos o entender. No es una medida de incapacidad laboral: incluye dificultades leves, mientras que la pensión exige una incapacidad de 76% o más. Además, quienes ya cobraban la pensión en 2010 casi con seguridad declaran la dificultad, de modo que la proporción total contiene en parte a los propios pensionados. Por eso la medida principal es la proporción de personas de 18 a 59 años **con alguna dificultad y sin jubilación ni pensión**, calculada con los microdatos (sección 3).
- **Situación de cada departamento en 2001.** Pobreza (proporción de la población en hogares con necesidades básicas insatisfechas, NBI), adultos de 25 a 59 años con secundario completo, ocupados agropecuarios, asalariados públicos y población rural, todos anteriores a la expansión.
- **Elecciones.** Presidenciales 2003-2023 y de diputados nacionales 2005-2021 (resultados por mesa de la Dirección Nacional Electoral, agregados por departamento): porcentaje de votos positivos del FdT. Elecciones a gobernador por departamento de Datina (12 provincias, 29 elecciones desde 2007).
- **Pensiones por provincia y año, 2003-2023.** Los censos dan las PNC solo en 2010 y 2022. Para medir el crecimiento en el mismo período que cada elección se reconstruyó una serie provincial con la ejecución presupuestaria anual y la Cuenta de Inversión 2006, aplicada al total nacional de pensiones por invalidez (correlación con las participaciones provinciales de los censos: 0,97 en 2010 y 0,98 en 2022). Cada departamento sigue la serie de su provincia: antes de 2010, en proporción a su nivel de 2010; entre 2010 y 2022, interpolando entre censos. Antes de 2010, por lo tanto, el nivel y el crecimiento de un departamento no se pueden separar dentro de su provincia.

No se usa la Encuesta Permanente de Hogares porque solo releva grandes aglomerados (donde vive el 66% de la población de 18 a 59 años, pero el 51% de los pensionados), no distingue la pensión no contributiva hasta 2023 y tiene pocos pensionados por aglomerado.

**Estrategia.** Se comparan departamentos de una misma provincia con distinto crecimiento de las PNC:

$$\Delta Y_d = \alpha_p + \beta\,\Delta PNC_d + \gamma\,X_d + \varepsilon_d$$

$\Delta Y_d$ es el cambio del empleo registrado (2010-2022) o del voto entre dos elecciones en el departamento d; $\Delta PNC_d$, el crecimiento de las PNC en el mismo período, en puntos porcentuales; $\alpha_p$, efectos fijos de provincia, que absorben los shocks comunes a cada provincia; y $X_d$, características previas del departamento. β indica cuántos puntos más cambió el empleo o el voto donde las PNC crecieron un punto más que en otro departamento de la provincia. Las diferencias largas eliminan lo que no cambia en el tiempo en cada departamento.

Los controles no se eligen a mano. Se usa la doble selección con LASSO (Belloni, Chernozhukov y Hansen, 2014): una vez descontados los efectos fijos, se eligen los controles que predicen el resultado y los que predicen el crecimiento de las PNC, y la regresión final incluye la unión de ambos. Los candidatos son los indicadores de 2001, el empleo registrado y las PNC de 2010, las dificultades, la población, el voto inicial (en las regresiones de voto) y sus cuadrados. Se usa la penalidad «rigurosa» recomendada para inferencia (comando rlasso; Ahrens, Hansen y Schaffer, 2020). Las regresiones se ponderan por la población de 2010 (empleo) o los votos positivos de 2011 (voto). Los errores se agrupan por provincia y, como solo hay 23, se informan p-valores de *wild cluster bootstrap* restringido con 9.999 repeticiones y pesos de Webb (Cameron, Gelbach y Miller, 2008; Webb, 2023; comando boottest de Roodman y otros, 2019).

**Límites de identificación.** Identificar un efecto causal exigiría una variación de las PNC ajena a la evolución de cada departamento, como la apertura de oficinas o cambios en las reglas de asignación. No hay datos públicos por departamento de altas, bajas ni oficinas, y la norma es nacional. Además, la asociación con el empleo puede ir en los dos sentidos: si cae el empleo registrado, más personas se vuelven elegibles. Por eso los resultados se presentan como asociaciones, con placebos y controles que acotan las explicaciones alternativas sin descartarlas.

## 3. ¿Siguieron las pensiones a las dificultades o a la pobreza?

La pensión exige dos condiciones: una incapacidad de 76% o más y la falta de recursos. Que la pobreza se asocie con más pensiones es, por lo tanto, esperable: donde hay más pobreza, más personas con dificultades cumplen la condición de recursos, y la pobreza también podría generar más dificultades, algo que estos datos no permiten probar. Lo que la norma implica es **proporcionalidad**: las pensiones deberían crecer con el grupo que puede pedirlas, las personas con dificultades en hogares pobres. Un punto más de pobreza debería sumar más pensiones donde hay más personas con dificultades, y departamentos con dificultades y pobreza parecidas deberían tener cantidades parecidas de pensiones.

**Por qué se corrige la medida.** La proporción de personas con alguna dificultad en 2010 incluye a los pensionados de 2010, y las pensiones de 2022 dependen mucho de las de 2010 (correlación 0,91). Si se usa esa proporción tal cual, se regresan en parte las pensiones sobre sí mismas: con ella, el nivel de 2022 parece seguir a las dificultades (1,60 puntos por desvío estándar, wild p < 0,001, con los controles elegidos) y no a la pobreza (0,26). La medida principal excluye a quienes cobran jubilación o pensión; restar en cambio a todos los pensionados de 2010 da el mismo panorama.

| Especificación | Nivel 2022: dificultades | Nivel 2022: pobreza | Aumento 2010-22: dificultades | Aumento 2010-22: pobreza |
|---|---|---|---|---|
| Controles elegidos (LASSO) | 0,12 (0,592) | 0,47 (0,373) | 0,10 (0,586) | 0,46 (0,059) |
| Controles fijos de 2001 | 0,04 (0,896) | 1,23 (0,004) | 0,20 (0,320) | 0,68 (0,003) |
| Sin controles | −0,77 (0,044) | 2,85 (< 0,001) | −0,37 (0,009) | 1,40 (< 0,001) |

**Tabla 1.** Puntos de PNC por desvío estándar de cada variable, con las dos variables juntas; p-valor de wild cluster bootstrap entre paréntesis. Dificultades: personas de 18 a 59 años con alguna dificultad y sin jubilación ni pensión (2010). Pobreza: NBI 2001. Efectos fijos de provincia, ponderado por población de 2010, 504 departamentos. Controles fijos: educación, sector agropecuario, empleo público, ruralidad, empleo registrado de 2001 y población, y la PNC de 2010 en el aumento. LASSO: elige sector agropecuario, empleo registrado de 2001 y ruralidad (nivel) o educación, sector agropecuario, empleo registrado de 2001 y PNC de 2010 (aumento).

Con las dos variables juntas, las dificultades no se asocian con las pensiones en ninguna especificación. La pobreza tiene signo positivo en todas, pero su significatividad depende de los controles: con los controles fijos de 2001 un desvío estándar más de NBI se asocia con 1,2 puntos más de PNC en 2022 y 0,7 puntos más de aumento; con los controles elegidos por el algoritmo, que es la especificación principal, el coeficiente baja a 0,5 y deja de ser significativo (0,059 en el aumento). El algoritmo elige el empleo registrado y la estructura productiva de 2001, que miden también la pobreza: los datos no permiten separar la pobreza de la informalidad. Dificultades y pobreza están además correlacionadas (0,64).

La tabla 2 pone a prueba la proporcionalidad. El grupo elegible de cada departamento se aproxima como el producto de la proporción con dificultades y la proporción con NBI, lo que supone que ambas se distribuyen en forma independiente dentro del departamento.

| Prueba | Bajo proporcionalidad | Resultado |
|---|---|---|
| Interacción dificultades × pobreza (puntos de PNC por desvío estándar) | Positiva | Controles fijos: 0,20 (0,294); con la medida total de dificultades, 0,61 (0,030). Controles elegidos: −0,16 (0,401) y 0,32 (0,403) |
| Elasticidad de las PNC al grupo elegible estimado | Cercana a 1 | Sin controles: 0,37 (0,118); controles fijos: 0,08 (0,282); controles elegidos: 0,02 (0,844) |
| PNC por elegible estimado, decil de menor y de mayor NBI | Pareja | 5,2 y 2,4 |
| Pares de departamentos de la misma provincia con NBI a 3 puntos y dificultades a 1,5 puntos: pensiones del doble o más / del triple o más | Pocos | 6,5% / 0,3% (9 de 2.609 pares) |
| Pensiones respecto de las esperadas por dificultades y pobreza, por provincia | Cercanas a 1 | De 0,72 (Neuquén) a 1,73 (Santiago del Estero) |

**Tabla 2.** Pruebas de proporcionalidad, nivel de PNC de 2022. Dificultades: sin jubilación ni pensión, salvo donde se indica. Filas 1 y 2: efectos fijos de provincia, p-valor de wild bootstrap. Fila 5: cociente entre las pensiones observadas y las predichas por una regresión de log PNC sobre log dificultades y log NBI sin efectos fijos, promedio ponderado por provincia.

Dentro de cada provincia, las pensiones no crecen más que en proporción al grupo elegible; crecen bastante menos. La interacción tiene el signo esperado con controles fijos (un punto más de pobreza suma más pensiones donde hay más personas con dificultades), pero desaparece con los controles elegidos. La elasticidad al grupo elegible es muy inferior a 1 en todas las especificaciones, y las pensiones por elegible estimado bajan con la pobreza en lugar de mantenerse. Entre departamentos parecidos de una misma provincia, que las pensiones se tripliquen es raro.

Estas pruebas dependen de cómo se mide la pobreza. El NBI es un indicador estructural (vivienda, hacinamiento, servicios sanitarios, escolaridad de los niños y capacidad de subsistencia del hogar), no de ingresos, y la norma exige la falta de ingresos. Por eso las pensiones superan al grupo elegible estimado en todos los deciles (el cociente va de 2,0 a 5,2), y el desajuste es mayor donde el NBI es bajo, en las ciudades, donde mucha gente sin ingresos suficientes no tiene necesidades básicas insatisfechas. El NBI es además de 2001, nueve años antes del inicio del período. Una medida de ingresos por departamento permitiría una prueba más exigente, pero los censos no relevan ingresos.

La desproporción aparece **entre provincias**: con iguales dificultades y pobreza, Santiago del Estero, Formosa y La Pampa tienen entre 1,6 y 1,7 veces las pensiones esperadas, y Neuquén, Chubut y Santa Cruz entre 0,7 y 0,8, más del doble entre extremos. El 56% de la variación del logaritmo de las pensiones entre departamentos es entre provincias. Como el diseño compara departamentos dentro de cada provincia, esa diferencia queda absorbida por los efectos fijos. Es descriptiva y puede reflejar diferencias en la gestión del otorgamiento o en la medición de la pobreza.

En síntesis: dentro de cada provincia, las pensiones se ordenan por pobreza, que es requisito de la norma, de forma débil. La asociación es positiva en todas las especificaciones, pero no resiste los controles elegidos, y las pensiones crecen menos que el grupo elegible estimado. Las dificultades declaradas no explican el reparto. La desproporción grande está entre provincias, y este diseño no puede explicarla.

La brecha con la norma también se ve en cantidades. En 14 departamentos los pensionados de 2022 superan a *todas* las personas de 18 a 59 años que en 2010 declaraban alguna dificultad, aunque esa medida incluye dificultades leves (figura 2). Casi todos son departamentos rurales del norte, con alrededor de 40% de la población en hogares con NBI. Por regiones, las encuestas de discapacidad de INDEC (2002-2003 y 2018) muestran una prevalencia parecida en todo el país (de 6% a 9% en 2002-2003), mientras que las pensiones ya en 2006 eran más del triple en el Noreste que en el Gran Buenos Aires. Entre los menores de 6 a 17 años, para quienes la pensión es casi con seguridad por invalidez, las dificultades y la pobreza pesan de manera parecida (0,25 y 0,20 puntos por desvío estándar): la desviación respecto de la norma parece concentrarse en los adultos en edad de trabajar.

![Figura 2](../figuras/fig2_pnc_discapacidad.png)

**Figura 2.** Pensionados (2022) y personas con alguna dificultad (2010) de 18 a 59 años, por departamento. Los puntos por encima de la línea tienen más pensionados que personas con alguna dificultad. Color: terciles de pobreza de 2001.

## 4. PNC y empleo registrado

Comparando departamentos de la misma provincia, con controles elegidos por el algoritmo, donde más crecieron las PNC cayó más el empleo registrado: **−1,42 puntos por cada punto de PNC** (wild p = 0,001; figura 3). La tabla 3 muestra las verificaciones.

| Análisis | Coeficiente | p (wild) |
|---|---|---|
| Principal, 2010-2022 | −1,42 | 0,001 |
| Placebo: empleo 2001-2010 | 0,64 | 0,370 |
| Con la tendencia 2001-2010 como candidata | −0,66 | < 0,001 |
| Con el shock de demanda censal (Bartik) como candidato | −0,88 | 0,002 |
| Con todos los pensionados no contributivos | −0,68 | 0,004 |
| Pensiones a menores (6-17) como exposición | −1,51 | 0,010 |
| Con las dificultades sin pensión entre los candidatos | −1,43 | 0,002 |
| Controles fijos de 2001 | −0,98 | 0,004 (*) |
| Double machine learning (bosque aleatorio) | −1,13 | < 0,001 (*) |
| Brecha baja educación − universitarios | −0,61 | 0,712 |

**Tabla 3.** Coeficiente de ΔPNC sobre el cambio del empleo registrado 2010-2022 (pp). Efectos fijos de provincia, ponderado por población de 2010, 505 departamentos (337 en la brecha educativa: departamentos con al menos 200 universitarios). (*) p-valor con errores agrupados por provincia.

![Figura 3](../figuras/fig3_empleo.png)

**Figura 3.** Cambio del empleo registrado (2010-2022) y cambio de las PNC, descontados los efectos fijos de provincia y los controles elegidos. Cada punto agrupa un 5% de la población.

El signo negativo se repite en todas las especificaciones, con magnitudes de −0,7 a −1,5. El placebo no encuentra asociación entre el crecimiento posterior de las PNC y el cambio del empleo entre 2001 y 2010, aunque su coeficiente es positivo y un solo período previo tiene poca capacidad para detectar tendencias distintas. Con la tendencia previa entre los candidatos, el coeficiente baja a la mitad pero sigue siendo significativo. El shock de demanda censal (la composición sectorial de 2010 ponderada por el crecimiento nacional de cada sector; Goldsmith-Pinkham, Sorkin y Swift, 2020) no predice el aumento de las PNC y, al incluirlo, el coeficiente baja a −0,88. Las pensiones a menores, que no están alcanzadas por la incompatibilidad con el empleo, sirven como medida de la intensidad local de otorgamiento, y se asocian igual con la caída del empleo de los adultos.

La magnitud principal es en sí misma una señal. Un coeficiente de −1,42 implica que por cada punto más de pensionados el empleo registrado cayó casi un punto y medio. Un desincentivo puro no puede superar la relación de uno a uno, porque cada pensionado deja a lo sumo un empleo, y en la práctica debería ser bastante menor, porque muchos pensionados no tenían empleo registrado antes de la pensión. Un coeficiente mayor que 1 en valor absoluto indica que la asociación recoge algo más que el canal de la pensión: causalidad inversa o shocks comunes que redujeron el empleo y a la vez ampliaron el grupo elegible. Las especificaciones con la tendencia previa (−0,66) o con el shock de demanda (−0,88) son más creíbles como orden de magnitud.

Hay dos razones más para no leer el resultado como un efecto causal. La primera es la causalidad inversa: la pensión exige no tener empleo registrado, de modo que una caída del empleo vuelve elegibles a más personas. La segunda es que la prueba de falsación no discrimina: si el resultado fuera un desincentivo, la caída debería concentrarse en las personas de baja educación, que son las que acceden a la pensión, y no en los universitarios. El empleo registrado cae en todos los niveles educativos, y la brecha tiene el signo esperado pero no es significativa. La prueba tiene poca potencia, porque 168 departamentos tienen menos de 200 universitarios, así que no confirma el desincentivo ni lo descarta.

Dos límites más afectan a esta pregunta y a la del voto. La categoría censal de la pensión cambió entre 2010 y 2022 (en 2022 la pensión no contributiva quedó dentro de «otro tipo»). Si el cambio se interpretó distinto según el lugar, el crecimiento medido de las pensiones tiene un error que puede estar correlacionado con el resto de las variables. Además, el período 2010-2022 incluye la crisis de 2018-2019 y la pandemia, que golpearon el empleo registrado de forma desigual entre regiones y sectores. Los efectos fijos de provincia absorben la parte común a cada provincia y el shock de demanda censal recoge la composición sectorial, pero no la parte de esos shocks que varió entre departamentos de una misma provincia por otras razones.

## 5. PNC y voto

### Elecciones nacionales

Para cada par de elecciones, la variable explicativa es el crecimiento de las PNC en ese mismo período. Si la expansión generó apoyo, la asociación debería aparecer en los años de mayor crecimiento y no antes.

| Cambio del voto al FdT | Coeficiente | p (wild) | N |
|---|---|---|---|
| Presidente 2003 → 2007 (placebo) | 0,60 | 0,678 | 503 |
| Presidente 2007 → 2011 | 0,34 | 0,523 | 504 |
| Presidente 2011 → 2015 | 0,43 | 0,234 | 504 |
| Presidente 2015 → 2019 | −1,50 | 0,404 | 505 |
| Presidente 2019 → 2023 | −0,50 | 0,690 | 505 |
| Diputados 2005 → 2009 | −1,38 | 0,418 | 458 |
| Diputados 2009 → 2013 | 1,30 | 0,015 | 485 |
| Diputados 2013 → 2017 | −1,51 | 0,335 | 499 |
| Diputados 2017 → 2021 | −1,73 | 0,481 | 502 |

**Tabla 4.** Cambio del porcentaje de votos positivos del FdT (pp) sobre el crecimiento de las PNC entre las dos elecciones. Controles elegidos por doble selección (incluye el voto inicial), efectos fijos de provincia, ponderado por votos positivos de 2011.

![Figura 4](../figuras/fig5_coeficientes.png)

**Figura 4.** Coeficiente de ΔPNC e intervalo de confianza del 95%, con controles elegidos. A: empleo registrado. B: voto presidencial al FdT. C: voto al FdT a diputados.

Solo un período es significativo: diputados 2009-2013, que coincide con los años de mayor expansión (de 372.715 a 917.394 pensiones), con 1,30 puntos de voto al FdT por cada punto de PNC. Las presidenciales no muestran asociación en ningún período. Con siete comparaciones posteriores al inicio de la expansión, la probabilidad de encontrar por azar al menos un p-valor menor a 0,05 es de alrededor del 30%, y con la corrección de Bonferroni (0,05/7 ≈ 0,007) ningún resultado es significativo. Que el resultado que sobresale caiga en los años de mayor expansión es coherente con un efecto, pero la evidencia es débil. Separar el stock de pensiones de su crecimiento tampoco ayuda: antes de 2010 son casi la misma variable, y desde 2011 ninguno de los dos es significativo con wild bootstrap.

### Elecciones a gobernador

El vínculo con los pensionados puede pasar por el gobierno provincial. Por eso se estima, en cada provincia y elección por separado, la relación entre el crecimiento de las PNC y el cambio del voto a la lista alineada con el FpV o el FdT. Las estimaciones se resumen con un meta-análisis de efectos aleatorios (DerSimonian y Laird, 1986), distinguiendo las elecciones donde gobernaba el peronismo o el FpV (Buenos Aires, Chaco, Entre Ríos, Jujuy, La Pampa, Mendoza, Salta, San Juan y Tucumán).

| Muestra | Estimaciones | Modelo simple | Con controles elegidos |
|---|---|---|---|
| Gobernador PJ-FpV | 16 | 3,18 (< 0,001); 16 positivas | 1,73 (0,001); 12 positivas |
| PJ-FpV sin Buenos Aires | 13 | 3,24 (< 0,001); 13 positivas | 1,95 (< 0,001); 10 positivas |
| Sin gobernador PJ-FpV | 13 | 0,81 (0,292); 7 positivas | −0,69 (0,634); 6 positivas |
| PJ-FpV, se presenta el gobernador en ejercicio | 7 | 1,99 (0,037); 7 positivas | 1,32 (0,256); 5 positivas |
| PJ-FpV, cambia el candidato | 9 | 4,22 (0,002); 9 positivas | 1,78 (0,080); 7 positivas |

**Tabla 5.** Media del coeficiente de crecimiento de las PNC (efectos aleatorios), p-valor y estimaciones positivas. Modelo simple: crecimiento y voto inicial. Con controles elegidos: doble selección con LASSO. Errores robustos (HC3) en cada provincia y elección.

![Figura 5](../figuras/fig6_gobernador.png)

**Figura 5.** Estadístico t del coeficiente de crecimiento de las PNC en cada provincia y elección a gobernador (modelo con controles elegidos). Las líneas punteadas marcan ±1,96.

Donde gobernaba el peronismo o el FpV, las estimaciones son sistemáticamente positivas y no dependen de Buenos Aires; donde no, el promedio no se distingue de cero. La asociación tampoco desaparece cuando cambia el candidato oficialista (por ejemplo, Aníbal Fernández en Buenos Aires o Bermejo en Mendoza en 2015): la diferencia con las elecciones en que se presenta el gobernador no es significativa (p = 0,18 en el modelo simple y 0,77 con controles), lo que es más compatible con un efecto ligado al espacio político en el territorio que con uno ligado a la persona del gobernador.

Estos resultados son más claros que los nacionales, pero tienen tres límites: el alineamiento y la continuidad del candidato son codificaciones propias; antes de 2010 el crecimiento de cada departamento es proporcional a su nivel de 2010; y los controles elegidos reducen el coeficiente a la mitad, de modo que parte de la asociación puede reflejar que los departamentos con más pensiones son también los más pobres. Por último, un mayor apoyo donde crecieron las pensiones es compatible con clientelismo, pero también con voto retrospectivo: los estudios sobre transferencias en América Latina encuentran que aumentan el apoyo al oficialismo (De La O, 2013; Araújo, 2021). Este diseño no distingue entre las dos explicaciones.

## 6. Conclusiones

- **Reparto.** Dentro de cada provincia las pensiones se ordenan por pobreza, que es requisito de la pensión, pero de forma débil: la asociación es positiva en todas las especificaciones y no resiste los controles elegidos, y las pensiones crecen menos que el grupo elegible estimado (con el NBI como aproximación imperfecta de la falta de ingresos). Las dificultades declaradas, una vez excluidos los propios pensionados, no explican el reparto. La desproporción grande está entre provincias: con iguales dificultades y pobreza, las pensiones difieren en más del doble. En 14 departamentos hay más pensionados que personas con alguna dificultad declarada.
- **Empleo registrado.** Es el resultado más sólido: donde más crecieron las PNC cayó más el empleo registrado (−1,42; wild p = 0,001), con signo negativo en todas las verificaciones. Que la magnitud supere la relación de uno a uno muestra que no es solo el desincentivo de la pensión; las versiones con tendencia previa o shock de demanda (−0,66 a −0,88) son más creíbles. No se puede afirmar que las pensiones hayan causado la caída.
- **Voto.** En las elecciones nacionales no hay evidencia robusta: un solo período significativo, que no resiste la corrección por comparaciones múltiples. En las elecciones a gobernador hay una asociación positiva donde gobernaba el peronismo o el FpV, que no depende de que el candidato sea el gobernador en ejercicio, con los límites señalados.
- **Límites generales.** Son asociaciones; la medida de dificultades no es una medida de incapacidad laboral; la categoría censal de la pensión cambia entre 2010 y 2022; la PNC departamental anual es una aproximación a partir de la serie provincial; los controles se eligieron con los mismos datos; el período incluye la crisis de 2018-2019 y la pandemia; y faltan Formosa, Santiago del Estero, Misiones y Catamarca en el voto a gobernador.

## Bases de datos

- Censos 2001, 2010 y 2022 (INDEC), microdatos: [github.com/pachadotdev/redatam-microdata (versión 2.0.2)](https://github.com/pachadotdev/redatam-microdata/releases/tag/2.0.2).
- Elecciones presidenciales 2003-2019 y de diputados 2005-2017, por mesa: [github.com/PoliticaArgentina/data_warehouse](https://github.com/PoliticaArgentina/data_warehouse/tree/master/electorAr/data/escrutinios_provisorios).
- Elecciones legislativas 2021, por mesa (Dirección Nacional Electoral): [datos.gob.ar/dataset/interior-resultados-provisionales-elecciones-2021](https://datos.gob.ar/dataset/interior-resultados-provisionales-elecciones-2021).
- Elección presidencial 2023, por mesa: [github.com/cnavarreteliz/atlas-elections-data](https://github.com/cnavarreteliz/atlas-elections-data/blob/main/data_output/Argentina/2023_first_round_polling_station.csv.gz).
- Elecciones a gobernador por departamento (Datina, CC BY 4.0): [github.com/germanargsmart/datina](https://github.com/germanargsmart/datina).
- Encuesta Nacional de Personas con Discapacidad 2002-2003 (INDEC): [indec.gob.ar/micro_sitios/webcenso/aquisecuenta/aqui14.pdf](https://www.indec.gob.ar/micro_sitios/webcenso/aquisecuenta/aqui14.pdf); Estudio Nacional sobre el Perfil de las Personas con Discapacidad 2018: [indec.gob.ar/ftp/cuadros/poblacion/estudio_discapacidad_12_18.pdf](https://www.indec.gob.ar/ftp/cuadros/poblacion/estudio_discapacidad_12_18.pdf).
- Cuenta de Inversión 2006 (pensiones por provincia): [economia.gob.ar/hacienda/cgn/cuenta/2006/tomoii/16jur85.htm](https://www.economia.gob.ar/hacienda/cgn/cuenta/2006/tomoii/16jur85.htm); ejecución presupuestaria anual: `dgsiaf-repo.mecon.gob.ar/repository/pa/datasets/AAAA/credito-anual-AAAA.zip` (AAAA = 2003-2023).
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
- Mareño Sempertegui, M. y Britos, N. (2020). Transformaciones normativas recientes en el derecho a la seguridad social de las personas con discapacidad en Argentina. *GAPP. Gestión y Análisis de Políticas Públicas*, 24, 86-105.
- Rofman, R., Apella, I. y Vezza, E. (eds.) (2013). *Más allá de las pensiones contributivas. Catorce experiencias en América Latina*. Banco Mundial.
- Roodman, D., Nielsen, M. Ø., MacKinnon, J. G. y Webb, M. D. (2019). Fast and wild: Bootstrap inference in Stata using boottest. *The Stata Journal*, 19(1), 4-60.
- Webb, M. D. (2023). Reworking wild bootstrap-based inference for clustered errors. *Canadian Journal of Economics*, 56(3), 839-858.

**Normativa:** Ley 13.478, art. 9; Decreto 432/1997; Decreto 566/2023; Decreto 843/2024; ley de emergencia en discapacidad (2025); Ley 27.829 (sancionada el 19 de noviembre de 2026, Boletín Oficial del 16 de diciembre de 2026).

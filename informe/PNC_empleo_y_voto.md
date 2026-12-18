# Pensiones no contributivas por invalidez: ¿menos empleo registrado y más votos?

Argentina: evidencia por departamento y por persona con los censos 2001, 2010 y 2022, salarios registrados y elecciones nacionales y provinciales 2003-2023  
Lic. Santiago Martínez Soler · Desarrollo Económico Aplicado · Maestría en Economía Aplicada (FCE-UBA)  
Datos y código: [github.com/santimsoler/PNC-efectos-sobre-empleo-y-electorales](https://github.com/santimsoler/PNC-efectos-sobre-empleo-y-electorales)

## 1. Introducción: tres afirmaciones del debate público

En Argentina, la protección de ingresos de las personas en edad de trabajar combina un sistema contributivo, al que se accede con los aportes de un empleo registrado, con prestaciones no contributivas financiadas por el Tesoro nacional. Una de ellas es la pensión no contributiva (PNC) por invalidez, creada por el artículo 9 de la Ley 13.478 de 1948 y reglamentada por el Decreto 432/97. Es un programa nacional dirigido a personas imposibilitadas para trabajar y sin recursos propios, y paga en todo el país el mismo monto: el 70% de la jubilación mínima. Desde 2017 la administra la Agencia Nacional de Discapacidad (ANDIS), con la ANSES como ventanilla para iniciar el trámite.

Dos rasgos del país importan para este trabajo. El primero es su organización territorial: 23 provincias y la Ciudad Autónoma de Buenos Aires, divididas a su vez en departamentos (partidos en Buenos Aires), que son la unidad de análisis. El segundo es la extensión del trabajo no registrado: según el censo 2022, de cada 100 personas de 18 a 64 años, 39 tienen un empleo registrado y 32 trabajan sin registro. En ese contexto, una prestación incompatible con el empleo registrado, pero no con el informal, puede tener efectos sobre el mercado de trabajo que no tendría donde casi todo el empleo es registrado.

Entre 2003 y 2015 las PNC por invalidez se multiplicaron por trece: pasaron de 80.593 a 1.058.835, con el mayor salto entre 2009 y 2013 (Mareño Sempertegui y Britos, 2020). La expansión fue además muy desigual (figura 1). En 2022 la proporción de personas de 18 a 59 años que cobra solo una pensión no contributiva va de 1,3% en la Ciudad de Buenos Aires a 11,1% en Formosa y Santiago del Estero, y entre departamentos, de 1,2% a 24,9%.

![Figura 1](../figuras/fig1_pnc_provincias.png)

**Figura 1.** Proporción de personas de 18 a 59 años que cobran solo una pensión no contributiva, por provincia (sin las mujeres con 7 hijos o más y sin quienes declaran un empleo registrado). Fuente: censos 2010 y 2022 (INDEC).

Una expansión de esa escala alimentó en Argentina un debate político que se sostiene, en buena medida, sobre tres afirmaciones que rara vez se contrastan con datos. La primera es que las pensiones se repartieron más por la situación social de cada lugar que por la incapacidad, que es el requisito legal. La segunda es que desalientan el trabajo registrado. La tercera es que sirvieron para ganar votos. Este trabajo no parte de ninguna de las tres como premisa: las convierte en preguntas y busca qué dicen los datos.

Las reglas de la pensión ayudan a entender por qué cada afirmación es plausible. La norma exige una incapacidad total y permanente, que se presume cuando la capacidad laborativa se reduce en 76% o más (el Decreto 843/2024 bajó el umbral a 66%), y que la persona no tenga ingresos ni recursos para subsistir. Durante todo el período estudiado la pensión fue incompatible con un empleo registrado: quien conseguía uno la perdía y, para recuperarla, debía iniciar un nuevo trámite y pasar por una nueva evaluación médica y socioeconómica. Esa evaluación no miraba solo al solicitante: el decreto exigía no tener parientes obligados legalmente a darle alimentos que pudieran hacerlo, y una encuesta socioeconómica relevaba la situación del grupo familiar. Hasta 2023, cuando el Decreto 7/2023 limitó ese requisito a los solicitantes menores de edad, el empleo registrado de un cónyuge o de un hijo podía pesar en el otorgamiento.

Hubo intentos de hacer compatible la pensión con el trabajo, pero sin un sustento legal estable. El Decreto 566/2023 permitió cobrarla con un empleo registrado por debajo de un tope de ingresos y el Decreto 843/2024 volvió a la incompatibilidad, al considerar que el anterior excedía la ley. La ley de emergencia en discapacidad de 2025 restableció la compatibilidad hasta dos salarios mínimos, con vigencia hasta diciembre de 2026. Recién la Ley 27.829 (sancionada el 19 de noviembre de 2026 y publicada el 16 de diciembre) la establece de forma permanente: por encima de dos salarios mínimos la pensión se suspende y puede rehabilitarse de inmediato cuando el ingreso baja, sin un nuevo trámite.

Con esas reglas, la segunda afirmación tiene un mecanismo concreto. Garganta y Gasparini (2015) muestran que la Asignación Universal por Hijo desalentó el empleo registrado de sus beneficiarios. En las PNC el incentivo es más fuerte, porque la AUH se recupera si el trabajador vuelve a la informalidad, mientras que la pensión perdida por un empleo registrado no se recuperaba sin un nuevo trámite. Hay además dos canales distintos que conviene separar. Por **efecto sustitución**, el pensionado que quiere seguir trabajando tiene incentivo a hacerlo sin registrarse. Por **efecto ingreso**, la pensión puede volver innecesario trabajar, registrado o no, sobre todo donde los salarios son bajos y la pensión pesa mucho.

La literatura sobre las PNC por invalidez es principalmente normativa: describe la expansión y las bajas posteriores (Mareño Sempertegui y Britos, 2020), discute la tensión entre protección social y empleo (Danel y Gabrinetti, 2018) y debate si el número de pensiones es excesivo (ACIJ, 2024), en el marco del crecimiento de las pensiones no contributivas en América Latina (Rofman, Apella y Vezza, 2013). No se encontraron estudios cuantitativos sobre su distribución territorial ni sobre su relación con el empleo o el voto. Las tres preguntas del trabajo son:

1. **Reparto.** ¿Las PNC son más altas y crecieron más donde había más personas con dificultades o donde había más pobreza?
2. **Empleo.** ¿Donde más crecieron, cayó más el empleo registrado? Y si cayó, ¿la gente dejó de trabajar o pasó a trabajar sin registrarse?
3. **Voto.** ¿Donde más crecieron, mejoró más el voto del Frente para la Victoria, el Frente de Todos y Unión por la Patria (en adelante, FdT)?

Las tres preguntas no tienen el mismo respaldo en los datos. La segunda es el centro del trabajo: tiene dos censos por departamento, placebos y microdatos para los mecanismos. La tercera depende de una serie de pensiones reconstruida y sus resultados son exploratorios.

## 2. Cómo se mide

La unidad principal es el departamento (partido en Buenos Aires; la Ciudad de Buenos Aires como una unidad): 505 departamentos de 23 provincias. Tierra del Fuego queda afuera porque sus departamentos cambiaron de código entre censos. Para los mecanismos del empleo se usan además los microdatos del censo 2010 a nivel de persona. La tabla 1 resume qué se mide y con qué; los párrafos siguientes explican las decisiones que no son obvias.

| Concepto | Cómo se mide | Fuente y años |
|---|---|---|
| Pensiones | % de 18 a 59 años que cobra solo una PNC | Censos 2010 y 2022; serie provincial anual 2003-2023 |
| Empleo registrado | Asalariados con descuento jubilatorio y cuentapropistas con aportes, % de la población de 18 a 64 | Censos 2001, 2010 y 2022 |
| Empleo total y no registrado | Ocupados, y ocupados sin registro, % de la población de 18 a 64 | Censos 2001, 2010 y 2022 |
| Dificultades | % de 18 a 59 con alguna dificultad permanente y sin jubilación ni pensión | Censo 2010 |
| Pobreza | % de la población en hogares con necesidades básicas insatisfechas (NBI) | Censo 2001 |
| Peso de la pensión | Inversa del salario registrado local respecto de la mediana nacional | SIPA (CEP XXI) 2014-2023, retropolado a 2007; estructura sectorial 2001 y 2010 |
| Voto | % de votos positivos del FdT a presidente, diputados y gobernador | Dirección Nacional Electoral 2003-2023; Datina |

**Tabla 1.** Variables principales. Los links a cada base están al final.

**Las pensiones.** El censo pregunta si la persona cobra jubilación o pensión y de qué tipo, pero no distingue la pensión por invalidez de otras no contributivas. Para aproximarla se excluye a las mujeres con 7 hijos o más (que cobran la pensión a madres de 7 hijos) y a quienes declaran un empleo registrado, incompatible con la pensión (17% de los pensionados en 2010 y 8% en 2022). Hay una limitación que atraviesa todo el trabajo: en 2022 la pensión no contributiva quedó dentro de la categoría «otro tipo», de modo que parte del aumento medido puede deberse al cambio de la pregunta (la sección 5.1 evalúa si eso afecta los resultados). Como los censos dan las pensiones solo en 2010 y 2022, para el voto se reconstruyó una serie provincial anual con la ejecución presupuestaria y la Cuenta de Inversión 2006 (correlación con los censos: 0,97 en 2010 y 0,98 en 2022), y cada departamento sigue el calendario de su provincia (sección 6).

**El empleo registrado y por qué se mide sobre la población.** Se sigue la definición de formalidad por aportes de Garganta y Gasparini (2015): un trabajador es formal si es asalariado con descuento jubilatorio o cuentapropista que aporta. La decisión importante es el denominador. Si el empleo registrado se midiera como proporción de los ocupados, una persona que deja de trabajar del todo para cobrar la pensión no movería el indicador. Medido sobre toda la población de 18 a 64 años, en cambio, captura tanto al que pasa a trabajar sin registrarse como al que deja de trabajar. Con el mismo denominador, el empleo registrado es exactamente el empleo total menos el empleo no registrado, y eso permite descomponer cualquier caída en esos dos canales.

**Dificultades, no discapacidad.** El censo 2010 pregunta si la persona tiene alguna dificultad o limitación permanente para ver (aun con anteojos), oír, caminar, agarrar objetos o entender. No mide incapacidad laboral: incluye dificultades leves, mientras que la pensión exige una incapacidad de 76% o más. Tiene además un problema más sutil: quien ya cobraba la pensión en 2010 casi con seguridad declara la dificultad, de modo que la proporción total contiene en parte a los propios pensionados. Por eso la medida principal excluye a quienes cobran jubilación o pensión (sección 4).

**Pobreza y salario local.** El NBI de 2001 mide carencias estructurales del hogar (vivienda, hacinamiento, servicios sanitarios, escolaridad de los niños y capacidad de subsistencia), anteriores a la expansión. No mide ingresos, y para el efecto ingreso lo relevante es otra cosa: cuánto vale la pensión frente a lo que se puede ganar trabajando en ese lugar. Como la pensión es igual en todo el país en cada mes, entre departamentos su peso relativo depende solo del salario local. Se mide con el salario mediano de los asalariados registrados por departamento de residencia (SIPA, publicado por el CEP XXI desde 2014), relativo a la mediana nacional del mismo año, lo que cancela el valor de la pensión y sus cambios de fórmula.

Como 2014 queda en plena expansión, se construyeron dos medidas anteriores. La primera retropola el salario hasta 2007: cada departamento conserva su prima local de 2014 y su salario se mueve hacia atrás con los salarios provinciales de cada sector, ponderados por su estructura sectorial del censo 2010. Hacia adelante, el método predice el salario relativo de 2022 con una correlación de 0,91 (0,88 si se supone que no cambia) y con menor error en todos los años de 2015 a 2023. La segunda no usa ningún dato posterior a 2008: combina la estructura sectorial del censo 2001 con los salarios provinciales por sector de 2008. Su correlación de rangos con el salario observado de 2014 es 0,74. Las tres medidas comparten un límite: miden el salario de los asalariados registrados, que donde la informalidad es alta son una minoría seleccionada y probablemente mejor paga que el resto. En esos departamentos el peso de la pensión frente a lo que se gana trabajando sin registro está subestimado, lo que debería atenuar los gradientes de la sección 5.2, no generarlos.

**El voto.** Porcentaje de votos positivos del FdT en las presidenciales 2003-2023 y en diputados nacionales 2005-2021, con resultados por mesa agregados por departamento, y en 29 elecciones a gobernador de 12 provincias desde 2007 (Datina).

No se usa la Encuesta Permanente de Hogares porque solo releva grandes aglomerados (donde vive el 66% de la población de 18 a 59 años, pero el 51% de los pensionados) y no distingue la pensión no contributiva hasta 2023.

## 3. Estrategia empírica

**La comparación.** Las provincias difieren en muchas cosas que no se pueden medir bien: su mercado de trabajo, su administración, su política. Por eso no se comparan provincias entre sí sino departamentos de una misma provincia con distinto crecimiento de las pensiones:

$$\Delta Y_d = \alpha_p + \beta\,\Delta PNC_d + \gamma\,X_d + \varepsilon_d$$

$\Delta Y_d$ es el cambio del empleo entre 2010 y 2022, o del voto entre dos elecciones, en el departamento d; $\Delta PNC_d$, el crecimiento de las pensiones en el mismo período, en puntos porcentuales; $\alpha_p$, efectos fijos de provincia; y $X_d$, características del departamento previas al período. β responde a una pregunta concreta: cuántos puntos más cambió el empleo o el voto donde las pensiones crecieron un punto más que en otro departamento de la misma provincia. Trabajar con cambios, y no con niveles, elimina además todo lo que es propio de cada departamento y no cambia en el tiempo.

**Los controles los elige un algoritmo.** Con muchos controles posibles y solo 505 departamentos, elegirlos a mano invita a buscar la especificación que da el resultado deseado. Se usa la doble selección con LASSO (Belloni, Chernozhukov y Hansen, 2014): se eligen los controles que predicen el resultado y los que predicen el crecimiento de las pensiones, y la regresión final incluye la unión de ambos. El criterio para incluir un candidato es uno solo: que describa el punto de partida del departamento antes del período y no pueda ser consecuencia de la expansión posterior. Con ese criterio entran la pobreza, educación, estructura productiva, empleo público y ruralidad de 2001; empleo registrado, total y no registrado, pensiones y dificultades de 2010; población; el voto inicial en las regresiones de voto; y sus cuadrados. Se usa la penalidad «rigurosa» recomendada para inferencia (rlasso; Ahrens, Hansen y Schaffer, 2020).

**La inferencia.** Las regresiones se ponderan por la población de 2010 (empleo) o los votos positivos de 2011 (voto). Los errores se agrupan por provincia y, como solo hay 23, los p-valores se calculan con *wild cluster bootstrap* restringido, 9.999 repeticiones y pesos de Webb (Cameron, Gelbach y Miller, 2008; Webb, 2023; Roodman y otros, 2019).

**Software.** Todas las estimaciones salen de dos dofiles de Stata que acompañan el trabajo, con rlasso (lassopack) y boottest: el principal (tablas 2, 4, 5 y 7) y uno de verificaciones (tablas 3, 6 y 8, filas 5 a 9 de la tabla 4 y las pruebas complementarias). Los logs de ambos están en el repositorio.

**Lo que este diseño puede y no puede decir.** Identificar un efecto causal exigiría una variación de las pensiones ajena a la evolución de cada departamento, como la apertura de oficinas o cambios de criterio de otorgamiento. No hay datos públicos por departamento de altas, bajas ni oficinas, y la norma es nacional. La relación con el empleo puede además ir en los dos sentidos: si cae el empleo registrado, más personas se vuelven elegibles. Por eso los resultados se presentan como asociaciones, y el trabajo se apoya en pruebas que acotan las explicaciones alternativas: placebos con el período anterior, tendencias previas y, para los mecanismos, la comparación de personas dentro de un mismo departamento.

## 4. ¿Siguieron las pensiones a las dificultades o a la pobreza?

La pensión exige dos condiciones: una incapacidad severa y la falta de recursos. Que la pobreza se asocie con más pensiones es, por lo tanto, esperable. Lo que la norma implica es **proporcionalidad**: las pensiones deberían crecer con el grupo que puede pedirlas, las personas con dificultades en hogares pobres, y departamentos con dificultades y pobreza parecidas deberían tener cantidades parecidas de pensiones.

**Por qué se corrige la medida de dificultades.** Las pensiones de 2022 dependen mucho de las de 2010 (correlación 0,91), y los pensionados de 2010 están dentro de la proporción de personas con dificultades. Si se usa esa proporción tal cual, se regresan en parte las pensiones sobre sí mismas: con ella, el nivel de 2022 parece seguir a las dificultades (1,53 puntos por desvío estándar, wild p < 0,001) y no a la pobreza (0,51, no significativo). Con la medida que excluye a quienes cobran jubilación o pensión, el panorama cambia por completo (tabla 2).

| Especificación | Nivel 2022: dificultades | Nivel 2022: pobreza | Aumento 2010-22: dificultades | Aumento 2010-22: pobreza |
|---|---|---|---|---|
| Controles elegidos (LASSO) | 0,25 (0,372) | 0,75 (0,124) | 0,29 (0,112) | 0,52 (0,008) |
| Controles fijos de 2001 | 0,04 (0,896) | 1,23 (0,003) | 0,20 (0,323) | 0,68 (0,003) |
| Sin controles | −0,77 (0,048) | 2,85 (< 0,001) | −0,37 (0,008) | 1,40 (< 0,001) |

**Tabla 2.** Puntos de PNC por desvío estándar de cada variable, con las dos variables juntas; p-valor de wild cluster bootstrap entre paréntesis. Dificultades: 18 a 59 años con alguna dificultad y sin jubilación ni pensión (2010). Pobreza: NBI 2001. Efectos fijos de provincia, ponderado por población de 2010, 504 departamentos. Controles fijos: educación, sector agropecuario, empleo público, ruralidad, empleo registrado de 2001 y población, y la PNC de 2010 en el aumento.

Las dificultades no se asocian con las pensiones en ninguna especificación con controles. La pobreza tiene signo positivo en todas, y su significatividad depende de los controles y de qué se mire. Con los controles fijos de 2001, un desvío estándar más de NBI se asocia con 1,2 puntos más de PNC en 2022. Con los que elige el algoritmo, el coeficiente del nivel baja a 0,75 y deja de ser significativo, porque el algoritmo elige el empleo registrado y la estructura productiva de 2001, que miden también la pobreza: en el nivel, los datos no permiten separar la pobreza de la informalidad. En el aumento de 2010 a 2022, en cambio, la pobreza resiste los controles elegidos: un desvío estándar más de NBI se asocia con 0,52 puntos más de crecimiento de las pensiones (p = 0,008). La expansión de la última década se concentró donde había más pobreza.

La tabla 3 pone a prueba la proporcionalidad. El grupo elegible se aproxima como el producto de la proporción con dificultades y la proporción con NBI, lo que supone que ambas se distribuyen en forma independiente dentro del departamento.

| Prueba | Bajo proporcionalidad | Resultado |
|---|---|---|
| Interacción dificultades × pobreza (pp por desvío estándar) | Positiva | Controles fijos: 0,20 (0,291); con la medida total de dificultades, 0,61 (0,027). Controles elegidos: −0,17 (0,357) y 0,32 (0,391) |
| Elasticidad de las PNC al grupo elegible estimado | Cercana a 1 | Sin controles: 0,37 (0,116); controles fijos: 0,08 (0,276); controles elegidos: 0,09 (0,305) |
| PNC por elegible estimado, decil de menor y de mayor NBI | Pareja | 5,2 y 2,3 |
| Pares de departamentos de la misma provincia con NBI a 3 puntos y dificultades a 1,5 puntos: pensiones del doble o más / del triple o más | Pocos | 6,5% / 0,3% (9 de 2.609 pares) |
| Pensiones respecto de las esperadas por dificultades y pobreza, por provincia | Cercanas a 1 | De 0,72 (Neuquén) a 1,73 (Santiago del Estero) |

**Tabla 3.** Pruebas de proporcionalidad, nivel de PNC de 2022. Filas 1 y 2: efectos fijos de provincia, p-valor de wild bootstrap. Fila 5: cociente entre las pensiones observadas y las predichas por una regresión de log PNC sobre log dificultades y log NBI sin efectos fijos, promedio ponderado por provincia.

Dentro de cada provincia, las pensiones no crecen más que en proporción al grupo elegible: crecen bastante menos. La elasticidad es muy inferior a 1 en todas las especificaciones y las pensiones por elegible estimado bajan con la pobreza. Estas pruebas dependen de cómo se mide la pobreza: el NBI no mide ingresos y la norma exige la falta de ingresos, por lo que las pensiones superan al grupo elegible estimado en todos los deciles (el cociente va de 2,0 a 5,2), sobre todo en las ciudades. Entre departamentos parecidos de una misma provincia, que las pensiones se tripliquen es raro.

La desproporción aparece **entre provincias**. Con iguales dificultades y pobreza, Santiago del Estero, Formosa y La Pampa tienen entre 1,6 y 1,7 veces las pensiones esperadas, y Neuquén, Chubut y Santa Cruz entre 0,7 y 0,8. Casi el 70% de la variación del logaritmo de las pensiones entre departamentos es entre provincias. Como el diseño compara dentro de cada provincia, esa diferencia queda absorbida por los efectos fijos: es descriptiva y puede reflejar diferencias en la gestión del otorgamiento o en la medición de la pobreza.

La distancia con la norma también se ve en cantidades. En 14 departamentos, casi todos rurales del norte y con alrededor de 40% de la población con NBI, los pensionados de 2022 superan a *todas* las personas de 18 a 59 años que en 2010 declaraban alguna dificultad, aunque esa medida incluye dificultades leves (figura 2). Entre los menores de 6 a 17 años, para quienes la pensión es casi con seguridad por invalidez, las dificultades y la pobreza pesan de manera parecida (0,25 y 0,20 puntos por desvío estándar; wild p = 0,073 y 0,038).

![Figura 2](../figuras/fig2_pnc_discapacidad.png)

**Figura 2.** Pensionados (2022) y personas con alguna dificultad (2010) de 18 a 59 años, por departamento. Los puntos por encima de la línea tienen más pensionados que personas con alguna dificultad. Color: terciles de pobreza de 2001.

**En síntesis:** dentro de cada provincia, las pensiones se ordenan por pobreza, que es requisito de la norma: de forma débil en el nivel, pero con claridad en su crecimiento entre 2010 y 2022; las dificultades declaradas no explican el reparto; y la desproporción grande está entre provincias, donde este diseño no puede explicarla.

## 5. Pensiones y empleo

### 5.1 El resultado principal

Comparando departamentos de la misma provincia, donde más crecieron las pensiones cayó más el empleo registrado: **−0,63 puntos por cada punto de PNC** (wild p < 0,001; figura 3). La tabla 4 muestra que el resultado es estable.

| Análisis | Coeficiente | p (wild) |
|---|---|---|
| Principal, 2010-2022 | −0,63 | < 0,001 |
| Placebo: empleo registrado 2001-2010 | 0,68 | 0,215 |
| Con la tendencia 2001-2010 como candidata | −0,70 | < 0,001 |
| Con el shock de demanda censal (Bartik) como candidato | −0,64 | < 0,001 |
| Con todos los pensionados no contributivos | −0,42 | < 0,001 |
| Pensiones a menores (6-17) como exposición | −0,18 | 0,453 |
| Con las dificultades sin pensión entre los candidatos | −0,54 | < 0,001 |
| Controles fijos (2001 y niveles de empleo de 2010) | −0,76 | < 0,001 |
| Sin el empleo total ni el no registrado de 2010 entre los candidatos | −1,42 | 0,002 |

**Tabla 4.** Coeficiente de ΔPNC sobre el cambio del empleo registrado 2010-2022 (pp de la población de 18 a 64). Efectos fijos de provincia, ponderado por población de 2010, 505 departamentos.

![Figura 3](../figuras/fig3_empleo.png)

**Figura 3.** Cambio del empleo registrado (2010-2022) y cambio de las PNC, descontados los efectos fijos de provincia y los controles elegidos. Cada punto agrupa un 5% de la población.

Con el crecimiento de las pensiones como exposición, el coeficiente se mantiene entre −0,42 y −0,76 en todas las variantes. La tendencia previa y el shock de demanda (la composición sectorial de 2010 ponderada por el crecimiento nacional de cada sector; Goldsmith-Pinkham, Sorkin y Swift, 2020) apenas lo mueven, y el placebo no encuentra asociación entre el crecimiento posterior de las pensiones y el empleo registrado de 2001 a 2010. Una prueba no acompaña: las pensiones a menores, que no están alcanzadas por la incompatibilidad, podrían medir la intensidad local de otorgamiento sin depender del empleo de los adultos, pero su crecimiento no se asocia de manera significativa con la caída del empleo registrado (−0,18, p = 0,45). Esa prueba no confirma ni descarta el resultado principal: puede indicar que la asociación pasa por las pensiones a adultos, que son las alcanzadas por la incompatibilidad, o que el otorgamiento a menores sigue otra lógica.

La última fila requiere una aclaración. En una primera especificación, entre los candidatos estaba el empleo registrado de 2010, pero no el empleo total ni el no registrado del mismo año, aunque cumplen el mismo criterio: son el punto de partida del mercado de trabajo. Con esa omisión el coeficiente es −1,42. Esa magnitud no es creíble como desincentivo: implicaría que por cada pensionado más se perdió casi un empleo y medio, cuando cada pensionado deja a lo sumo uno. La diferencia se explica porque los departamentos donde más crecieron las pensiones partían de mercados de trabajo distintos, y sin esa información el coeficiente mezcla la caída del empleo registrado con la del empleo en general. Se informan las dos estimaciones para que el lector juzgue; la principal es la que aplica el criterio de manera completa.

**¿Importa el cambio de la pregunta del censo?** Si en 2022 la pensión no contributiva se declaró en «otro tipo» con distinta frecuencia según el lugar, parte de ΔPNC sería error de medición. Un error que no se relaciona con el empleo solo atenúa el coeficiente; el riesgo es que se relacione. No hay datos administrativos por departamento para comprobarlo, pero sí por provincia: se comparó la participación de cada provincia en las pensiones del censo con su participación en las pensiones por invalidez de la ejecución presupuestaria, en 2010 y en 2022. El cociente entre ambos años tiene media 1,04 y desvío 0,19: la captura cambió poco en la mayoría de las provincias, aunque en algunas se movió bastante (de 0,56 a 1,47). Sin las provincias donde cambió más de 15% quedan 14 jurisdicciones, y el coeficiente es prácticamente el mismo (−0,59, wild p = 0,002). El resultado no depende del cambio de la pregunta en las provincias. Dentro de cada provincia, la comprobación no es posible.

El resultado sigue sin ser causal. La pensión exige no tener empleo registrado, de modo que una caída del empleo también vuelve elegibles a más personas; y el período incluye la crisis de 2018-2019 y la pandemia, que golpearon de forma desigual entre regiones. Los efectos fijos de provincia y el shock de demanda absorben una parte de esos shocks, pero no la que varió entre departamentos de una misma provincia por otras razones.

### 5.2 ¿Dejar de trabajar o trabajar sin registro?

Que caiga el empleo registrado es compatible con dos historias muy distintas. En una, la gente deja de trabajar; en la otra, sigue trabajando pero sin registrarse. Como el empleo registrado es el total menos el empleo no registrado, la caída se puede descomponer. Para que las partes sumen exacto, las tres regresiones usan los mismos controles: la unión de los que elige el algoritmo para cada una.

| Cambio del empleo (pp de la población de 18 a 64) | 2010-2022 | Placebo 2001-2010 |
|---|---|---|
| Registrado | −0,65 (0,002) | 0,65 (0,261) |
| Total | −0,41 (0,003) | −0,53 (< 0,001) |
| No registrado | 0,24 (0,292) | −1,18 (0,015) |

**Tabla 5.** Coeficiente de ΔPNC; p-valor de wild bootstrap entre paréntesis. Mismos controles en las tres filas de cada columna, efectos fijos de provincia, 505 departamentos. Registrado = total − no registrado. Dofile de Stata.

![Figura 4](../figuras/fig7_mecanismos.png)

**Figura 4.** A: descomposición de la tabla 5, con intervalos del 95% de wild bootstrap. B: cuánto cambia la brecha de empleo no registrado entre pensionados y personas con dificultad sin pensión por cada desvío estándar del peso de la pensión frente al salario local (tabla 6), con tres medidas de salario, sin y con la interacción con el NBI.

Casi dos tercios de la caída del empleo registrado son caída del empleo total y el resto es paso al empleo no registrado. Pero el placebo obliga a leer las dos partes de manera distinta. El empleo total de esos departamentos ya venía cayendo en términos relativos antes de la expansión, con una magnitud parecida (−0,53 entre 2001 y 2010, frente a −0,41 después): esa parte no es nueva. El empleo no registrado, en cambio, cambió de signo: venía cayendo en esos departamentos entre 2001 y 2010 y pasó a crecer, aunque sin significatividad estadística, justo con la expansión de las pensiones. El empleo registrado no tenía tendencia previa. Lo nuevo del período 2010-2022 es, entonces, la caída del empleo registrado acompañada de un giro hacia el empleo no registrado, que es lo que predice el efecto sustitución.

**¿Hay también efecto ingreso?** Si la pensión vuelve innecesario trabajar, el efecto debería ser mayor donde la pensión pesa más frente al salario local. A nivel de departamento, el empleo total cae más donde la pensión pesa más (−0,16 puntos por desvío estándar del peso, wild p = 0,022, con el salario retropolado a 2008), pero ese patrón no resiste el control por la tendencia previa de cada departamento (−0,07, p = 0,177), y lo mismo ocurre con las otras medidas de salario. El motivo es que los departamentos de salarios bajos venían recuperando más empleo a la salida de la crisis de 2001, y una caída posterior puede ser una vuelta a su nivel. Con datos por departamento, el efecto ingreso sobre el empleo total no se distingue de esa reversión. Con el empleo no registrado el patrón es más firme: el giro hacia la informalidad asociado a las pensiones es menor donde la pensión pesa más (−0,26 por desvío estándar, p = 0,007, ya controlada la tendencia previa), aunque se debilita cuando se permite que el efecto varíe también con la pobreza (−0,13, p = 0,050).

La comparación entre personas de un mismo departamento evita ese problema, porque la reversión afecta por igual a todos los que viven allí. Con los microdatos del censo 2010 se comparan, dentro de cada departamento y con controles por sexo, edad, educación, dificultad y tamaño del hogar, a los pensionados (cobran solo una PNC y declaran alguna dificultad) con las personas con dificultad que no cobran ninguna pensión, y se mide si la brecha entre ambos cambia con el peso de la pensión. Hay que tener presente el momento: el censo 2010 es una foto de la mitad de la expansión, no del período 2010-2022 que estudia la sección 5.1. Lo que muestra esta comparación es cómo se comportaban los pensionados que ya existían en 2010 según el salario de su lugar, un mecanismo que plausiblemente se mantuvo en los años siguientes, pero que este corte no puede seguir en el tiempo.

| | Brecha media | Por desvío estándar del peso: salario 2008 | Composición 2001 | Salario 2014 |
|---|---|---|---|---|
| Trabaja | −29,5 (< 0,001) | 1,1 (0,211) | 1,6 (0,012) | 1,3 (0,142) |
| Trabaja registrado | −19,7 (< 0,001) | 2,8 (0,022) | 3,4 (< 0,001) | 3,1 (0,007) |
| Trabaja sin registro | −9,8 (< 0,001) | −1,7 (0,007) | −1,7 (0,003) | −1,8 (0,005) |
| Trabaja sin registro, con interacción NBI | | −1,1 (0,038) | −1,5 (0,003) | −1,2 (0,040) |

**Tabla 6.** Pensionados PNC frente a personas de 18 a 64 años con alguna dificultad que no cobran ninguna pensión, censo 2010 (2,6 millones de personas expandidas). Puntos porcentuales; p-valor de wild bootstrap por provincia entre paréntesis. Efectos fijos de departamento y controles por sexo, edad, educación y tamaño del hogar.

La brecha media no se puede leer como efecto: la pensión exige una incapacidad de 76% o más, así que los pensionados tienen dificultades más graves que el resto. Lo informativo es cómo cambia la brecha. Donde la pensión pesa más frente al salario local, los pensionados tienen menos empleo no registrado que las personas con dificultad sin pensión, y el resultado resiste las tres medidas de salario y el control por pobreza. Es lo que predice el efecto ingreso en el margen informal: donde la pensión alcanza, no hace falta completarla con trabajos ocasionales. La selección probable va además en contra de este resultado: si en los lugares de salarios bajos el otorgamiento fue más laxo, como sugiere la sección 4, los pensionados de allí tendrían dificultades menos graves y trabajarían más, no menos. La brecha en el empleo total, en cambio, no cambia de manera robusta, y la del empleo registrado se achica donde los salarios son bajos, probablemente porque allí casi nadie con dificultad tiene empleo registrado.

Los otros adultos del hogar completan el cuadro. Entre las personas de 18 a 64 años sin pensión, vivir con un pensionado se asocia, con los mismos controles, con 0,95 puntos menos de empleo total (p = 0,002), 5,1 puntos menos de empleo registrado y 4,1 puntos más de empleo no registrado (ambos p < 0,001). La caída del empleo total es chica y es la medida más cercana a un efecto ingreso sobre el hogar. El fuerte paso del registro a la informalidad tiene otra lectura posible, que encaja con las reglas descriptas en la introducción: hasta 2023 la evaluación de la pensión consideraba a los parientes obligados a dar alimentos y la situación del grupo familiar, y el empleo registrado de un familiar era visible en los cruces de datos, mientras que el informal no. Aquí no hay un gradiente según el salario local que resista el control por pobreza.

**En síntesis:** la caída del empleo registrado es robusta y de una magnitud plausible. Lo nuevo de la expansión es el giro hacia el empleo no registrado, en los pensionados y en sus hogares, compatible con el incentivo que creaba la incompatibilidad. El efecto ingreso aparece en el margen informal de los propios pensionados, pero a nivel de departamento no se distingue de la evolución previa del empleo total.

## 6. Pensiones y voto

### Elecciones nacionales

Para cada par de elecciones, la variable explicativa es el crecimiento de las pensiones en ese mismo período, y el voto inicial entra entre los candidatos a control. Si la expansión generó apoyo, la asociación debería aparecer en los años de mayor crecimiento y no antes.

**Un límite que condiciona toda esta sección.** No hay pensiones por departamento y por año: hay dos censos y una serie anual por provincia. El crecimiento de cada departamento entre dos elecciones se reconstruye con un supuesto, y eso cambia qué compara la regresión según el período:

- **Antes de 2010**, cada departamento crece al ritmo de su provincia, en proporción a su nivel de 2010. Dentro de una provincia, entonces, el «crecimiento» no tiene información propia: la regresión compara departamentos con más y menos pensiones en 2010.
- **Después de 2010**, cada departamento recorre su propio cambio entre los censos de 2010 y 2022, al ritmo anual de su provincia. Aquí la variación entre departamentos es real, pero el calendario es provincial.

Por eso los períodos 2003-2007 y 2005-2009 no prueban el crecimiento, sino el stock; y en 2007-2011 y 2009-2013 se mezclan las dos cosas. Si en esos años el voto al FdT mejoró más donde había más pensiones, no se puede saber si fue por la expansión o por cualquier otra característica de esos departamentos. Los resultados de esta sección son, por lo tanto, exploratorios.

| Cambio del voto al FdT | Coeficiente | p (wild) | N |
|---|---|---|---|
| Presidente 2003 → 2007 (placebo) | 0,35 | 0,811 | 503 |
| Presidente 2007 → 2011 | 0,59 | 0,349 | 504 |
| Presidente 2011 → 2015 | 0,45 | 0,239 | 504 |
| Presidente 2015 → 2019 | −2,01 | 0,105 | 504 |
| Presidente 2019 → 2023 | 0,03 | 0,976 | 504 |
| Diputados 2005 → 2009 | −1,20 | 0,605 | 458 |
| Diputados 2009 → 2013 | 1,20 | 0,053 | 485 |
| Diputados 2013 → 2017 | −0,60 | 0,555 | 499 |
| Diputados 2017 → 2021 | −2,38 | 0,306 | 502 |

**Tabla 7.** Cambio del porcentaje de votos positivos del FdT (pp) sobre el crecimiento de las PNC entre las dos elecciones. Controles elegidos por doble selección, efectos fijos de provincia, ponderado por votos positivos de 2011. Dofile de Stata.

![Figura 5](../figuras/fig5_coeficientes.png)

**Figura 5.** Coeficiente de ΔPNC e intervalo de confianza del 95% de wild bootstrap, con controles elegidos (dofile de Stata). A: empleo registrado (tabla 4, filas 1 a 4). B: voto presidencial al FdT. C: voto al FdT a diputados.

Ningún período es significativo al 5%. El más cercano es diputados 2009-2013, que coincide con los años de mayor expansión (de 372.715 a 917.394 pensiones): 1,20 puntos de voto al FdT por cada punto de PNC, con p = 0,053. Las presidenciales no muestran asociación en ningún período. Con siete comparaciones posteriores al inicio de la expansión, aun un p-valor algo menor a 0,05 podría aparecer por azar (la corrección de Bonferroni exige 0,05/7 ≈ 0,007). La evidencia nacional no muestra que la expansión haya mejorado el voto al FdT.

### Elecciones a gobernador

El vínculo con los pensionados puede pasar por el gobierno provincial. Por eso se estima, en cada provincia y elección por separado, la relación entre el crecimiento de las pensiones y el cambio del voto a la lista alineada con el FpV o el FdT, y las estimaciones se resumen con un meta-análisis de efectos aleatorios (DerSimonian y Laird, 1986). Se distinguen las elecciones donde gobernaba el peronismo o el FpV (Buenos Aires, Chaco, Entre Ríos, Jujuy, La Pampa, Mendoza, Salta, San Juan y Tucumán).

| Muestra | Estimaciones | Modelo simple | Con controles elegidos |
|---|---|---|---|
| Gobernador PJ-FpV | 16 | 3,18 (< 0,001); 16 positivas | 0,93 (0,136); 12 positivas |
| PJ-FpV sin Buenos Aires | 13 | 3,24 (< 0,001); 13 positivas | 1,00 (0,140); 10 positivas |
| Sin gobernador PJ-FpV | 13 | 0,81 (0,292); 7 positivas | −0,98 (0,189); 3 positivas |
| PJ-FpV, se presenta el gobernador en ejercicio | 7 | 1,99 (0,037); 7 positivas | 0,47 (0,719); 6 positivas |
| PJ-FpV, cambia el candidato | 9 | 4,22 (0,002); 9 positivas | 1,07 (0,133); 6 positivas |

**Tabla 8.** Media del coeficiente de crecimiento de las PNC (efectos aleatorios), p-valor y estimaciones positivas. Modelo simple: crecimiento y voto inicial. Con controles elegidos: doble selección con LASSO. Errores robustos (HC3) en cada provincia y elección.

![Figura 6](../figuras/fig6_gobernador.png)

**Figura 6.** Estadístico t del coeficiente de crecimiento de las PNC en cada provincia y elección a gobernador (modelo con controles elegidos). Las líneas punteadas marcan ±1,96.

En el modelo simple, donde gobernaba el peronismo o el FpV las estimaciones son todas positivas y no dependen de Buenos Aires; donde no, el promedio no se distingue de cero. Pero ese resultado no resiste los controles: con ellos, el promedio baja de 3,18 a 0,93 y deja de ser significativo (p = 0,14), aunque 12 de las 16 estimaciones siguen siendo positivas. Parte de la explicación es técnica: cada regresión tiene entre 16 y 133 departamentos, y con tan pocas observaciones el algoritmo elige varios controles y las estimaciones individuales se vuelven muy imprecisas (figura 6). Tampoco hay diferencia entre las elecciones en que se presenta el gobernador y aquellas en que cambia el candidato (p = 0,18 en el modelo simple y 0,69 con controles). Estos resultados tienen además dos límites: el alineamiento y la continuidad del candidato son codificaciones propias, y la mitad de las elecciones son anteriores a 2015, donde el crecimiento de cada departamento depende en buena parte de su nivel de 2010. Un mayor apoyo donde crecieron las pensiones es compatible con clientelismo, pero también con voto retrospectivo: los estudios sobre transferencias en América Latina encuentran que aumentan el apoyo al oficialismo (De La O, 2013; Araújo, 2021), y este diseño no distingue entre ambas explicaciones.

## 7. Conclusiones

Las tres afirmaciones del debate público reciben respuestas distintas de los datos.

**Reparto.** La afirmación se sostiene en parte, pero no como suele formularse. Dentro de cada provincia las pensiones se ordenan por pobreza, que es requisito de la norma: de forma débil en el nivel, con claridad en su crecimiento entre 2010 y 2022, y en todo caso menos que en proporción al grupo elegible estimado. Las dificultades declaradas no explican el reparto. La desproporción grande está entre provincias: con iguales dificultades y pobreza, las pensiones difieren en más del doble.

**Empleo.** Es el resultado más sólido y el centro del trabajo. Donde más crecieron las pensiones cayó más el empleo registrado (−0,63 por punto de PNC), sin tendencia previa y con una magnitud estable en las verificaciones; la única que no acompaña es la que usa las pensiones a menores como exposición. Lo nuevo de la expansión es el giro hacia el empleo no registrado, en los pensionados y en sus hogares, compatible con el incentivo que creaba la incompatibilidad y con una evaluación que miraba al grupo familiar. Hay una señal de efecto ingreso en el margen informal de los propios pensionados, mayor donde la pensión pesa más frente al salario local, pero la caída del empleo total de los departamentos no se distingue de su evolución previa.

**Voto.** Es la pregunta con menos respaldo, porque las pensiones por departamento y año se reconstruyen a partir de la serie provincial y, antes de 2010, solo reflejan el nivel de cada departamento. Con esa salvedad, en las elecciones nacionales no hay ningún resultado significativo. En las elecciones a gobernador aparece una asociación positiva donde gobernaba el peronismo o el FpV, pero solo en el modelo simple: con los controles elegidos deja de ser significativa. Los datos no muestran que la expansión de las pensiones haya mejorado el voto al FdT.

**Límites.** Son asociaciones, no efectos causales. La medida de dificultades no mide incapacidad laboral; la categoría censal de la pensión cambió entre 2010 y 2022 (la prueba por provincia no cambia el resultado del empleo, pero dentro de cada provincia no se puede comprobar); la serie departamental anual de pensiones es una aproximación a partir de la provincial; los controles se eligieron con los mismos datos; el salario local es el registrado, no el de quien trabaja sin registro; los mecanismos individuales son de 2010, a mitad de la expansión; y faltan Formosa, Santiago del Estero, Misiones y Catamarca en el voto a gobernador.

## Bases de datos

- Censos 2001, 2010 y 2022 (INDEC), microdatos: [github.com/pachadotdev/redatam-microdata (versión 2.0.2)](https://github.com/pachadotdev/redatam-microdata/releases/tag/2.0.2).
- Salario mediano de los asalariados registrados por departamento de residencia, 2014-2023 (CEP XXI, con datos del SIPA): [cdn.produccion.gob.ar/cdn-cep/datos-por-departamento/salarios/w_median_depto_total.csv](https://cdn.produccion.gob.ar/cdn-cep/datos-por-departamento/salarios/w_median_depto_total.csv).
- Salario promedio del sector privado registrado por provincia y sector, 2007-2023 (CEP XXI): [datos.gob.ar/dataset/produccion-salarios-promedio-mediano-por-provincia-sector-actividad](https://datos.gob.ar/dataset/produccion-salarios-promedio-mediano-por-provincia-sector-actividad).
- Elecciones presidenciales 2003-2019 y de diputados 2005-2017, por mesa: [github.com/PoliticaArgentina/data_warehouse](https://github.com/PoliticaArgentina/data_warehouse/tree/master/electorAr/data/escrutinios_provisorios).
- Elecciones legislativas 2021, por mesa (Dirección Nacional Electoral): [datos.gob.ar/dataset/interior-resultados-provisionales-elecciones-2021](https://datos.gob.ar/dataset/interior-resultados-provisionales-elecciones-2021).
- Elección presidencial 2023, por mesa: [github.com/cnavarreteliz/atlas-elections-data](https://github.com/cnavarreteliz/atlas-elections-data/blob/main/data_output/Argentina/2023_first_round_polling_station.csv.gz).
- Elecciones a gobernador por departamento (Datina, CC BY 4.0): [github.com/germanargsmart/datina](https://github.com/germanargsmart/datina).
- Cuenta de Inversión 2006 (pensiones por provincia): [economia.gob.ar/hacienda/cgn/cuenta/2006/tomoii/16jur85.htm](https://www.economia.gob.ar/hacienda/cgn/cuenta/2006/tomoii/16jur85.htm); ejecución presupuestaria anual: `dgsiaf-repo.mecon.gob.ar/repository/pa/datasets/AAAA/credito-anual-AAAA.zip` (AAAA = 2003-2023).
- Bases procesadas, dofiles y scripts: [github.com/santimsoler/PNC-efectos-sobre-empleo-y-electorales](https://github.com/santimsoler/PNC-efectos-sobre-empleo-y-electorales).

## Referencias

- ACIJ (2024). *Pensiones por discapacidad. Algunos aportes a la discusión pública*. Asociación Civil por la Igualdad y la Justicia.
- Ahrens, A., Hansen, C. B. y Schaffer, M. E. (2020). lassopack: Model selection and prediction with regularized regression in Stata. *The Stata Journal*, 20(1), 176-235.
- Araújo, V. (2021). Do anti-poverty policies sway voters? Evidence from a meta-analysis of Conditional Cash Transfers. *Research & Politics*, 8.
- Belloni, A., Chernozhukov, V. y Hansen, C. (2014). Inference on treatment effects after selection among high-dimensional controls. *The Review of Economic Studies*, 81(2), 608-650.
- Cameron, A. C., Gelbach, J. B. y Miller, D. L. (2008). Bootstrap-based improvements for inference with clustered errors. *The Review of Economics and Statistics*, 90(3), 414-427.
- Danel, P. M. y Gabrinetti, M. A. (2018). Pensiones no contributivas y personas en situación de discapacidad: tensiones entre protección social y capacitismo. Repositorio Institucional CONICET.
- De La O, A. L. (2013). Do Conditional Cash Transfers Affect Electoral Behavior? Evidence from a Randomized Experiment in Mexico. *American Journal of Political Science*, 57(1), 1-14.
- DerSimonian, R. y Laird, N. (1986). Meta-analysis in clinical trials. *Controlled Clinical Trials*, 7(3), 177-188.
- Garganta, S. y Gasparini, L. (2015). The impact of a social program on labor informality: The case of AUH in Argentina. *Journal of Development Economics*, 115, 99-110.
- Goldsmith-Pinkham, P., Sorkin, I. y Swift, H. (2020). Bartik instruments: What, when, why, and how. *American Economic Review*, 110(8), 2586-2624.
- Mareño Sempertegui, M. y Britos, N. (2020). Transformaciones normativas recientes en el derecho a la seguridad social de las personas con discapacidad en Argentina. *GAPP. Gestión y Análisis de Políticas Públicas*, 24, 86-105.
- Rofman, R., Apella, I. y Vezza, E. (eds.) (2013). *Más allá de las pensiones contributivas. Catorce experiencias en América Latina*. Banco Mundial.
- Roodman, D., Nielsen, M. Ø., MacKinnon, J. G. y Webb, M. D. (2019). Fast and wild: Bootstrap inference in Stata using boottest. *The Stata Journal*, 19(1), 4-60.
- Webb, M. D. (2023). Reworking wild bootstrap-based inference for clustered errors. *Canadian Journal of Economics*, 56(3), 839-858.

**Normativa:** Ley 13.478, art. 9; Decreto 432/1997; Decreto 7/2023; Decreto 566/2023; Decreto 843/2024; ley de emergencia en discapacidad (2025); Ley 27.829 (sancionada el 19 de noviembre de 2026, Boletín Oficial del 16 de diciembre de 2026).

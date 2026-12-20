# Pensiones no contributivas por invalidez: ¿menos empleo registrado y más votos?

Evidencia por departamento con los censos 2001, 2010 y 2022 y las elecciones nacionales y provinciales 2003-2023.

Lic. Santiago Martínez Soler · Desarrollo Económico Aplicado · Maestría en Economía Aplicada (FCE-UBA)

## Pregunta

Las pensiones no contributivas (PNC) por invalidez laboral exigen una incapacidad total y permanente (66% o más de la capacidad laboral) y no tener ingresos suficientes, y son incompatibles con un empleo registrado. Desde mediados de los 2000 se multiplicaron y se concentraron en el norte del país. Hay tres críticas habituales a esa expansión:

1. **Reparto:** se habrían otorgado más por la situación social que por la incapacidad, que es el requisito legal.
2. **Trabajo:** desalentarían el empleo registrado.
3. **Voto:** habrían servido para ganar votos.

## Estrategia

- **Unidad:** departamento (505 departamentos de 23 provincias; la Ciudad de Buenos Aires es una unidad; Tierra del Fuego queda afuera porque sus departamentos cambiaron de código entre censos).
- **PNC:** proporción de personas de 18 a 59 años que cobran solo una PNC, sin las mujeres con 7 hijos o más (para aproximar las pensiones por invalidez) y sin quienes declaran un empleo registrado.
- **Diferencias largas con efectos fijos de provincia:** se compara el cambio de cada departamento con el de otros de su misma provincia y placebos con los cambios anteriores a la expansión.
- **Controles elegidos por un algoritmo (especificación principal):** doble selección con LASSO (Belloni, Chernozhukov y Hansen, 2014; penalidad rigurosa, `rlasso` de lassopack) entre pobreza, educación, estructura productiva, empleo público, ruralidad, empleo registrado, discapacidad, pensiones de 2010, población y sus cuadrados. La especificación anterior (cinco controles fijos de 2001) queda como robustez.
- **Voto:** para cada elección se usa el crecimiento de las PNC en el mismo período, con una serie anual por provincia reconstruida de la ejecución presupuestaria (`src/52`) y repartida a los departamentos (`src/57`). Las elecciones a gobernador se estiman por separado en cada provincia y elección, y se resumen con un meta-análisis.
- **Por qué censos y no la EPH:** la EPH solo cubre los grandes aglomerados urbanos, donde las PNC pesan menos (en 2022, 3,6% de la población de 18 a 59 años frente a 6,7% en el resto del país); hasta 2023 no distingue las pensiones no contributivas de las contributivas, y hay pocos pensionados por aglomerado y trimestre.
- Son asociaciones, no efectos causales, y en el empleo la relación puede ir en los dos sentidos.
- Con 23 provincias, además de los errores agrupados se informan p-valores de wild cluster bootstrap (pesos de Webb, 9.999 repeticiones).

## Resultados

**1. Reparto: las pensiones crecieron donde había más pobreza, no donde había más personas con dificultades.** El censo 2010 pregunta por *alguna* dificultad o limitación permanente (no por la incapacidad del 76% que exige la pensión), y quienes ya cobraban la pensión declaran la dificultad: la proporción total contiene a los propios pensionados. Por eso se usa la proporción de 18 a 59 años con alguna dificultad **y sin jubilación ni pensión** (`dif_sinpen`, `src/71`). Coeficientes por desvío estándar (p de wild bootstrap), con las dos variables juntas:

| Especificación | Nivel 2022: dificultades | Nivel 2022: pobreza | Aumento: dificultades | Aumento: pobreza |
|---|---|---|---|---|
| Controles elegidos (LASSO) | +0,25 (0,372) | +0,75 (0,124) | +0,29 (0,112) | +0,52 (0,008) |
| Controles fijos de 2001 | +0,04 (0,896) | +1,23 (0,003) | +0,20 (0,320) | +0,68 (0,003) |
| Sin controles | −0,77 (0,044) | +2,85 (< 0,001) | −0,37 (0,009) | +1,40 (< 0,001) |

La pobreza es positiva en todas las especificaciones. En el nivel, con los controles elegidos pierde significatividad porque el algoritmo elige el empleo registrado de 2001, otra cara de la pobreza; en el aumento 2010-2022 resiste (+0,52, p = 0,008). Con la medida sin corregir, el nivel parecía seguir a las dificultades (+1,53): era el efecto de los pensionados dentro de la medida. En 14 departamentos los pensionados de 2022 superan a todas las personas de 18 a 59 años con alguna dificultad declarada en 2010.

**2 y 3. Empleo registrado y voto** (controles elegidos por el algoritmo; resultados del dofile de Stata, `resultados/pnc_empleo_voto.log`). FdT: Frente para la Victoria (2003-2015), Frente de Todos (2019 y 2021) y Unión por la Patria (2023). En el voto, la explicativa es el crecimiento de las PNC en el mismo período que cada elección.

| Resultado | Coeficiente de ΔPNC | p | p (wild bootstrap) |
|---|---|---|---|
| Empleo registrado 2010-2022 | −0,63 | 0,001 | < 0,001 |
| Placebo: empleo registrado 2001-2010 | +0,68 | 0,212 | 0,215 |
| Empleo registrado, con tendencia previa | −0,70 | 0,001 | < 0,001 |
| Empleo registrado, con shock de demanda (Bartik) | −0,64 | 0,001 | < 0,001 |
| Empleo total 2010-2022 (controles comunes) | −0,41 | < 0,001 | 0,003 |
| Empleo no registrado 2010-2022 (controles comunes) | +0,24 | 0,194 | 0,292 |
| Empleo total placebo 2001-2010 (controles comunes) | −0,53 | 0,002 | < 0,001 |
| Empleo no registrado placebo 2001-2010 (controles comunes) | −1,18 | 0,046 | 0,015 |
| Voto presidencial al FdT 2003 → 2007 (placebo) | +0,35 | 0,807 | 0,811 |
| Voto presidencial al FdT 2007 → 2011 | +0,59 | 0,331 | 0,349 |
| Voto presidencial al FdT 2011 → 2015 | +0,45 | 0,217 | 0,239 |
| Voto presidencial al FdT 2015 → 2019 | −2,01 | < 0,001 | 0,105 |
| Voto presidencial al FdT 2019 → 2023 | +0,03 | 0,976 | 0,976 |
| Voto al FdT a diputados 2005 → 2009 | −1,20 | 0,362 | 0,605 |
| Voto al FdT a diputados 2009 → 2013 | +1,20 | 0,054 | 0,053 |
| Voto al FdT a diputados 2013 → 2017 | −0,60 | 0,560 | 0,555 |
| Voto al FdT a diputados 2017 → 2021 | −2,38 | 0,225 | 0,306 |

En el empleo registrado el signo negativo se repite en las verificaciones de `do/pnc_robustez.do`: con todos los pensionados no contributivos (−0,42), con las dificultades sin pensión entre los candidatos (−0,54), con controles fijos (−0,76) y sin las provincias donde la captura censal de las PNC cambió más de 15% (−0,59). La excepción es la exposición por pensiones a menores (−0,18, p = 0,45). Sin el empleo total y no registrado de 2010 entre los candidatos el coeficiente es −1,42, más de un empleo por pensionado, que no puede ser solo desincentivo. La caída se descompone en empleo total (que ya caía antes de la expansión) y paso al empleo no registrado (que cambió de signo). Con los microdatos del censo 2010, los pensionados tienen menos empleo no registrado donde la pensión pesa más frente al salario local (efecto ingreso). La relación puede ir en los dos sentidos. En el voto nacional ningún período es significativo al 5%; el más cercano es diputados 2009-2013 (+1,20, p = 0,053). En el voto a gobernador, con una regresión por provincia y elección, el crecimiento de las PNC se asocia positivamente con el voto al oficialismo donde gobernaba el peronismo o el FpV en el modelo simple (16 de 16 estimaciones; media +3,18, p < 0,001), pero con los controles elegidos la media baja a +0,93 y deja de ser significativa (p = 0,14). Antes de 2010 el crecimiento y el stock de cada departamento no se pueden separar. Todos los resultados del informe salen de los dos dofiles de Stata (logs en `resultados/`). Los scripts de Python del repositorio fueron la primera versión del análisis y quedan como referencia.

El informe completo está en [`informe/PNC_empleo_y_voto.pdf`](informe/PNC_empleo_y_voto.pdf).

## Cómo correrlo

En Stata (versión 16 o posterior), con la carpeta raíz del repositorio como directorio de trabajo:

```stata
do do/pnc_empleo_voto.do    // entrega: una etapa por pregunta (reparto, empleo, voto nacional)
do do/pnc_robustez.do       // el resto del informe: reparto, verificaciones del empleo, mecanismos y gobernador
do do/graficos.do           // figuras en figuras/
```

`pnc_empleo_voto.do` usa `data/base_modelos.dta`; `pnc_robustez.do` usa además `data/panel_gobernador.dta`, `data/captura_censal_provincias.csv`, `data/gobernadores_candidato.csv`, los salarios de `data/salarios/` y las celdas del censo 2010 de `data/censo/censo2010_hogar_pnc_celdas.csv`. Ambas están en el repositorio. Para reconstruirlas desde las bases de origen: `do do/00_construir_bases.do` (la base de modelos) y `python src/66_base_modelos.py` (el panel de gobernador). El dofile de modelos usa los comandos `boottest` (Roodman y otros, 2019) y `rlasso` (lassopack; Ahrens, Hansen y Schaffer, 2020); si no están instalados, los instala con `ssc install`. La salida queda en `resultados/pnc_empleo_voto.log` (y `resultados/pnc_robustez.log`). Las figuras de `figuras/` y del informe se hicieron en Python con el mismo diseño; `graficos.do` las reemplaza por las de Stata.

Scripts de Python de la primera versión del análisis (requieren pandas, numpy, scipy y scikit-learn; el informe usa los resultados de Stata):

```
python src/48_ml_robustez.py                          # crecimiento no explicado y double machine learning
python src/62_empleo_controles_seleccionados.py       # empleo: principal, placebo, Bartik, educacion
python src/65_especificacion_principal.py             # voto nacional con controles elegidos
python src/71_q1_dificultad_sin_pension.py           # reparto (dificultades sin pensionados y pobreza)
python src/83_empleo_candidatos_ampliados.py         # empleo registrado, especificación principal
python src/82_descomposicion_empleo.py               # empleo total y no registrado con controles comunes
python src/81_efecto_ingreso_hogar.py                # mecanismos con microdatos del censo 2010 (~16 min)
python src/64_diagnostico_y_gobernador_por_eleccion.py  # gobernador por provincia y eleccion; diferencias con la especificacion anterior
python src/63_voto_stock_crecimiento_completo.py      # stock y crecimiento (exploratorio)
python src/68_construir_informe.py                    # informe en PDF desde el .md (pandoc y wkhtmltopdf)
```

## Estructura

```
data/
  base_analisis.dta                     base por departamento (censos, discapacidad, controles 2001, votos)
  base_modelos.dta                      base_analisis + PNC anual, Bartik y educacion (la que usa el dofile de modelos)
  panel_gobernador.dta (y .csv)         departamento x eleccion a gobernador (src/66)
  pnc_invalidez_provincias_anual.csv    serie provincial anual de PNC por invalidez, 2003-2023 (src/52)
  pnc_departamento_anual.csv            PNC por departamento y año (src/57)
  elecciones_provinciales/              gobernador por departamento (Datina) y resultados por eleccion
  censo/                                Bartik, educacion y rama de actividad por departamento
  presupuesto/                          extracto de la ejecucion presupuestaria
  gobernadores_alineamiento.csv         alineamiento de cada gobernador con el FpV (codificacion propia)
  resultados_*.csv                      resultados de los scripts de Python (resultados_stata*.csv: de los dofiles)
  regiones.dta                          discapacidad y PNC por region
  censo2001_dpto_aglo.dta, censo2010_dpto_aglo.dta, censo2022_dpto_aglo.dta
  discapacidad_dpto.dta (y .csv)        discapacidad 2010 y NBI 2001 por departamento
  controles2001_dpto.dta (y .csv)       educacion, rama, empleo publico y ruralidad 2001
  pnc_edades_dpto.dta (y .csv)          pensionados y poblacion por edad 2010 y 2022; discapacidad por edad 2010
  discapacidad_regiones_indec.dta (y .csv)  discapacidad por region 2002-03 y 2018 y certificado 2018 (INDEC)
  pnc_invalidez_provincias_2006.dta (y .csv)  PNC por invalidez por provincia, 2006 (Cuenta de Inversion 2006)
  votos_presidente_dpto_2007_2023.dta (y .csv)
  votos_diputados_dpto_2005_2017.dta (y .csv)
  votos_diputados_dpto_2021.dta (y .csv)
  votos_presidente_dpto_2003.dta (y .csv)  voto presidencial al FdT 2003 (placebo)
  elecciones/diputados_2021_seccion.csv  DINE 2021, votos a diputados por seccion y agrupacion
  listas_elegidas.csv                   lista del FdT usada en cada provincia y año (diputados)
  dpto2022.csv                          nombres y códigos de departamentos del INDEC
do/
  00_construir_bases.do                 construye base_analisis.dta, base_modelos.dta y regiones.dta
  pnc_empleo_voto.do                    dofile de la entrega: 3 etapas, especificación principal y verificaciones clave
  pnc_robustez.do                       todo lo que no está en el dofile principal: tablas 2 y 3, filas 5 a 9 de la tabla 4, captura censal, mecanismos (tabla 6) y gobernador (tabla 8)
  graficos.do                           figuras 1 a 5
src/
  44_votos_departamento.py              voto presidencial por departamento desde los datos por mesa
  45_votos_diputados.py                 voto a diputados por departamento desde los datos por mesa
  46_discapacidad_censos.py             discapacidad 2010 y NBI 2001 desde los microdatos censales
  47_controles_2001.py                  controles de 2001 desde los microdatos censales
  48_ml_robustez.py                     crecimiento no explicado y double machine learning
  49_pnc_edades_censos.py               pensionados por edad (2010 y 2022) y discapacidad por edad (2010)
  50_votos_diputados_2021.py            voto al FdT a diputados 2021 por departamento
  51_votos_presidente_2003.py           voto presidencial al FdT 2003 por departamento
  52_pnc_presupuesto_provincias.py      serie provincial anual de PNC por invalidez desde el presupuesto
  53_panel_provincial.py                panel provincial (asignacion y voto entre provincias)
  54_bartik_censal.py                   shock de demanda censal
  55_gobernador_departamentos.py        voto a gobernador por departamento (Datina)
  56-58                                 gobernador y voto en el mismo periodo (56: estimador; 57: PNC por departamento y año)
  59_seleccion_controles.py             doble seleccion con LASSO (BCH 2014)
  60_alineamiento_gobernador.py         heterogeneidad por alineamiento del gobernador
  61, 63                                stock y crecimiento de PNC en el voto
  62_empleo_controles_seleccionados.py  empleo con controles elegidos
  64_diagnostico_y_gobernador_por_eleccion.py  diferencias con la especificacion anterior; gobernador por eleccion
  65_especificacion_principal.py        reparto y voto nacional con controles elegidos
  69_regularizadores_q1.py              reparto: LASSO, ridge y elastic net por validacion cruzada (exploratorio)
  70_gobernador_repite_o_cambia.py      gobernador: ¿cambia la asociacion si cambia el candidato oficialista?
  71_q1_dificultad_sin_pension.py       reparto con la medida de dificultades sin pensionados (principal)
  72_q1_proporcionalidad.py             reparto: proporcionalidad al grupo elegible (dificultad x pobreza) y diferencias entre provincias
  66_base_modelos.py, 67_figuras_principal.py, 68_construir_informe.py
informe/
  PNC_empleo_y_voto.pdf
  PNC_empleo_y_voto.md
figuras/
resultados/                             log de Stata y salidas de 48_ml_robustez.py
```

## Fuentes de datos

- **Censos 2001, 2010 y 2022 (INDEC):** https://www.indec.gob.ar . Microdatos en formato abierto: https://github.com/pachadotdev/redatam-microdata (versión 2.0.2). Los archivos `censo*_dpto_aglo` se construyen con el script `37a_censos_procesar.py` de https://github.com/santimsoler/replica-auh-informalidad ; los de discapacidad, controles y edades, con `src/46`, `src/47` y `src/49`.
- **Encuesta Nacional de Personas con Discapacidad 2002-2003 (INDEC):** prevalencia por región en *Aquí se cuenta* 14: https://www.indec.gob.ar/micro_sitios/webcenso/aquisecuenta/aqui14.pdf
- **Estudio Nacional sobre el Perfil de las Personas con Discapacidad 2018 (INDEC):** https://www.indec.gob.ar/ftp/cuadros/poblacion/estudio_discapacidad_12_18.pdf
- **Ejecución presupuestaria anual (Dirección de Presupuesto), por año:** https://dgsiaf-repo.mecon.gob.ar/repository/pa/datasets/AAAA/credito-anual-AAAA.zip (AAAA = 2003 a 2023).
- **Elecciones a gobernador por departamento (Datina, CC BY 4.0):** https://github.com/germanargsmart/datina
- **PNC por provincia 2006 (Cuenta de Inversión 2006, Ministerio de Desarrollo Social):** https://www.economia.gob.ar/hacienda/cgn/cuenta/2006/tomoii/16jur85.htm
- **Elecciones presidenciales 2003-2019 y diputados 2005-2017 (DINE, provisorios por mesa):** https://github.com/PoliticaArgentina/data_warehouse/tree/master/electorAr/data/escrutinios_provisorios
- **Elecciones legislativas 2021 (DINE, provisorios por mesa):** https://datos.gob.ar/dataset/interior-resultados-provisionales-elecciones-2021 (archivo https://www.argentina.gob.ar/sites/default/files/2021-provisorios_generales.zip)
- **Elección presidencial 2023 (DINE, provisorios por mesa):** https://github.com/cnavarreteliz/atlas-elections-data/blob/main/data_output/Argentina/2023_first_round_polling_station.csv.gz

## Referencias

- Ahrens, A., Hansen, C. B. y Schaffer, M. E. (2020). lassopack: Model selection and prediction with regularized regression in Stata. *The Stata Journal*, 20(1), 176-235.
- Araújo, V. (2021). Do anti-poverty policies sway voters? Evidence from a meta-analysis of Conditional Cash Transfers. *Research & Politics*, 8.
- Belloni, A., Chernozhukov, V. y Hansen, C. (2014). Inference on treatment effects after selection among high-dimensional controls. *The Review of Economic Studies*, 81(2), 608-650.
- Chernozhukov, V., Chetverikov, D., Demirer, M., Duflo, E., Hansen, C., Newey, W. y Robins, J. (2018). Double/debiased machine learning for treatment and structural parameters. *The Econometrics Journal*, 21(1), C1-C68.
- De La O, A. L. (2013). Do Conditional Cash Transfers Affect Electoral Behavior? Evidence from a Randomized Experiment in Mexico. *American Journal of Political Science*, 57(1), 1-14.
- DerSimonian, R. y Laird, N. (1986). Meta-analysis in clinical trials. *Controlled Clinical Trials*, 7(3), 177-188.
- Garganta, S. y Gasparini, L. (2015). The impact of a social program on labor informality: The case of AUH in Argentina. *Journal of Development Economics*, 115, 99-110.
- Goldsmith-Pinkham, P., Sorkin, I. y Swift, H. (2020). Bartik instruments: What, when, why, and how. *American Economic Review*, 110(8), 2586-2624.
- Mareño Sempertegui, M. y Britos, N. (2020). Transformaciones normativas recientes en el derecho a la seguridad social de las personas con discapacidad en Argentina. *GAPP*, 24, 86-105.
- Cameron, A. C., Gelbach, J. B. y Miller, D. L. (2008). Bootstrap-based improvements for inference with clustered errors. *The Review of Economics and Statistics*, 90(3), 414-427.
- Roodman, D., Nielsen, M. Ø., MacKinnon, J. G. y Webb, M. D. (2019). Fast and wild: Bootstrap inference in Stata using boottest. *The Stata Journal*, 19(1), 4-60.
- Webb, M. D. (2023). Reworking wild bootstrap-based inference for clustered errors. *Canadian Journal of Economics*, 56(3), 839-858.

## Estudio de caso: Goya por circuito electoral (`src/85`)

Baja el diseño a los circuitos de un departamento de Corrientes, el de Goya, donde las PNC pesan mucho. Es descriptivo: hay 7 unidades comparables entre 2011 y 2023 (en 2011 no existía el 12C, que salió del 12A, y el 13A cambió mucho de tamaño), y la PNC de 2010 sale de la muestra del cuestionario ampliado.

- **PNC:** misma definición que el resto del trabajo (18 a 59 años, solo PNC, sin madres de 7 hijos ni empleo registrado).
- **Circuitos:** límites 2025 de [tartagalensis/circuitos_electorales_AR](https://github.com/tartagalensis/circuitos_electorales_AR) (mapa electoral de la DINE). Los radios se reparten entre las construcciones detectadas por satélite (Overture Maps) y cada construcción cae en un circuito. En la ciudad, electores 2023 sobre población 2022 da 0,66 a 0,80; en los rurales el ajuste es peor (13+13A: 1,43; 15: 0,48).
- **Voto:** FdT sobre votos positivos, presidente, 2007-2023 (escrutinios provisorios por mesa).

| Unidad | PNC 2010 | PNC 2022 | Cambio PNC | FdT 2011 | FdT 2023 | Cambio FdT 2011-2023 |
|---|---|---|---|---|---|---|
| 12 | 3,9 | 7,5 | 3,6 | 56,4 | 28,1 | -28,3 |\n| 12A+12C | 6,7 | 12,0 | 5,3 | 70,9 | 43,5 | -27,4 |\n| 12B | 9,6 | 15,4 | 5,8 | 82,2 | 56,4 | -25,9 |\n| 13+13A | 9,2 | 14,1 | 4,9 | 81,5 | 45,7 | -35,9 |\n| 14 | 8,1 | 16,2 | 8,2 | 75,6 | 62,2 | -13,4 |\n| 15 | 10,0 | 15,3 | 5,3 | 81,3 | 63,7 | -17,6 |\n| 16 | 13,0 | 21,1 | 8,1 | 84,3 | 63,1 | -21,3 |\n
- **Nivel:** donde hay más PNC se vota más al FdT (correlación 0,94 entre circuitos, ponderada por electores). Es la misma geografía de la pobreza y de lo rural, no un efecto.
- **Cambio:** el FdT cayó en todos los circuitos entre 2011 y 2023, pero menos donde más crecieron las PNC (correlación 0,60; 2,4 puntos de voto por punto de PNC). Lo arrastran dos circuitos rurales (14 y 16) y no aparece entre 2019 y 2023. Con 7 unidades no se puede separar de la ruralidad: es coherente con el resultado nacional, que en el voto presidencial no es significativo.
- La AUH no se puede medir con el censo (no pregunta por ella), así que el caso se limita a las PNC.

![Goya](figuras/goya_circuitos_pnc_voto.png)

## Corrientes: departamentos y circuitos (`src/86_provincia_circuitos_pnc_voto.py`)

Extiende el caso de Goya a toda la provincia, con la misma definición de PNC (la que declara el censo, subdeclarada). Las unidades comparables de circuitos y el voto por circuito vienen del repositorio [Analisis-electoral-a-nivel-cirucito-del-fpv](https://github.com/santimsoler/Analisis-electoral-a-nivel-cirucito-del-fpv). Los radios 2010 y 2022 se reparten entre circuitos por las construcciones (Overture).

- **25 departamentos:** la PNC de 18 a 59 va de 4,5% en Capital a 22,7% en San Roque (2022). La correlación con el voto a UxP 2023 es +0,57. La del cambio de la PNC 2010-2022 con el cambio del voto 2011-2023 es +0,23.
- **Circuitos (92 con padrón coherente, ponderados por electores):** la correlación de la PNC 2022 con el voto a UxP 2023 es +0,80. La del cambio de la PNC 2010-2022 con el cambio del voto 2011-2023 es +0,26, con una pendiente de 0,90 puntos de voto por punto de PNC. Hasta 2019 era más fuerte (+0,52 y 1,44): en 2023 el voto cayó en todos lados, incluso donde más crecieron las pensiones.
- **Datos:** `data/provincias/18/pnc_voto_departamentos.csv` y `pnc_voto_circuitos.csv`. **Figura:** `figuras/corrientes_pnc_voto.png`.

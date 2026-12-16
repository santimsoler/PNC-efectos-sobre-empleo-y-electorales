# Pensiones no contributivas por invalidez: ¿menos empleo registrado y más votos?

Evidencia por departamento con los censos 2001, 2010 y 2022 y las elecciones nacionales 2005-2023.

Lic. Santiago Martínez Soler · Desarrollo Económico Aplicado · Maestría en Economía Aplicada (FCE-UBA)

## Pregunta

Las pensiones no contributivas (PNC) por invalidez laboral exigen una incapacidad total y permanente (66% o más de la capacidad laboral) y no tener ingresos suficientes, y son incompatibles con un empleo registrado. Desde mediados de los 2000 se multiplicaron y se concentraron en el norte del país. Hay tres críticas habituales a esa expansión:

1. **Reparto:** se habrían otorgado más por la situación social que por la discapacidad.
2. **Trabajo:** desalentarían el empleo registrado.
3. **Voto:** habrían servido para ganar votos.

## Estrategia

- **Unidad:** departamento (505 departamentos de 23 provincias; la Ciudad de Buenos Aires es una unidad; Tierra del Fuego queda afuera porque sus departamentos cambiaron de código entre censos).
- **PNC:** proporción de personas de 18 a 59 años que cobran solo una PNC, sin las mujeres con 7 hijos o más (para aproximar las pensiones por invalidez) y sin quienes declaran un empleo registrado.
- **Diferencias largas con efectos fijos de provincia:** se compara el cambio de cada departamento con el de otros de su misma provincia, con controles de 2001 (pobreza, educación, estructura productiva, empleo público y ruralidad) y placebos con los cambios anteriores a la expansión.
- **Por qué censos y no la EPH:** la EPH solo cubre los grandes aglomerados urbanos, donde las PNC pesan menos (en 2022, 3,6% de la población de 18 a 59 años frente a 6,7% en el resto del país); hasta 2023 no distingue las pensiones no contributivas de las contributivas, y hay pocos pensionados por aglomerado y trimestre.
- Son asociaciones, no efectos causales, y en el empleo la relación puede ir en los dos sentidos.
- Con 23 provincias, además de los errores agrupados se informan p-valores de wild cluster bootstrap (pesos de Webb, 9.999 repeticiones).

## Resultados

**1. Las PNC siguieron a la pobreza, no a la discapacidad.** Comparando departamentos de la misma provincia, el aumento de PNC 2010-2022 se asocia con la pobreza de 2001 (+0,09 pp por punto de NBI, p = 0,010) y no con la discapacidad de 2010 (+0,03, p = 0,41). En 249 de 505 departamentos los pensionados de 2022 superan a las personas con discapacidad que en 2010 no cobraban pensión ni tenían empleo registrado; en 14, a todas las personas de 18 a 59 años con alguna discapacidad declarada. El crecimiento no explicado por la situación previa se concentra en pocas provincias y no se relaciona con el voto previo al FdT.

Las encuestas de discapacidad de INDEC (2002-03 y 2018) muestran una discapacidad pareja entre regiones antes y después de la expansión (el Noreste, la región con más PNC, estaba por debajo del promedio en 2002-03), y también es parecida la proporción con certificado de discapacidad. En los menores de 6 a 17 años, donde la PNC es casi seguro por invalidez, los pensionados por persona con discapacidad casi no cambian con la pobreza (0,47 a 0,52), mientras en los adultos se duplican (0,30 a 0,61).

**2 y 3. Empleo registrado y voto** (con todos los controles de 2001). FdT: Frente para la Victoria (2003-2015), Frente de Todos (2019 y 2021) y Unión por la Patria (2023).

| Resultado | Coeficiente de ΔPNC | p | p (wild bootstrap) |
|---|---|---|---|
| Empleo registrado 2010-2022 | −0,98 | 0,004 | 0,001 |
| Placebo: empleo registrado 2001-2010 | +0,74 | 0,214 | 0,279 |
| Empleo registrado 2010-2022, con tendencia previa | −0,72 | < 0,001 | < 0,001 |
| Voto presidencial al FdT 2003 → 2007 (placebo) | +0,60 | 0,135 | 0,180 |
| Voto presidencial al FdT 2007 → 2011 | +0,22 | 0,555 | 0,600 |
| Voto presidencial al FdT 2011 → 2015 | +0,42 | 0,051 | 0,104 |
| Voto presidencial al FdT 2015 → 2019 | −0,20 | 0,395 | 0,452 |
| Voto presidencial al FdT 2019 → 2023 | +0,07 | 0,674 | 0,694 |
| Voto al FdT a diputados 2005 → 2009 | −0,03 | 0,942 | 0,942 |
| Voto al FdT a diputados 2009 → 2013 | +1,34 | 0,014 | 0,052 |
| Voto al FdT a diputados 2013 → 2017 | −0,33 | 0,343 | 0,437 |
| Voto al FdT a diputados 2017 → 2021 | −0,06 | 0,868 | 0,870 |

En el empleo registrado el signo negativo se repite en todas las especificaciones de robustez (sin controles de 2001, solo NBI, NBI y educación, contando a todos los pensionados, double machine learning), con magnitudes entre −0,4 y −2,0; es significativo al 5% en todas salvo con NBI y educación (p = 0,057). La relación puede ir en los dos sentidos: menos empleo registrado también vuelve elegibles a más personas. En el voto, ninguna asociación es significativa al 5% con wild cluster bootstrap ni con corrección por comparaciones múltiples; la de diputados 2009-2013 puede ser un falso positivo. Esta tabla sirve para comprobar que el dofile da lo mismo en cada computadora.

El informe completo está en [`informe/PNC_empleo_y_voto.pdf`](informe/PNC_empleo_y_voto.pdf).

## Cómo correrlo

En Stata (versión 16 o posterior), con la carpeta raíz del repositorio como directorio de trabajo:

```stata
do do/pnc_empleo_voto.do    // modelos: reparto, empleo y voto (3 etapas)
do do/graficos.do           // figuras en figuras/
```

`pnc_empleo_voto.do` usa `data/base_analisis.dta` y `data/regiones.dta`, que ya están en el repositorio. Para reconstruirlas desde las bases de origen: `do do/00_construir_bases.do`. El dofile de modelos usa el comando `boottest` (Roodman y otros, 2019); si no está instalado, lo instala con `ssc install boottest`. La salida queda en `resultados/pnc_empleo_voto.log`. Las figuras de `figuras/` y del informe se hicieron en Python con el mismo diseño; `graficos.do` las reemplaza por las de Stata.

Los complementos con aprendizaje automático (crecimiento no explicado por la situación previa y double machine learning) están en Python:

```
python src/48_ml_robustez.py    # requiere pandas, numpy, scipy y scikit-learn
```

## Estructura

```
data/
  base_analisis.dta                     base por departamento que usa el dofile de modelos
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
  00_construir_bases.do                 construye base_analisis.dta y regiones.dta
  pnc_empleo_voto.do                    dofile de modelos (el que se presenta)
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
- **PNC por provincia 2006 (Cuenta de Inversión 2006, Ministerio de Desarrollo Social):** https://www.economia.gob.ar/hacienda/cgn/cuenta/2006/tomoii/16jur85.htm
- **Elecciones presidenciales 2003-2019 y diputados 2005-2017 (DINE, provisorios por mesa):** https://github.com/PoliticaArgentina/data_warehouse/tree/master/electorAr/data/escrutinios_provisorios
- **Elecciones legislativas 2021 (DINE, provisorios por mesa):** https://datos.gob.ar/dataset/interior-resultados-provisionales-elecciones-2021 (archivo https://www.argentina.gob.ar/sites/default/files/2021-provisorios_generales.zip)
- **Elección presidencial 2023 (DINE, provisorios por mesa):** https://github.com/cnavarreteliz/atlas-elections-data/blob/main/data_output/Argentina/2023_first_round_polling_station.csv.gz

## Referencias

- Araújo, V. (2021). Do anti-poverty policies sway voters? Evidence from a meta-analysis of Conditional Cash Transfers. *Research & Politics*, 8.
- Chernozhukov, V., Chetverikov, D., Demirer, M., Duflo, E., Hansen, C., Newey, W. y Robins, J. (2018). Double/debiased machine learning for treatment and structural parameters. *The Econometrics Journal*, 21(1), C1-C68.
- De La O, A. L. (2013). Do Conditional Cash Transfers Affect Electoral Behavior? Evidence from a Randomized Experiment in Mexico. *American Journal of Political Science*, 57(1), 1-14.
- Garganta, S. y Gasparini, L. (2015). The impact of a social program on labor informality: The case of AUH in Argentina. *Journal of Development Economics*, 115, 99-110.
- Mareño Sempertegui, M. y Britos, N. (2020). Transformaciones normativas recientes en el derecho a la seguridad social de las personas con discapacidad en Argentina. *GAPP*, 24, 86-105.
- Cameron, A. C., Gelbach, J. B. y Miller, D. L. (2008). Bootstrap-based improvements for inference with clustered errors. *The Review of Economics and Statistics*, 90(3), 414-427.
- Roodman, D., Nielsen, M. Ø., MacKinnon, J. G. y Webb, M. D. (2019). Fast and wild: Bootstrap inference in Stata using boottest. *The Stata Journal*, 19(1), 4-60.
- Webb, M. D. (2023). Reworking wild bootstrap-based inference for clustered errors. *Canadian Journal of Economics*, 56(3), 839-858.

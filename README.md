# Pensiones no contributivas por invalidez: ¿menos empleo registrado y más votos?

Lic. Santiago Martínez Soler · Desarrollo Económico Aplicado · Maestría en Economía Aplicada (FCE-UBA)

## Pregunta

Las pensiones no contributivas (PNC) por invalidez se multiplicaron desde mediados de los 2000, sobre todo durante el segundo gobierno de Cristina Fernández de Kirchner, y se concentraron en las provincias del norte. Son incompatibles con un empleo registrado. Desde la oposición se les hacen dos críticas:

1. **Laboral:** desalientan el trabajo registrado.
2. **Electoral:** fueron una herramienta para ganar votos.

Este repositorio pone las dos afirmaciones a prueba con el mismo diseño: ¿los departamentos donde más crecieron las PNC entre los censos 2010 y 2022 perdieron más empleo registrado y le dieron más votos al kirchnerismo que otros departamentos de la misma provincia?

## Estrategia

- **Unidad:** departamento (505 departamentos de 23 provincias; la Ciudad de Buenos Aires es una unidad; Tierra del Fuego queda afuera porque sus departamentos cambiaron de código entre censos).
- **Exposición:** cambio 2010-2022 en la proporción de personas de 18 a 59 años que cobran solo una PNC, sin las mujeres con 7 hijos o más (para aproximar las pensiones por invalidez) y sin quienes declaran un empleo registrado (incompatible con la pensión; son el 17% de los pensionados en 2010 y el 8% en 2022). Como robustez se usa la misma medida contando a todos los pensionados.
- **Por qué censos y no la EPH:** la EPH solo cubre los grandes aglomerados urbanos, donde las PNC pesan menos (en 2022, 3,6% de la población de 18 a 59 años frente a 6,7% en el resto del país); hasta 2023 no distingue las pensiones no contributivas de las contributivas, y hay pocos pensionados por aglomerado y trimestre.
- **Diferencias largas con efectos fijos de provincia:** se compara el cambio de cada departamento con el de otros de su misma provincia. Lo que le pasó a toda la provincia (incluido su producto bruto geográfico) queda absorbido por el efecto fijo.
- **Placebos:** el mismo modelo con el cambio anterior a la expansión (empleo 2001-2010; voto presidencial 2007-2011).
- Errores estándar agrupados por provincia; ponderación por población (empleo) o por votos positivos de 2011 (voto).

## Resultados

| Resultado | Principal | p | Robustez (todos los pensionados) | p |
|---|---|---|---|---|
| Empleo registrado 2010-2022 | −2,01 | < 0,001 | −1,79 | < 0,001 |
| Placebo: empleo registrado 2001-2010 | +0,25 | 0,45 | −0,04 | 0,87 |
| Empleo registrado 2010-2022, con tendencia previa | −0,75 | < 0,001 | −0,63 | 0,003 |
| Voto presidencial K 2007 → 2011 (placebo) | +0,23 | 0,42 | −0,08 | 0,78 |
| **Voto presidencial K 2011 → 2015** | **+0,79** | **0,003** | +0,66 | 0,023 |
| Voto presidencial K 2015 → 2019 | −0,06 | 0,85 | −0,17 | 0,57 |
| Voto presidencial K 2019 → 2023 | −0,49 | 0,13 | −0,46 | 0,12 |
| Voto K a diputados 2005 → 2009 | +1,20 | 0,017 | +0,65 | 0,22 |
| **Voto K a diputados 2009 → 2013** | **+1,52** | **< 0,001** | +1,33 | < 0,001 |
| Voto K a diputados 2013 → 2017 | +0,53 | 0,17 | +0,18 | 0,70 |

Las estimaciones electorales controlan por el voto inicial, el nivel de PNC de 2010 y el empleo registrado de 2010. El dofile reproduce todas las columnas de la principal y, de la robustez, el empleo 2010-2022, presidente 2011-2015 y diputados 2009-2013; sirven para comprobar que da lo mismo en cada computadora.

- **Empleo:** donde más crecieron las PNC cayó más el empleo registrado, sin que esos departamentos vinieran peor antes de la expansión.
- **Voto:** el kirchnerismo ganó (o perdió menos) votos donde más crecieron las PNC, concentrado en los años de expansión (presidenciales 2011-2015 y diputados 2009-2013, y en menor medida 2005-2009, cuando la expansión ya había empezado). En las presidenciales no hay tendencia previa, y en 2023 no hay efecto.
- **Límites:** el efecto electoral es compatible con clientelismo y también con voto retrospectivo (premio a una política que benefició al votante); puede haber causalidad inversa (donde cae el empleo, más gente califica para la pensión); la exposición 2010-2022 mezcla varios gobiernos.

El informe completo, con la explicación del problema, la estrategia y los gráficos, está en [`informe/PNC_empleo_y_voto.pdf`](informe/PNC_empleo_y_voto.pdf).

## Cómo correrlo

En Stata (versión 16 o posterior), con la carpeta raíz del repositorio como directorio de trabajo:

```stata
do do/pnc_empleo_voto.do    // integra las bases y estima (3 etapas)
do do/graficos.do           // figuras en figuras/
```

El dofile guarda la salida completa en `resultados/pnc_empleo_voto.log`. Las figuras de `figuras/` y del informe se hicieron en Python con el mismo diseño; al correr `graficos.do` se reemplazan por las de Stata.

No hace falta instalar paquetes: todo usa comandos que vienen con Stata.

## Estructura

```
data/
  censo2001_dpto_aglo.dta, censo2010_dpto_aglo.dta, censo2022_dpto_aglo.dta
  votos_presidente_dpto_2007_2023.dta (y .csv)
  votos_diputados_dpto_2005_2017.dta (y .csv)
  listas_elegidas.csv      lista kirchnerista usada en cada provincia y año (diputados)
  dpto2022.csv             nombres y códigos de departamentos del INDEC
do/
  pnc_empleo_voto.do       dofile principal
  graficos.do              figuras 1 a 4
src/
  44_votos_departamento.py voto presidencial por departamento desde los datos por mesa
  45_votos_diputados.py    voto a diputados por departamento desde los datos por mesa
informe/
  PNC_empleo_y_voto.pdf
figuras/                   figuras 1 a 4
resultados/                log de Stata
```

## Fuentes de datos

- **Censos 2001, 2010 y 2022 (INDEC):** https://www.indec.gob.ar . Los archivos `censo*_dpto_aglo` agregan los microdatos por departamento y aglomerado; se construyen con el script `37a_censos_procesar.py` de https://github.com/santimsoler/replica-auh-informalidad .
- **Elecciones presidenciales 2007-2019 y diputados 2005-2017 (DINE, provisorios por mesa):** https://github.com/PoliticaArgentina/data_warehouse/tree/master/electorAr/data/escrutinios_provisorios
- **Elección presidencial 2023 (DINE, provisorios por mesa):** https://github.com/cnavarreteliz/atlas-elections-data/blob/main/data_output/Argentina/2023_first_round_polling_station.csv.gz

Para reconstruir las bases electorales, guardar los archivos por mesa en `data/elecciones/` (presidenciales) y `data/elecciones/diputados/` (diputados y `listas_dip_gral<año>.csv`), y correr los scripts de `src/` con Python 3 (pandas y numpy).

## Referencias

- Araújo, V. (2021). Do anti-poverty policies sway voters? Evidence from a meta-analysis of Conditional Cash Transfers. *Research & Politics*, 8.
- De La O, A. L. (2013). Do Conditional Cash Transfers Affect Electoral Behavior? Evidence from a Randomized Experiment in Mexico. *American Journal of Political Science*, 57(1), 1-14.
- Garganta, S. y Gasparini, L. (2015). The impact of a social program on labor informality: The case of AUH in Argentina. *Journal of Development Economics*, 115, 99-110.

* ==============================================================================
* Desarrollo Economico Aplicado - Trabajo individual
* Pablo Santiago Martinez Soler
*
* Preguntas: ¿las pensiones no contributivas (PNC) por invalidez crecieron donde
* habia mas discapacidad o donde habia mas pobreza? ¿Como se asocia su expansion
* con el empleo registrado y con el voto al Frente para la Victoria, el Frente de
* Todos y Union por la Patria (en adelante, FdT)?
*
* Unidad: departamento (CABA = una sola unidad). PNC: proporcion de personas de
* 18 a 59 anios que cobran solo una PNC, sin las mujeres con 7 hijos o mas y sin
* quienes declaran un empleo registrado. Todas las regresiones comparan
* departamentos de la misma provincia (efectos fijos de provincia), con errores
* agrupados por provincia (23 grupos) y p-valores de wild cluster bootstrap.
*
* Bases (carpeta data/; se construyen con do/00_construir_bases.do):
*   base_analisis.dta  una fila por departamento
*   regiones.dta       discapacidad y PNC por region
* Requiere el comando boottest (ssc install boottest).
*
* Uso: desde la carpeta raiz del repositorio, do do/pnc_empleo_voto.do
* ==============================================================================
version 16
clear all
set more off
if "$raiz" == "" global raiz "`c(pwd)'"
global datos "$raiz/data"
capture which boottest
if _rc ssc install boottest
capture log close
log using "$raiz/resultados/pnc_empleo_voto.log", replace text
global C01 "nbi01 edu01 agro01 pub01 rural01"
global B "reps(9999) weighttype(webb) seed(12345) nograph"

* ------------------------------------------------------------------------------
* ETAPA 1. Base de analisis
* ------------------------------------------------------------------------------
use "$datos/base_analisis.dta", clear

* P1. ¿Cuanto crecieron las PNC?
summarize pnc_2010 pnc_2022 d_pnc [aw = pob_2010]
* R1. 505 departamentos. Las PNC pasan de 2,2% a 4,2% de la poblacion de 18 a
*     59 (promedio ponderado); el aumento va de 1,1 a 6,0 puntos entre los
*     percentiles 10 y 90 de los departamentos.

* ------------------------------------------------------------------------------
* ETAPA 2. ¿Siguieron las PNC a la discapacidad o a la pobreza?
* ------------------------------------------------------------------------------
* P2a. Discapacidad (2010) y pobreza (NBI 2001), por separado y juntas
reg d_pnc disc_2010 i.prov [aw = pob_2010], vce(cluster prov)
reg d_pnc nbi01 i.prov [aw = pob_2010], vce(cluster prov)
reg d_pnc disc_2010 nbi01 i.prov [aw = pob_2010], vce(cluster prov)
estimates store pnc_ambas
* R2a. Por separado importan las dos (+0,24 y +0,10). Juntas, la discapacidad
*      deja de importar (+0,03; p = 0,41) y la pobreza sigue (+0,09; p = 0,010).

* P2b. Elegibles segun la ley en 2010 (discapacidad, sin pension ni empleo
*      registrado) y PNC de 2010
reg d_pnc elig_2010 nbi01 pnc_2010 i.prov [aw = pob_2010], vce(cluster prov)
estimates store pnc_elig
* R2b. Elegibles -0,15 (p = 0,001); pobreza +0,08 (p = 0,001).

* P2c. ¿Hay departamentos con mas pensionados que personas con discapacidad?
count if ratio_elig > 1 & !missing(ratio_elig)
list dpto pnc_2022 disc_2010 ratio nbi01 if ratio > 1 & !missing(ratio), noobs
* R2c. En 249 departamentos los pensionados de 2022 superan a los elegibles de
*      2010; en 14, a todas las personas de 18 a 59 con alguna discapacidad.

* P2d. Los menores (6 a 17) como comparacion
reg d617 disc617 nbi01 i.prov [aw = pob6_17_2010], vce(cluster prov)
estimates store pnc_menores
xtile tnbi = nbi01, nq(3)
tabstat ratio [aw = pob_2010], by(tnbi) stat(mean)
tabstat r617 [aw = pob6_17_2010], by(tnbi) stat(mean)
reg gap nbi01 i.prov [aw = pob_2010], vce(cluster prov)
* R2d. Menores: el aumento sigue a la pobreza (+0,020; p = 0,002), con una
*      magnitud chica. Pensionados por persona con discapacidad, de menor a
*      mayor pobreza: adultos 0,30 / 0,37 / 0,61; menores 0,47 / 0,51 / 0,52.
*      Dentro de provincia la brecha no es significativa (p = 0,15).

* P2e. Discapacidad y PNC por region
preserve
use "$datos/regiones.dta", clear
list, noobs sep(0)
restore
* R2e. Discapacidad pareja entre regiones en 2002-03 y 2018; PNC 2006 de 0,25
*      (GBA) a 0,85 (Noreste) cada 100 habitantes. Descriptivo: seis regiones.

* ------------------------------------------------------------------------------
* ETAPA 3. Asociacion con el empleo registrado y con el voto
* ------------------------------------------------------------------------------
* P3a. Empleo registrado 2010-2022
reg d_formal d_pnc formal_2010 $C01 i.prov [aw = pob_2010], vce(cluster prov)
estimates store lab
boottest d_pnc, $B
reg pre_formal d_pnc formal_2001 $C01 i.prov [aw = pob_2010], vce(cluster prov)
estimates store lab_placebo
boottest d_pnc, $B
reg d_formal d_pnc formal_2010 pre_formal $C01 i.prov [aw = pob_2010], vce(cluster prov)
estimates store lab_pre
boottest d_pnc, $B
* R3a. -0,98 (p = 0,004; wild 0,001); con tendencia previa -0,72 (wild < 0,001);
*      placebo 2001-2010 +0,74 (wild 0,28). La asociacion puede ir en los dos
*      sentidos: menos empleo registrado tambien vuelve elegibles a mas personas.

* P3b. Voto presidencial al FdT. Placebo 2003-2007, con controles previos
reg dk_2003_2007 d_pnc voto_k_2003 formal_2001 $C01 i.prov [aw = positivos_2011], vce(cluster prov)
estimates store pres_2003_2007
boottest d_pnc, $B
foreach p in 2007_2011 2011_2015 2015_2019 2019_2023 {
    local a = substr("`p'", 1, 4)
    reg dk_`p' d_pnc voto_k_`a' pnc_2010 formal_2010 $C01 i.prov [aw = positivos_2011], vce(cluster prov)
    estimates store pres_`p'
    boottest d_pnc, $B
}
* R3b. 2003-07 +0,60 (wild 0,18); 2007-11 +0,22 (0,60); 2011-15 +0,42 (p = 0,051;
*      wild 0,10); 2015-19 -0,20 (0,45); 2019-23 +0,07 (0,69).

* P3c. Voto al FdT a diputados nacionales
foreach p in 2005_2009 2009_2013 2013_2017 2017_2021 {
    local a = substr("`p'", 1, 4)
    reg dd_`p' d_pnc dip_k_`a' pnc_2010 formal_2010 $C01 i.prov [aw = positivos_2011], vce(cluster prov)
    estimates store dip_`p'
    boottest d_pnc, $B
}
* R3c. 2005-09 -0,03 (wild 0,94); 2009-13 +1,34 (p = 0,014; wild 0,052);
*      2013-17 -0,33 (0,44); 2017-21 -0,06 (0,87). Con nueve periodos, un solo
*      p < 0,05 (y otro cercano) es compatible con el azar.

* P3d. Robustez: sin controles de 2001, solo NBI, NBI y educacion, y PNC
*      contando a todos los pensionados
foreach v in base nbi nbiedu {
    if "`v'" == "base"   local cc ""
    if "`v'" == "nbi"    local cc "nbi01"
    if "`v'" == "nbiedu" local cc "nbi01 edu01"
    reg d_formal d_pnc formal_2010 `cc' i.prov [aw = pob_2010], vce(cluster prov)
    estimates store r_`v'_lab
    reg dk_2011_2015 d_pnc voto_k_2011 pnc_2010 formal_2010 `cc' i.prov [aw = positivos_2011], vce(cluster prov)
    estimates store r_`v'_pres
    reg dd_2009_2013 d_pnc dip_k_2009 pnc_2010 formal_2010 `cc' i.prov [aw = positivos_2011], vce(cluster prov)
    estimates store r_`v'_dip
}
preserve
replace d_pnc    = d_pnct
replace pnc_2010 = pnct_2010
reg d_formal d_pnc formal_2010 $C01 i.prov [aw = pob_2010], vce(cluster prov)
estimates store r_todos_lab
reg dk_2011_2015 d_pnc voto_k_2011 pnc_2010 formal_2010 $C01 i.prov [aw = positivos_2011], vce(cluster prov)
estimates store r_todos_pres
reg dd_2009_2013 d_pnc dip_k_2009 pnc_2010 formal_2010 $C01 i.prov [aw = positivos_2011], vce(cluster prov)
estimates store r_todos_dip
restore
* R3d. Empleo: -2,01 / -0,61 / -0,38 (p = 0,057) / -0,73. Presidente 2011-15:
*      +0,79 / +0,67 / +0,72 / +0,28. Diputados 2009-13: +1,52 / +1,67 / +1,49 /
*      +1,16.

estimates table pnc_ambas pnc_elig, keep(disc_2010 elig_2010 nbi01) b(%9.3f) se(%9.3f) p(%9.3f) stats(N)
estimates table pnc_menores, keep(disc617 nbi01) b(%9.3f) se(%9.3f) p(%9.3f) stats(N)
estimates table lab lab_placebo lab_pre pres_2003_2007 pres_2007_2011 pres_2011_2015 ///
    pres_2015_2019 pres_2019_2023 dip_2005_2009 dip_2009_2013 dip_2013_2017 dip_2017_2021, ///
    keep(d_pnc) b(%9.3f) se(%9.3f) p(%9.3f) stats(N)
estimates table r_base_lab r_nbi_lab r_nbiedu_lab r_todos_lab r_base_pres r_nbi_pres ///
    r_nbiedu_pres r_todos_pres r_base_dip r_nbi_dip r_nbiedu_dip r_todos_dip, ///
    keep(d_pnc) b(%9.3f) se(%9.3f) p(%9.3f) stats(N)
log close

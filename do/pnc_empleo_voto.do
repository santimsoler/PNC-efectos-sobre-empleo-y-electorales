* ==============================================================================
* Desarrollo Economico Aplicado - Trabajo individual
* Pablo Santiago Martinez Soler
*
* Pregunta: ¿las pensiones no contributivas (PNC) por invalidez crecieron donde
* habia mas discapacidad o donde habia mas pobreza? ¿Y como se asocia su
* expansion con el empleo registrado y con el voto al Frente para la Victoria
* y sus sucesores (Frente de Todos, Union por la Patria; en adelante, FdT)?
*
* Unidad: departamento (CABA = una sola unidad). PNC: proporcion de personas de
* 18 a 59 anios que cobran solo una PNC, sin las mujeres con 7 hijos o mas (para
* aproximar invalidez) y sin quienes declaran un empleo registrado.
* Todas las regresiones comparan departamentos de la misma provincia (efectos
* fijos de provincia), con errores agrupados por provincia.
*
* Bases (carpeta data/ del repositorio):
*   censo2001_dpto_aglo.dta, censo2010_dpto_aglo.dta, censo2022_dpto_aglo.dta
*   discapacidad_dpto.dta (censo 2010: discapacidad; censo 2001: NBI)
*   controles2001_dpto.dta (censo 2001: educacion, rama, empleo publico, rural)
*   pnc_edades_dpto.dta (censos 2010 y 2022: pensionados y poblacion por edad;
*     2010: discapacidad por edad)
*   discapacidad_regiones_indec.dta (INDEC: discapacidad por region 2002-03 y
*     2018, y certificado de discapacidad 2018; cifras publicadas)
*   pnc_invalidez_provincias_2006.dta (Cuenta de Inversion 2006: PNC por
*     invalidez por provincia, promedio anual)
*   votos_presidente_dpto_2007_2023.dta, votos_diputados_dpto_2005_2017.dta,
*   votos_diputados_dpto_2021.dta
*
* Uso: abrir Stata en la carpeta raiz del repositorio y correr
*   do do/pnc_empleo_voto.do
* (o definir antes global raiz "C:/ruta/al/repositorio").
* ==============================================================================
version 16
clear all
set more off

if "$raiz" == "" global raiz "`c(pwd)'"
global datos "$raiz/data"
capture log close
log using "$raiz/resultados/pnc_empleo_voto.log", replace text

* ------------------------------------------------------------------------------
* ETAPA 1. Integrar censos 2001, 2010 y 2022, controles de 2001 y votos
* ------------------------------------------------------------------------------
foreach a in 2001 2010 2022 {
    use "$datos/censo`a'_dpto_aglo.dta", clear
    keep if dpto > 0
    replace dpto = 2000 if floor(dpto/1000) == 2          // CABA como un departamento
    capture confirm variable pnc_inv18_59
    if _rc gen pnc_inv18_59 = pnc18_59                    // 2001: solo se usa el empleo
    capture confirm variable pnc_inv_formal
    if _rc gen pnc_inv_formal = 0
    gen pnc_noreg = pnc_inv18_59 - pnc_inv_formal         // sin los que declaran empleo registrado
    collapse (sum) pob18_59 pnc_noreg pnc_inv18_59 pob18_64 formal18_64, by(dpto)
    gen pnc_`a'    = 100 * pnc_noreg / pob18_59           // PNC cada 100 personas de 18-59
    gen pnct_`a'   = 100 * pnc_inv18_59 / pob18_59        // robustez: todos los pensionados
    gen formal_`a' = 100 * formal18_64 / pob18_64         // empleo registrado / poblacion 18-64
    rename pob18_64 pob_`a'
    keep dpto pnc_`a' pnct_`a' formal_`a' pob_`a'
    tempfile c`a'
    save `c`a''
}
foreach b in discapacidad controles2001 pnc_edades {
    use "$datos/`b'_dpto.dta", clear
    replace dpto = 2000 if floor(dpto/1000) == 2
    ds dpto, not
    collapse (sum) `r(varlist)', by(dpto)
    tempfile `b'
    save ``b''
}
use `c2010', clear
merge 1:1 dpto using `c2022', keep(match) nogen
merge 1:1 dpto using `c2001', keep(master match) nogen
keep if pob_2010 > 500
merge 1:1 dpto using `discapacidad', keep(master match) nogen
merge 1:1 dpto using `controles2001', keep(master match) nogen
merge 1:1 dpto using `pnc_edades', keep(master match) nogen
merge 1:1 dpto using "$datos/votos_presidente_dpto_2007_2023.dta", keep(master match) nogen
merge 1:1 dpto using "$datos/votos_diputados_dpto_2005_2017.dta", keep(master match) nogen
merge 1:1 dpto using "$datos/votos_diputados_dpto_2021.dta", keep(master match) nogen

gen prov      = floor(dpto/1000)
gen disc_2010 = 100 * disc18_59 / pob18_59_10             // con alguna discapacidad, 18-59
gen elig_2010 = 100 * disc_elig18_59 / pob18_59_10        // ademas sin pension ni empleo registrado
gen nbi01     = 100 * pob01_nbi / pob01_nbi_dato          // personas en hogares con NBI
gen edu01     = 100 * edu_sec25_59 / pob25_59             // secundario completo o mas, 25-59
gen agro01    = 100 * ocup_agro / ocup18_64               // ocupados en el sector agropecuario
gen pub01     = 100 * ocup_pub / ocup18_64                // asalariados publicos
gen rural01   = 100 * pob01_rural / pob01                 // poblacion rural
global C01 "nbi01 edu01 agro01 pub01 rural01"

gen d_pnc      = pnc_2022 - pnc_2010
gen d_pnct     = pnct_2022 - pnct_2010
gen d_formal   = formal_2022 - formal_2010
gen pre_formal = formal_2010 - formal_2001
gen dk_2007_2011 = voto_k_2011 - voto_k_2007
gen dk_2011_2015 = voto_k_2015 - voto_k_2011
gen dk_2015_2019 = voto_k_2019 - voto_k_2015
gen dk_2019_2023 = voto_k_2023 - voto_k_2019
gen dd_2005_2009 = dip_k_2009 - dip_k_2005             // diputados nacionales
gen dd_2009_2013 = dip_k_2013 - dip_k_2009
gen dd_2013_2017 = dip_k_2017 - dip_k_2013
gen dd_2017_2021 = dip_k_2021 - dip_k_2017
label var d_pnc "Cambio PNC 2010-2022 (pp de la poblacion 18-59)"

* P1. ¿Cuanto crecieron las PNC?
summarize pnc_2010 pnc_2022 d_pnc [aw = pob_2010]
* R1. 505 departamentos. Las PNC pasan de 2,2% a 4,2% de la poblacion de 18 a
*     59 (promedio ponderado), con mucha variacion entre departamentos.

* ------------------------------------------------------------------------------
* ETAPA 2. ¿Siguieron las PNC a la discapacidad o a la pobreza?
* ------------------------------------------------------------------------------
* El requisito legal es una incapacidad laboral de 66% o mas y no tener
* ingresos. Si el reparto siguio la norma, las PNC deberian crecer donde hay
* mas discapacidad, y la pobreza no deberia agregar nada una vez que se compara
* a departamentos con la misma discapacidad.

* P2a. Discapacidad y pobreza, por separado y juntas
reg d_pnc disc_2010 i.prov [aw = pob_2010], vce(cluster prov)
reg d_pnc nbi01 i.prov [aw = pob_2010], vce(cluster prov)
reg d_pnc disc_2010 nbi01 i.prov [aw = pob_2010], vce(cluster prov)
estimates store pnc_ambas
* R2a. Por separado importan las dos (+0,24 y +0,10, p < 0,01). Juntas, la
*      discapacidad deja de importar (+0,03; p = 0,41) y la pobreza sigue
*      (+0,09; p = 0,010): 1 desvio de pobreza = +1,2 pp de PNC.

* P2b. Con los elegibles segun la ley (discapacidad, sin pension ni empleo
*      registrado en 2010) y las PNC que ya habia en 2010
reg d_pnc elig_2010 nbi01 pnc_2010 i.prov [aw = pob_2010], vce(cluster prov)
estimates store pnc_elig
* R2b. Elegibles -0,15 (p = 0,001); pobreza +0,08 (p = 0,001).

* P2c. ¿Hay departamentos con mas pensionados que personas con discapacidad?
gen ratio      = pnc_2022 / disc_2010
gen ratio_elig = pnc_2022 / elig_2010
count if ratio_elig > 1 & !missing(ratio_elig)
count if ratio > 1 & !missing(ratio)
list dpto pnc_2022 disc_2010 ratio nbi01 if ratio > 1 & !missing(ratio), noobs
* R2c. En 249 departamentos los pensionados de 2022 superan a los elegibles de
*      2010; en 14, a todas las personas de 18 a 59 con alguna discapacidad.

* P2d. Los menores como comparacion. En menores no hay pension a madres de 7
*      hijos ni empleo: quien cobra solo una PNC es casi seguro por invalidez.
gen pnc617_10 = 100 * pnc6_17_2010 / pob6_17_2010
gen pnc617_22 = 100 * pnc6_17_2022 / pob6_17_2022
gen disc617   = 100 * disc6_17_2010 / pob6_17_2010
gen d617      = pnc617_22 - pnc617_10
gen r617      = pnc617_22 / disc617                       // pensionados por chico con discapacidad
gen gap       = ratio - r617                              // adultos menos menores
reg d617 disc617 nbi01 i.prov [aw = pob6_17_2010], vce(cluster prov)
estimates store pnc_menores
xtile tnbi = nbi01, nq(3)
tabstat ratio [aw = pob_2010], by(tnbi) stat(mean)
tabstat r617 [aw = pob6_17_2010], by(tnbi) stat(mean)
summarize r617, detail
summarize r617 if ratio > 1 & !missing(ratio), detail
reg gap nbi01 i.prov [aw = pob_2010], vce(cluster prov)
* R2d. Menores de 6 a 17: el aumento sigue a la pobreza (+0,020; p = 0,002) y
*      no a la discapacidad infantil (+0,015; p = 0,66), pero 1 desvio de
*      pobreza = +0,19 pp sobre un aumento medio de 0,8. Pensionados por persona
*      con discapacidad, de menor a mayor pobreza: adultos 0,30 / 0,37 / 0,61;
*      menores 0,47 / 0,51 / 0,52. En los 14 departamentos de P2c la mediana de
*      los menores es 0,50 (pais: 0,49). Dentro de provincia, la brecha
*      adultos-menores crece con la pobreza pero no es significativa (p = 0,15).

* P2e. Discapacidad por region antes (ENDI 2002-03) y despues (INDEC 2018) de la
*      expansion, frente a las PNC por invalidez de 2006 (registro, por cada 100
*      habitantes) y de 18 a 59 anios (censos 2010 y 2022)
preserve
foreach a in 2001 2010 2022 {
    use "$datos/censo`a'_dpto_aglo.dta", clear
    keep if dpto > 0
    gen prov = floor(dpto/1000)
    gen str9 region = ""
    replace region = "GBA" if prov == 2 | inlist(dpto, 6028, 6035, 6091, 6260, 6270, 6274, 6371, 6408, 6410, 6412) ///
        | inlist(dpto, 6427, 6434, 6490, 6515, 6539, 6560, 6568, 6658, 6749, 6756, 6760, 6805, 6840, 6861)
    replace region = "Noroeste"  if region == "" & inlist(prov, 10, 38, 46, 66, 86, 90)
    replace region = "Noreste"   if region == "" & inlist(prov, 18, 22, 34, 54)
    replace region = "Cuyo"      if region == "" & inlist(prov, 50, 70, 74)
    replace region = "Pampeana"  if region == "" & inlist(prov, 6, 14, 30, 42, 82)
    replace region = "Patagonia" if region == "" & inlist(prov, 26, 58, 62, 78, 94)
    if `a' == 2001 {
        collapse (sum) pob, by(region)
        rename pob pob_2001
    }
    else {
        gen pnc_noreg = pnc_inv18_59 - pnc_inv_formal
        if `a' == 2010 {                                   // parte de las PNC bonaerenses en los 24 partidos
            quietly summarize pnc_noreg if prov == 6 & region == "GBA"
            local g = r(sum)
            quietly summarize pnc_noreg if prov == 6
            global sh_gba = `g' / r(sum)
        }
        collapse (sum) pnc_noreg pob18_59 pob, by(region)
        gen pnc_`a' = 100 * pnc_noreg / pob18_59
        rename pob pob_`a'
        keep region pnc_`a' pob_`a'
    }
    tempfile r`a'
    save `r`a''
}
use "$datos/pnc_invalidez_provincias_2006.dta", clear      // Cuenta de Inversion 2006
expand 2 if prov == 6, gen(copia)
replace pnc_invalidez_2006 = pnc_invalidez_2006 * $sh_gba       if prov == 6 & copia == 0
replace pnc_invalidez_2006 = pnc_invalidez_2006 * (1 - $sh_gba) if prov == 6 & copia == 1
gen str9 region = "Pampeana" if prov == 6 & copia == 1
replace region = "GBA"       if prov == 2 | (prov == 6 & copia == 0)
replace region = "Noroeste"  if region == "" & inlist(prov, 10, 38, 46, 66, 86, 90)
replace region = "Noreste"   if region == "" & inlist(prov, 18, 22, 34, 54)
replace region = "Cuyo"      if region == "" & inlist(prov, 50, 70, 74)
replace region = "Pampeana"  if region == "" & inlist(prov, 14, 30, 42, 82)
replace region = "Patagonia" if region == "" & inlist(prov, 26, 58, 62, 78, 94)
collapse (sum) pnc_invalidez_2006, by(region)
merge 1:1 region using "$datos/discapacidad_regiones_indec.dta", nogen
foreach a in 2001 2010 2022 {
    merge 1:1 region using `r`a'', nogen
}
gen pnc_2006 = 100 * pnc_invalidez_2006 / (pob_2001 + 5/9 * (pob_2010 - pob_2001))
list region disc_2003 disc_2018 cud_2018 pnc_2006 pnc_2010 pnc_2022, noobs sep(0)
restore
* R2e. La discapacidad es pareja entre regiones en 2002-03 (6,0% a 8,9%) y en
*      2018 (9,0% a 11,0%), y tambien la proporcion con certificado (31% a 40%).
*      Las PNC no: ya en 2006 eran 0,85 cada 100 habitantes en el Noreste y 0,25
*      en GBA; en 2022, 9,0% y 2,8% de la poblacion de 18 a 59. El Noreste tenia
*      en 2002-03 menos discapacidad que el promedio del pais (6,6% contra 7,1%).

* ------------------------------------------------------------------------------
* ETAPA 3. Asociacion con el empleo registrado y con el voto
* ------------------------------------------------------------------------------
* Diferencias largas dentro de provincia, controlando por la situacion de 2001
* (pobreza, educacion, estructura productiva, empleo publico, ruralidad).

* P3a. Empleo registrado 2010-2022
reg d_formal d_pnc formal_2010 $C01 i.prov [aw = pob_2010], vce(cluster prov)
estimates store lab
reg pre_formal d_pnc formal_2001 $C01 i.prov [aw = pob_2010], vce(cluster prov)
estimates store lab_placebo
reg d_formal d_pnc formal_2010 pre_formal $C01 i.prov [aw = pob_2010], vce(cluster prov)
estimates store lab_pre
* R3a. -0,98 (p = 0,004); con la tendencia previa, -0,72 (p < 0,001). El
*      placebo 2001-2010 (+0,74; p = 0,21) no es significativo, pero eso no
*      prueba que no haya tendencias previas distintas: un solo periodo previo
*      largo tiene poca capacidad para detectarlas.

* P3b. Voto presidencial al FdT, por pares de elecciones
foreach p in 2007_2011 2011_2015 2015_2019 2019_2023 {
    local a = substr("`p'", 1, 4)
    reg dk_`p' d_pnc voto_k_`a' pnc_2010 formal_2010 $C01 i.prov ///
        [aw = positivos_2011], vce(cluster prov)
    estimates store pres_`p'
}
* R3b. 2007-11 +0,22 (p = 0,56); 2011-15 +0,42 (p = 0,051);
*      2015-19 -0,20 (p = 0,40); 2019-23 +0,07 (p = 0,67).

* P3c. Voto al FdT a diputados nacionales
foreach p in 2005_2009 2009_2013 2013_2017 2017_2021 {
    local a = substr("`p'", 1, 4)
    reg dd_`p' d_pnc dip_k_`a' pnc_2010 formal_2010 $C01 i.prov ///
        [aw = positivos_2011], vce(cluster prov)
    estimates store dip_`p'
}
* R3c. 2005-09 -0,03 (p = 0,94); 2009-13 +1,34 (p = 0,014);
*      2013-17 -0,33 (p = 0,34); 2017-21 -0,06 (p = 0,87). La asociacion
*      aparece solo en los anios de mayor expansion.

* P3d. Robustez de los tres resultados principales: sin controles de 2001,
*      solo NBI, NBI y educacion, y PNC contando a todos los pensionados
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
*      +0,79 / +0,67 / +0,72 / +0,28 (p = 0,20). Diputados 2009-13:
*      +1,52 / +1,67 / +1,49 / +1,16 (todos p < 0,02).

estimates table pnc_ambas pnc_elig, keep(disc_2010 elig_2010 nbi01) b(%9.3f) se(%9.3f) p(%9.3f) stats(N)
estimates table pnc_menores, keep(disc617 nbi01) b(%9.3f) se(%9.3f) p(%9.3f) stats(N)
estimates table lab lab_placebo lab_pre pres_2007_2011 pres_2011_2015 pres_2015_2019 ///
    pres_2019_2023 dip_2005_2009 dip_2009_2013 dip_2013_2017 dip_2017_2021, ///
    keep(d_pnc) b(%9.3f) se(%9.3f) p(%9.3f) stats(N)
estimates table r_base_lab r_nbi_lab r_nbiedu_lab r_todos_lab r_base_pres r_nbi_pres ///
    r_nbiedu_pres r_todos_pres r_base_dip r_nbi_dip r_nbiedu_dip r_todos_dip, ///
    keep(d_pnc) b(%9.3f) se(%9.3f) p(%9.3f) stats(N)

log close

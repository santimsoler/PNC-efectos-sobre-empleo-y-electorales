* ==============================================================================
* Desarrollo Economico Aplicado - Trabajo individual
* Pablo Santiago Martinez Soler
*
* Pregunta: ¿las pensiones no contributivas (PNC) por invalidez crecieron donde
* habia mas discapacidad o donde habia mas pobreza? ¿Y como se asocia su
* expansion con el empleo registrado y con el voto al kirchnerismo?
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
*   votos_presidente_dpto_2007_2023.dta, votos_diputados_dpto_2005_2017.dta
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
foreach b in discapacidad controles2001 {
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
merge 1:1 dpto using "$datos/votos_presidente_dpto_2007_2023.dta", keep(master match) nogen
merge 1:1 dpto using "$datos/votos_diputados_dpto_2005_2017.dta", keep(master match) nogen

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
* R3a. -0,98 (p = 0,004); placebo 2001-2010 +0,74 (p = 0,21); con la
*      tendencia previa, -0,72 (p < 0,001).

* P3b. Voto presidencial al kirchnerismo, por pares de elecciones
foreach p in 2007_2011 2011_2015 2015_2019 2019_2023 {
    local a = substr("`p'", 1, 4)
    reg dk_`p' d_pnc voto_k_`a' pnc_2010 formal_2010 $C01 i.prov ///
        [aw = positivos_2011], vce(cluster prov)
    estimates store pres_`p'
}
* R3b. 2007-11 +0,22 (p = 0,56); 2011-15 +0,42 (p = 0,051);
*      2015-19 -0,20 (p = 0,40); 2019-23 +0,07 (p = 0,67).

* P3c. Voto a diputados nacionales
foreach p in 2005_2009 2009_2013 2013_2017 {
    local a = substr("`p'", 1, 4)
    reg dd_`p' d_pnc dip_k_`a' pnc_2010 formal_2010 $C01 i.prov ///
        [aw = positivos_2011], vce(cluster prov)
    estimates store dip_`p'
}
* R3c. 2005-09 -0,03 (p = 0,94); 2009-13 +1,34 (p = 0,014);
*      2013-17 -0,33 (p = 0,34). La asociacion aparece solo en los anios de
*      mayor expansion.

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
estimates table lab lab_placebo lab_pre pres_2007_2011 pres_2011_2015 pres_2015_2019 ///
    pres_2019_2023 dip_2005_2009 dip_2009_2013 dip_2013_2017, ///
    keep(d_pnc) b(%9.3f) se(%9.3f) p(%9.3f) stats(N)
estimates table r_base_lab r_nbi_lab r_nbiedu_lab r_todos_lab r_base_pres r_nbi_pres ///
    r_nbiedu_pres r_todos_pres r_base_dip r_nbi_dip r_nbiedu_dip r_todos_dip, ///
    keep(d_pnc) b(%9.3f) se(%9.3f) p(%9.3f) stats(N)

log close

* ==============================================================================
* Desarrollo Economico Aplicado - Trabajo individual
* Pablo Santiago Martinez Soler
*
* Pregunta: las pensiones no contributivas (PNC) por invalidez, ¿redujeron el
* empleo registrado y aumentaron el voto al kirchnerismo, que las expandio?
*
* Unidad: departamento (CABA = una sola unidad). Exposicion: cambio entre los
* censos 2010 y 2022 en la proporcion de personas de 18 a 59 anios que cobran
* solo una PNC, sin las mujeres con 7 hijos o mas (para aproximar invalidez) y
* sin quienes declaran un empleo registrado (incompatible con la pension).
* Robustez: la misma exposicion contando a todos los pensionados.
* Todas las regresiones comparan departamentos de la misma provincia
* (efectos fijos de provincia) con errores agrupados por provincia.
*
* Bases (carpeta data/ del repositorio):
*   censo2001_dpto_aglo.dta, censo2010_dpto_aglo.dta, censo2022_dpto_aglo.dta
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
* ETAPA 1. Integrar censos 2001, 2010 y 2022 con el voto por departamento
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
use `c2010', clear
merge 1:1 dpto using `c2022', keep(match) nogen
merge 1:1 dpto using `c2001', keep(master match) nogen
keep if pob_2010 > 500

tempfile censos
save `censos'
use "$datos/votos_presidente_dpto_2007_2023.dta", clear
merge 1:1 dpto using `censos', keep(using match) nogen
tempfile base
save `base'
use "$datos/votos_diputados_dpto_2005_2017.dta", clear
merge 1:1 dpto using `base', keep(using match) nogen

gen prov        = floor(dpto/1000)
gen d_pnc       = pnc_2022 - pnc_2010
gen d_pnct      = pnct_2022 - pnct_2010
gen d_formal    = formal_2022 - formal_2010
gen pre_formal  = formal_2010 - formal_2001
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
*     59 (promedio ponderado). El aumento tiene un desvio de 2,2 puntos entre
*     departamentos: esa es la variacion que se usa.

* ------------------------------------------------------------------------------
* ETAPA 2. Plano laboral: PNC y empleo registrado (diferencias largas 2010-2022)
* ------------------------------------------------------------------------------
* P2a. ¿Donde mas crecieron las PNC, cayo mas el empleo registrado?
reg d_formal d_pnc formal_2010 i.prov [aw = pob_2010], vce(cluster prov)
estimates store lab
* R2a. Una PNC mas cada 100 personas: -2,01 pp de empleo registrado (p < 0,001).

* P2b. Placebo: ¿esos departamentos ya venian perdiendo empleo registrado
*      entre 2001 y 2010, antes de la expansion?
reg pre_formal d_pnc formal_2001 i.prov [aw = pob_2010], vce(cluster prov)
estimates store lab_placebo
* R2b. No: +0,25 (p = 0,45).

* P2c. Controlando por la tendencia previa de cada departamento
reg d_formal d_pnc formal_2010 pre_formal i.prov [aw = pob_2010], vce(cluster prov)
estimates store lab_pre
* R2c. El efecto baja a -0,75 pp (p < 0,001) pero se mantiene.

* ------------------------------------------------------------------------------
* ETAPA 3. Plano electoral: PNC y voto al kirchnerismo
* ------------------------------------------------------------------------------
* La mayor suba de las PNC fue en el segundo gobierno de CFK. Si generaron
* apoyo, los departamentos donde mas crecieron deberian perder menos voto K
* entre CFK 2011 y Scioli 2015, y no antes.

* P3a. Cambio de voto 2011-2015
reg dk_2011_2015 d_pnc voto_k_2011 pnc_2010 formal_2010 i.prov ///
    [aw = positivos_2011], vce(cluster prov)
estimates store voto
* R3a. +0,79 pp de voto K por cada punto de PNC (p = 0,003).

* P3b. Placebo: cambio de voto 2007-2011, antes de la suba
reg dk_2007_2011 d_pnc voto_k_2007 pnc_2010 formal_2010 i.prov ///
    [aw = positivos_2011], vce(cluster prov)
estimates store voto_placebo
* R3b. +0,23 (p = 0,42): no habia tendencia previa.

* P3c. ¿Persiste despues? Cambio 2015-2019
reg dk_2015_2019 d_pnc voto_k_2015 pnc_2010 formal_2010 i.prov ///
    [aw = positivos_2011], vce(cluster prov)
estimates store voto_post
* R3c. -0,06 (p = 0,85): el efecto se concentra en 2011-2015.

* P3d. 2023: ¿la amenaza de quitar pensiones movio el voto hacia Union por la Patria?
reg dk_2019_2023 d_pnc voto_k_2019 pnc_2010 formal_2010 i.prov ///
    [aw = positivos_2011], vce(cluster prov)
estimates store voto_2023
* R3d. -0,49 (p = 0,13). Sin controles da -1,33 (p < 0,001): donde mas
*      crecieron las PNC, UxP perdio mas respecto del Frente de Todos 2019,
*      pero deja de ser significativo al controlar por el voto de 2019 y la
*      situacion de partida: no hay un efecto propio de las PNC en 2023.

* P3e. Legislativas (diputados nacionales). La expansion de las PNC cae
*      entre 2009 y 2013: ahi deberia aparecer el efecto.
reg dd_2005_2009 d_pnc dip_k_2005 pnc_2010 formal_2010 i.prov ///
    [aw = positivos_2011], vce(cluster prov)
estimates store dip_pre
reg dd_2009_2013 d_pnc dip_k_2009 pnc_2010 formal_2010 i.prov ///
    [aw = positivos_2011], vce(cluster prov)
estimates store dip
reg dd_2013_2017 d_pnc dip_k_2013 pnc_2010 formal_2010 i.prov ///
    [aw = positivos_2011], vce(cluster prov)
estimates store dip_post
* R3e. 2005-2009: +1,20 (p = 0,017). 2009-2013: +1,52 (p < 0,001).
*      2013-2017: +0,53 (p = 0,17). El efecto se concentra en los anios de
*      expansion; 2005-2009 no es un placebo limpio porque la expansion ya
*      habia comenzado en 2008-2009.

* Robustez: exposicion contando a todos los pensionados (incluye a los que
* declaran un empleo registrado), en los tres resultados principales.
preserve
replace d_pnc    = d_pnct
replace pnc_2010 = pnct_2010
reg d_formal d_pnc formal_2010 i.prov [aw = pob_2010], vce(cluster prov)
estimates store rob_lab
reg dk_2011_2015 d_pnc voto_k_2011 pnc_2010 formal_2010 i.prov ///
    [aw = positivos_2011], vce(cluster prov)
estimates store rob_voto
reg dd_2009_2013 d_pnc dip_k_2009 pnc_2010 formal_2010 i.prov ///
    [aw = positivos_2011], vce(cluster prov)
estimates store rob_dip
restore
* Rob. Empleo -1,79 (p < 0,001); presidente 2011-15 +0,66 (p = 0,023);
*      diputados 2009-13 +1,33 (p < 0,001).

estimates table lab lab_placebo lab_pre voto voto_placebo voto_post voto_2023 ///
    dip_pre dip dip_post, ///
    keep(d_pnc) b(%9.3f) se(%9.3f) p(%9.3f) stats(N)
estimates table rob_lab rob_voto rob_dip, ///
    keep(d_pnc) b(%9.3f) se(%9.3f) p(%9.3f) stats(N)

log close

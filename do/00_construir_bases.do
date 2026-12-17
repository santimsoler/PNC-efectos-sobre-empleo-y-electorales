* ==============================================================================
* 00_construir_bases.do - Construccion de las bases de analisis
* Desarrollo Economico Aplicado - Trabajo individual - Pablo Santiago Martinez Soler
*
* Integra los censos 2001, 2010 y 2022, los controles de 2001, la discapacidad,
* los pensionados por edad y los votos, y guarda tres bases que usa el dofile de
* modelos (pnc_empleo_voto.do):
*   data/base_analisis.dta  una fila por departamento (505 departamentos)
*   data/base_modelos.dta   base_analisis + PNC por departamento y anio, crecimiento
*                           entre elecciones, shock de demanda censal (Bartik) y
*                           empleo registrado por nivel educativo (seccion 3)
*   data/regiones.dta       seis regiones: discapacidad (INDEC 2002-03 y 2018),
*                           certificado (2018) y PNC (2006, 2010 y 2022)
* Las dos bases ya estan en el repositorio; este dofile solo hace falta para
* reconstruirlas desde las bases de origen.
*
* Bases de origen (carpeta data/):
*   censo2001_dpto_aglo.dta, censo2010_dpto_aglo.dta, censo2022_dpto_aglo.dta
*   discapacidad_dpto.dta (censo 2010: discapacidad; censo 2001: NBI)
*   controles2001_dpto.dta (censo 2001: educacion, rama, empleo publico, rural)
*   pnc_edades_dpto.dta (censos 2010 y 2022: pensionados y poblacion por edad;
*     2010: discapacidad por edad)
*   discapacidad_regiones_indec.dta (INDEC: discapacidad por region 2002-03 y
*     2018, y certificado de discapacidad 2018)
*   pnc_invalidez_provincias_2006.dta (Cuenta de Inversion 2006)
*   votos_presidente_dpto_2003.dta, votos_presidente_dpto_2007_2023.dta,
*   votos_diputados_dpto_2005_2017.dta, votos_diputados_dpto_2021.dta
*
*   pnc_departamento_anual.csv (PNC por departamento y anio, src/57: serie anual
*     provincial de la ejecucion presupuestaria, src/52, y censos)
*   censo/bartik_dpto.csv (src/54) y censo/censo_educ_dpto.csv (microdatos censales)
* data/panel_gobernador.dta (departamento x eleccion a gobernador, voto a la lista
* alineada con el FpV/FdT; resultados de Datina, CC BY 4.0) lo arma src/66_base_modelos.py.
*
* Uso: desde la carpeta raiz del repositorio, do do/00_construir_bases.do
* ==============================================================================
version 16
clear all
set more off
if "$raiz" == "" global raiz "`c(pwd)'"
global datos "$raiz/data"

* ------------------------------------------------------------------------------
* 1. Base por departamento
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
    collapse (sum) pob18_59 pnc_noreg pnc_inv18_59 pob18_64 formal18_64 ocup18_64, by(dpto)
    gen pnc_`a'    = 100 * pnc_noreg / pob18_59           // PNC cada 100 personas de 18-59
    gen pnct_`a'   = 100 * pnc_inv18_59 / pob18_59        // robustez: todos los pensionados
    gen formal_`a' = 100 * formal18_64 / pob18_64         // empleo registrado / poblacion 18-64
    gen ocup_`a'   = 100 * ocup18_64 / pob18_64           // empleo total / poblacion 18-64
    gen informal_`a' = ocup_`a' - formal_`a'              // empleo no registrado = total - registrado
    rename pob18_64 pob_`a'
    keep dpto pnc_`a' pnct_`a' formal_`a' ocup_`a' informal_`a' pob_`a'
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
merge 1:1 dpto using "$datos/votos_presidente_dpto_2003.dta", keep(master match) nogen

gen prov      = floor(dpto/1000)
gen disc_2010 = 100 * disc18_59 / pob18_59_10             // con alguna discapacidad, 18-59
gen elig_2010 = 100 * disc_elig18_59 / pob18_59_10        // ademas sin pension ni empleo registrado
gen dif_sinpen = 100 * disc_sinpen18_59 / pob18_59_10     // con alguna dificultad y sin jubilacion ni pension
* disc_2010 incluye a los pensionados de 2010 (declaran la dificultad): para la P1 se usa dif_sinpen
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
foreach v in ocup informal {
    gen d_`v'   = `v'_2022 - `v'_2010
    gen pre_`v' = `v'_2010 - `v'_2001
}
gen dk_2003_2007 = voto_k_2007 - voto_k_2003             // placebo: casi toda la expansion es posterior
gen dk_2007_2011 = voto_k_2011 - voto_k_2007
gen dk_2011_2015 = voto_k_2015 - voto_k_2011
gen dk_2015_2019 = voto_k_2019 - voto_k_2015
gen dk_2019_2023 = voto_k_2023 - voto_k_2019
gen dd_2005_2009 = dip_k_2009 - dip_k_2005             // diputados nacionales
gen dd_2009_2013 = dip_k_2013 - dip_k_2009
gen dd_2013_2017 = dip_k_2017 - dip_k_2013
gen dd_2017_2021 = dip_k_2021 - dip_k_2017
label var d_pnc "Cambio PNC 2010-2022 (pp de la poblacion 18-59)"

* Pensionados por persona con discapacidad (adultos 18-59 y menores 6-17)
gen ratio      = pnc_2022 / disc_2010
gen ratio_elig = pnc_2022 / elig_2010
gen pnc617_10 = 100 * pnc6_17_2010 / pob6_17_2010
gen pnc617_22 = 100 * pnc6_17_2022 / pob6_17_2022
gen disc617   = 100 * disc6_17_2010 / pob6_17_2010
gen d617      = pnc617_22 - pnc617_10
gen r617      = pnc617_22 / disc617
gen gap       = ratio - r617
label var ratio "Pensionados 2022 / personas con discapacidad 2010 (18-59)"
label var r617  "Pensionados 2022 / personas con discapacidad 2010 (6-17)"

keep dpto prov pnc_* pnct_* formal_* pob_2010 disc_2010 elig_2010 dif_sinpen nbi01 edu01 agro01 ///
    pub01 rural01 d_pnc d_pnct d_formal pre_formal ocup_* informal_* d_ocup d_informal pre_ocup pre_informal voto_k_* positivos_2003 positivos_2011 ///
    dip_k_* dk_* dd_* ratio ratio_elig pnc617_10 pnc617_22 disc617 d617 r617 gap pob6_17_2010
compress
save "$datos/base_analisis.dta", replace

* ------------------------------------------------------------------------------
* 2. Base por region
* ------------------------------------------------------------------------------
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
keep region disc_2003 disc_2018 cud_2018 pnc_2006 pnc_2010 pnc_2022
order region disc_2003 disc_2018 cud_2018 pnc_2006 pnc_2010 pnc_2022
label var pnc_2006 "PNC por invalidez 2006 cada 100 habitantes (registro)"
label var pnc_2010 "PNC 18-59 2010 (censo, %)"
label var pnc_2022 "PNC 18-59 2022 (censo, %)"
save "$datos/regiones.dta", replace

* ------------------------------------------------------------------------------
* 3. Base de modelos: base_analisis + PNC anual, Bartik y educacion
* ------------------------------------------------------------------------------
use "$datos/base_analisis.dta", clear
gen log_pob = ln(pob_2010)
gen d_men   = d617                                        // PNC de menores (6-17), cambio 2010-2022

* PNC por departamento y anio (aproximacion con la serie provincial anual)
preserve
import delimited "$datos/pnc_departamento_anual.csv", clear
reshape wide pnc, i(dpto) j(anio)
foreach a of numlist 2003/2023 {
    rename pnc`a' pa_`a'
}
tempfile pa
save `pa'
restore
merge 1:1 dpto using `pa', keep(master match) nogen
foreach par in 2003_2007 2007_2011 2011_2015 2015_2019 2019_2023 2005_2009 2009_2013 2013_2017 2017_2021 {
    local a0 = substr("`par'", 1, 4)
    local a1 = substr("`par'", 6, 4)
    gen g_`par' = pa_`a1' - pa_`a0'                       // crecimiento de PNC entre elecciones
}

* Shock de demanda censal (Bartik): composicion sectorial de 2010 x crecimiento nacional del sector 2010-2022
preserve
import delimited "$datos/censo/bartik_dpto.csv", clear
keep dpto bart_formal_pp bart_ocup_pp
tempfile bt
save `bt'
restore
merge 1:1 dpto using `bt', keep(master match) nogen

* Empleo registrado por nivel educativo (poblacion de 18-64 de cada grupo)
preserve
import delimited "$datos/censo/censo_educ_dpto.csv", clear
replace dpto = 2000 if floor(dpto/1000) == 2
gen str5 grupo = ""
replace grupo = "baja"  if anio == 2010 & inlist(mni, 1, 2, 3, 5)     // hasta secundario incompleto
replace grupo = "media" if anio == 2010 & inlist(mni, 4, 6, 7, 9)
replace grupo = "univ"  if anio == 2010 & mni == 8
replace grupo = "baja"  if anio == 2022 & inlist(mni, 1, 2, 3, 4)
replace grupo = "media" if anio == 2022 & inlist(mni, 5, 6, 7, 8)
replace grupo = "univ"  if anio == 2022 & inlist(mni, 9, 10, 11)
drop if grupo == ""
collapse (sum) pob18_64 ocup18_64 formal18_64, by(dpto anio grupo)
gen fp = 100 * formal18_64 / pob18_64                      // empleo registrado / poblacion del grupo
gen fo = 100 * formal18_64 / ocup18_64                     // empleo registrado / ocupados del grupo
gen n  = pob18_64
gen str9 k = grupo + string(anio)
keep dpto k fp fo n
reshape wide fp fo n, i(dpto) j(k) string
foreach g in baja media univ {
    foreach a in 2010 2022 {
        rename fp`g'`a' fp_`g'_`a'
        rename fo`g'`a' fo_`g'_`a'
        rename n`g'`a'  n_`g'_`a'
    }
}
tempfile ed
save `ed'
restore
merge 1:1 dpto using `ed', keep(master match) nogen
foreach g in baja media univ {
    gen d_fp_`g' = fp_`g'_2022 - fp_`g'_2010
    gen d_fo_`g' = fo_`g'_2022 - fo_`g'_2010
}
gen brecha_fp = d_fp_baja - d_fp_univ                      // baja educacion - universitarios
gen brecha_fo = d_fo_baja - d_fo_univ
compress
save "$datos/base_modelos.dta", replace

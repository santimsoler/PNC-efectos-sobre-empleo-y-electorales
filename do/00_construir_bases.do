* ==============================================================================
* 00_construir_bases.do - Construccion de las bases de analisis
* Desarrollo Economico Aplicado - Trabajo individual - Pablo Santiago Martinez Soler
*
* Integra los censos 2001, 2010 y 2022, los controles de 2001, la discapacidad,
* los pensionados por edad y los votos, y guarda dos bases que usa el dofile de
* modelos (pnc_empleo_voto.do):
*   data/base_analisis.dta  una fila por departamento (505 departamentos)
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
merge 1:1 dpto using "$datos/votos_presidente_dpto_2003.dta", keep(master match) nogen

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

keep dpto prov pnc_* pnct_* formal_* pob_2010 disc_2010 elig_2010 nbi01 edu01 agro01 ///
    pub01 rural01 d_pnc d_pnct d_formal pre_formal voto_k_* positivos_2003 positivos_2011 ///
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

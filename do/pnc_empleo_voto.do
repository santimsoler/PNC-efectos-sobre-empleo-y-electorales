* ==============================================================================
* Desarrollo Economico Aplicado - Trabajo individual
* Pablo Santiago Martinez Soler
*
* Pensiones no contributivas (PNC) por invalidez: ¿menos empleo registrado y mas
* votos? Tres preguntas, una por etapa:
*   Etapa 1. ¿Las PNC son mas altas y crecieron mas donde habia mas personas con
*            dificultades o donde habia mas pobreza?
*   Etapa 2. ¿Donde mas crecieron, cayo mas el empleo registrado? ¿Dejaron de
*            trabajar o pasaron a trabajar sin registro?
*   Etapa 3. ¿Donde mas crecieron, mejoro mas el voto del Frente para la Victoria,
*            el Frente de Todos y Union por la Patria (en adelante, FdT)?
*
* Unidad: departamento (505; CABA = una unidad). PNC: % de 18 a 59 anios que
* cobra solo una PNC (sin mujeres con 7 hijos o mas ni quienes declaran empleo
* registrado). Todas las regresiones comparan departamentos de la misma provincia
* (efectos fijos de provincia), con errores agrupados por provincia y p-valores
* de wild cluster bootstrap (23 grupos).
*
* Especificacion principal: los controles los elige la doble seleccion con LASSO
* (Belloni, Chernozhukov y Hansen, 2014; rlasso con penalidad rigurosa).
* Las demas verificaciones del informe estan en do/pnc_robustez.do.
*
* Base: data/base_modelos.dta (se construye con do/00_construir_bases.do).
* Requiere boottest y lassopack (se instalan abajo si faltan).
* Los R# son los resultados de este dofile (Stata, resultados/pnc_empleo_voto.log),
* los que se informan en el trabajo.
*
* Uso: desde la carpeta raiz del repositorio, do do/pnc_empleo_voto.do
* ==============================================================================
version 16
clear all
set more off
if "$raiz" == "" global raiz "`c(pwd)'"
capture which boottest
if _rc ssc install boottest
capture which rlasso
if _rc ssc install lassopack
capture mkdir "$raiz/resultados"
capture log close
log using "$raiz/resultados/pnc_empleo_voto.log", replace text
global B "reps(9999) weighttype(webb) seed(12345) nograph"

* ------------------------------------------------------------------------------
* modelo y, trat(x) cand(candidatos) w(peso) [otros(...) nombre(n)]
*   doble seleccion: rlasso de y, de x y de otros sobre los candidatos, con los
*   efectos fijos de provincia como regresores no penalizados (partial); regresion con la union de los
*   controles elegidos, efectos fijos de provincia, errores por provincia y
*   wild cluster bootstrap restringido (Webb, 9.999 repeticiones).
* ------------------------------------------------------------------------------
capture program drop modelo
program define modelo
    syntax varname(numeric), Trat(varname numeric) Cand(varlist numeric) W(varname numeric) ///
        [Otros(varlist numeric) Nombre(name)]
    preserve
    quietly {
        egen byte _m = rowmiss(`varlist' `trat' `otros' `cand' `w')
        keep if _m == 0
        tab prov, gen(_ip)
        drop _ip1
        unab ip : _ip*
    }
    local sel ""
    foreach v in `varlist' `trat' `otros' {
        quietly rlasso `v' `cand' `ip' [aw = `w'], partial(`ip') robust
        local sel `sel' `e(selected)'
    }
    local sel : list uniq sel
    local sel : list sel - ip
    display as text _n "{hline 78}" _n "`nombre': `varlist' sobre `trat' `otros'" _n "Controles elegidos: `sel'"
    regress `varlist' `trat' `otros' `sel' i.prov [aw = `w'], vce(cluster prov)
    if "`nombre'" != "" estimates store `nombre'
    boottest `trat', $B
    restore
end

* Candidatos a control: niveles de 2001 y 2010, poblacion y sus cuadrados
use "$raiz/data/base_modelos.dta", clear
foreach v in nbi01 edu01 agro01 pub01 rural01 formal_2001 formal_2010 pnc_2010 disc_2010 log_pob ///
    ocup_2001 informal_2001 ocup_2010 informal_2010 pre_formal bart_formal_pp bart_ocup_pp voto_k_2003 voto_k_2007 voto_k_2011 voto_k_2015 voto_k_2019 ///
    dip_k_2005 dip_k_2009 dip_k_2013 dip_k_2017 {
    gen sq_`v' = `v'^2
}
global C01 ""
foreach v in edu01 agro01 pub01 rural01 formal_2001 log_pob {
    global C01 "$C01 `v' sq_`v'"
}
global CAND "$C01 nbi01 sq_nbi01 formal_2010 sq_formal_2010 pnc_2010 sq_pnc_2010 disc_2010 sq_disc_2010"
* Criterio de candidatos: describir el punto de partida y no poder ser
* consecuencia de la expansion. Por eso en la etapa 2 entran el empleo total y
* el no registrado de 2010, igual que el registrado.
global CANDE "$CAND ocup_2010 sq_ocup_2010 informal_2010 sq_informal_2010"

* ==============================================================================
* ETAPA 1. ¿Siguieron las PNC a las dificultades o a la pobreza?
* ==============================================================================
* El censo 2010 pregunta por ALGUNA dificultad o limitacion permanente (ver aun
* con anteojos, oir, caminar, entender): no es la incapacidad del 76% que exige
* la pension. Ademas, quien ya cobraba la PNC en 2010 declara la dificultad, asi
* que la proporcion total (disc_2010) contiene a los propios pensionados. Se usa
* dif_sinpen: con alguna dificultad y sin jubilacion ni pension. Pobreza: NBI
* 2001. Las dos, en desvios estandar.
foreach v in dif_sinpen nbi01 {
    quietly summarize `v'
    gen z_`v' = (`v' - r(mean)) / r(sd)
}
summarize pnc_2010 pnc_2022 d_pnc [aw = pob_2010]
* R1. Las PNC pasan de 2,2% a 4,2% de la poblacion de 18 a 59 (promedio ponderado).

* Nivel 2022 y aumento 2010-2022 (en el aumento, la PNC de 2010 es candidata)
modelo pnc_2022, trat(z_dif_sinpen) otros(z_nbi01) cand($C01) w(pob_2010) nombre(e1_nivel)
modelo pnc_2022, trat(z_nbi01) otros(z_dif_sinpen) cand($C01) w(pob_2010)
modelo d_pnc, trat(z_dif_sinpen) otros(z_nbi01) cand($C01 pnc_2010 sq_pnc_2010) w(pob_2010) nombre(e1_aumento)
modelo d_pnc, trat(z_nbi01) otros(z_dif_sinpen) cand($C01 pnc_2010 sq_pnc_2010) w(pob_2010)
* R2. Controles elegidos. Nivel: dificultades +0,25 (wild 0,37), pobreza +0,75
*     (0,12). Aumento 2010-2022: dificultades +0,29 (0,11), pobreza +0,52 (0,008).

* Comparacion: controles fijos de 2001
reg pnc_2022 z_dif_sinpen z_nbi01 edu01 agro01 pub01 rural01 formal_2001 log_pob i.prov [aw = pob_2010], vce(cluster prov)
estimates store e1_nivel_fijos
boottest z_nbi01, $B
* R3. Controles fijos: dificultades +0,04 (0,87), pobreza +1,23 (0,003). La
*     pobreza (requisito de la pension) es positiva en todas las
*     especificaciones. En el nivel, con los controles elegidos (que incluyen el
*     empleo registrado de 2001, otra cara de la pobreza) deja de ser
*     significativa; en el aumento 2010-2022 resiste.

count if ratio > 1 & !missing(ratio)
* R4. 14 departamentos con mas pensionados en 2022 que personas con alguna
*     dificultad en 2010.

* ==============================================================================
* ETAPA 2. ¿Donde mas crecieron las PNC, cayo mas el empleo registrado?
* ==============================================================================
* Empleo registrado: asalariados con descuento jubilatorio y cuentapropistas con
* aportes / poblacion de 18 a 64 (Garganta y Gasparini, 2015). Se mide sobre la
* poblacion, no sobre los ocupados, para captar tambien a quien deja de trabajar.
* d_formal: cambio 2010-2022, en puntos.
modelo d_formal, trat(d_pnc) cand($CANDE) w(pob_2010) nombre(e2_principal)
* R5. Principal: -0,63 (wild < 0,001).

modelo pre_formal, trat(d_pnc) cand($C01 nbi01 sq_nbi01 disc_2010 sq_disc_2010 ocup_2001 sq_ocup_2001 informal_2001 sq_informal_2001) ///
    w(pob_2010) nombre(e2_placebo)
* R6. Placebo, empleo registrado 2001-2010 (solo candidatos previos a 2010):
*     +0,68 (wild 0,22).

modelo d_formal, trat(d_pnc) cand($CANDE pre_formal sq_pre_formal) w(pob_2010) nombre(e2_tendencia)
modelo d_formal, trat(d_pnc) cand($CANDE bart_formal_pp sq_bart_formal_pp bart_ocup_pp sq_bart_ocup_pp) w(pob_2010) nombre(e2_bartik)
* R7. Con la tendencia 2001-2010 como candidata: -0,70 (wild < 0,001). Con el
*     shock de demanda censal (Bartik): -0,64 (< 0,001). Sin el empleo total ni
*     el no registrado de 2010 entre los candidatos el coeficiente es -1,42:
*     mas de un empleo por pensionado, que no puede ser solo desincentivo. Sin
*     las provincias donde la captura censal de las PNC cambio mas de 15% entre
*     2010 y 2022 (src/84): -1,49 (0,015), 13 provincias. (Estos dos, en Python.)

* ---- ¿Dejar de trabajar o trabajar sin registro? Registrado = total - no registrado.
* Para que las partes sumen exacto, las tres regresiones usan los mismos
* controles: la union de los que elige el LASSO para cada resultado y para d_pnc.
capture program drop descomp
program define descomp
    syntax, Trat(varname numeric) Cand(varlist numeric) Pre(name) Nombre(name)
    preserve
    quietly {
        egen byte _m = rowmiss(`pre'formal `pre'ocup `pre'informal `trat' `cand' pob_2010)
        keep if _m == 0
        tab prov, gen(_ip)
        drop _ip1
        unab ip : _ip*
    }
    local sel ""
    foreach v in `pre'formal `pre'ocup `pre'informal `trat' {
        quietly rlasso `v' `cand' `ip' [aw = pob_2010], partial(`ip') robust
        local sel `sel' `e(selected)'
    }
    local sel : list uniq sel
    local sel : list sel - ip
    display as text _n "{hline 78}" _n "`nombre'. Controles comunes: `sel'"
    foreach v in formal ocup informal {
        quietly regress `pre'`v' `trat' `sel' i.prov [aw = pob_2010], vce(cluster prov)
        estimates store `nombre'_`v'
        display as text _n "`pre'`v': b = " %6.3f _b[`trat']
        boottest `trat', $B
    }
    restore
end
descomp, trat(d_pnc) cand($CANDE) pre(d_) nombre(e2_desc)
descomp, trat(d_pnc) cand($C01 nbi01 sq_nbi01 ocup_2001 sq_ocup_2001 informal_2001 sq_informal_2001) ///
    pre(pre_) nombre(e2_desc_pre)
* R8. 2010-2022: registrado -0,65 (wild 0,002) = total -0,41 (0,003) - no
*     registrado +0,24 (0,29). Placebo 2001-2010: registrado +0,65 (0,26),
*     total -0,53 (< 0,001), no registrado -1,18 (0,015). El empleo total ya caia
*     antes de la expansion; lo nuevo es el giro hacia el empleo no registrado.
*     (Mecanismos con salarios locales y microdatos del censo 2010, y prueba del
*     cambio de la pregunta del censo 2022: src/75 a src/84 del repositorio.)

* ==============================================================================
* ETAPA 3. ¿Donde mas crecieron las PNC, mejoro mas el voto al FdT?
* ==============================================================================
* Cambio del % de votos positivos del FdT entre dos elecciones sobre el
* crecimiento de las PNC en el mismo periodo (g_: serie provincial anual
* repartida por departamento). El voto inicial es candidato. Ponderado por votos
* positivos de 2011.
global CV "$C01 nbi01 sq_nbi01 formal_2010 sq_formal_2010 disc_2010 sq_disc_2010"
foreach p in 2003_2007 2007_2011 2011_2015 2015_2019 2019_2023 {
    local a = substr("`p'", 1, 4)
    modelo dk_`p', trat(g_`p') cand($CV voto_k_`a' sq_voto_k_`a') w(positivos_2011) nombre(pres_`p')
}
foreach p in 2005_2009 2009_2013 2013_2017 2017_2021 {
    local a = substr("`p'", 1, 4)
    modelo dd_`p', trat(g_`p') cand($CV dip_k_`a' sq_dip_k_`a') w(positivos_2011) nombre(dip_`p')
}
* R9. Presidente: 2003-07 (placebo) +0,35 (wild 0,81); 2007-11 +0,59 (0,35);
*     2011-15 +0,45 (0,24); 2015-19 -2,01 (0,10); 2019-23 +0,03 (0,98).
*     Diputados: 2005-09 -1,20 (0,61); 2009-13 +1,20 (0,053); 2013-17 -0,60
*     (0,55); 2017-21 -2,38 (0,31). Ninguno es significativo al 5%; el mas
*     cercano es 2009-13, los anios de mayor expansion.
*     (Elecciones a gobernador por provincia y eleccion: do/pnc_robustez.do.)

* ---- Tablas resumen (el p-valor de estas tablas es el convencional por
*      cluster; el que se informa es el de wild bootstrap, Prob>|t| de boottest)
estimates table e1_nivel e1_aumento e1_nivel_fijos, keep(z_dif_sinpen z_nbi01) b(%9.3f) se(%9.3f) p(%9.3f) stats(N)
estimates table e2_principal e2_placebo e2_tendencia e2_bartik, keep(d_pnc) b(%9.3f) se(%9.3f) p(%9.3f) stats(N)
estimates table e2_desc_formal e2_desc_ocup e2_desc_informal e2_desc_pre_formal e2_desc_pre_ocup e2_desc_pre_informal, ///
    keep(d_pnc) b(%9.3f) se(%9.3f) p(%9.3f) stats(N)
estimates table pres_2003_2007 pres_2007_2011 pres_2011_2015 pres_2015_2019 pres_2019_2023 ///
    dip_2005_2009 dip_2009_2013 dip_2013_2017 dip_2017_2021, ///
    keep(g_2003_2007 g_2007_2011 g_2011_2015 g_2015_2019 g_2019_2023 g_2005_2009 g_2009_2013 g_2013_2017 g_2017_2021) ///
    b(%9.3f) se(%9.3f) p(%9.3f) stats(N)
log close

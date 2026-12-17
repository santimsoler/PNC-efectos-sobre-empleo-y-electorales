* ==============================================================================
* Desarrollo Economico Aplicado - Trabajo individual
* Pablo Santiago Martinez Soler
*
* VERIFICACIONES COMPLEMENTARIAS (opcional). El dofile de la entrega es
* do/pnc_empleo_voto.do. Este archivo reune todas las verificaciones del informe:
* proporcionalidad del reparto, educacion, menores, stock y crecimiento,
* gobernador por provincia y eleccion (meta-analisis) y controles fijos de 2001.
*
* Preguntas: ¿las pensiones no contributivas (PNC) por invalidez son mas altas y
* crecieron mas donde habia mas personas con dificultades o mas pobreza? ¿Como se asocia su expansion
* con el empleo registrado y con el voto al Frente para la Victoria, el Frente de
* Todos y Union por la Patria (en adelante, FdT)?
*
* Unidad: departamento (CABA = una sola unidad). PNC: proporcion de personas de
* 18 a 59 anios que cobran solo una PNC, sin las mujeres con 7 hijos o mas y sin
* quienes declaran un empleo registrado. Todas las regresiones comparan
* departamentos de la misma provincia (efectos fijos de provincia), con errores
* agrupados por provincia (23 grupos) y p-valores de wild cluster bootstrap.
*
* ESPECIFICACION PRINCIPAL: los controles de cada regresion los elige un algoritmo,
* la doble seleccion con LASSO (Belloni, Chernozhukov y Hansen, 2014): se eligen los
* controles que predicen el resultado y los que predicen la variable de interes,
* con penalidad rigurosa (rlasso, lassopack), sacando antes los efectos fijos de
* provincia; la regresion final incluye la union de los elegidos. La
* especificacion anterior (cinco controles fijos de 2001) queda como robustez.
*
* Estructura (tres etapas):
*   Etapa 1. Base de analisis y crecimiento de las PNC.
*   Etapa 2. P1: ¿las PNC siguieron a las dificultades o a la pobreza?
*   Etapa 3. P2: empleo registrado; P3: voto (nacional y gobernador); robustez.
*
* Bases (carpeta data/; se construyen con do/00_construir_bases.do):
*   base_modelos.dta      una fila por departamento (base_analisis + PNC anual,
*                         Bartik, educacion; ver 00_construir_bases.do, seccion 3)
*   panel_gobernador.dta  departamento x eleccion a gobernador
* Requiere: boottest (ssc install boottest) y lassopack (ssc install lassopack).
* Los numeros R# son los de Python (src/71, src/65, src/64, src/62), con la misma
* penalidad; Stata puede elegir algun control distinto y mover algo el coeficiente.
*
* Uso: desde la carpeta raiz del repositorio, do do/pnc_robustez.do
* ==============================================================================
version 16
clear all
set more off
if "$raiz" == "" global raiz "`c(pwd)'"
global datos "$raiz/data"
capture which boottest
if _rc ssc install boottest
capture log close
log using "$raiz/resultados/pnc_robustez.log", replace text
global C01 "nbi01 edu01 agro01 pub01 rural01"
global B "reps(9999) weighttype(webb) seed(12345) nograph"
capture which rlasso
if _rc ssc install lassopack

* Candidatos a control: controles de 2001, niveles iniciales, discapacidad y poblacion
global BASE "nbi01 edu01 agro01 pub01 rural01 formal_2001 formal_2010 pnc_2010 disc_2010 log_pob"

* ------------------------------------------------------------------------------
* Programas
* ------------------------------------------------------------------------------
* modelo y, trat(x) cand(...) w(peso) [otros(...) si(cond) nofe nombre(n) noboot]
*   1. se queda con las observaciones completas (y con la condicion si);
*   2. doble seleccion: rlasso de y y de cada variable de interes sobre los
*      candidatos, con los efectos fijos de provincia sacados antes (partial);
*   3. regresion con la union de los controles elegidos, efectos fijos de
*      provincia, errores agrupados por provincia y wild cluster bootstrap.
capture program drop modelo
program define modelo, rclass
    version 16
    syntax varname(numeric), Trat(varname numeric) Cand(varlist numeric) W(varname numeric) ///
        [Otros(varlist numeric) Si(string) NOFE Nombre(name) NOBOOT]
    preserve
    if "`si'" != "" keep if `si'
    quietly {
        egen byte _m = rowmiss(`varlist' `trat' `otros' `cand' `w')
        keep if _m == 0
    }
    local part ""
    local ip ""
    local fe ""
    local vce "vce(robust)"
    if "`nofe'" == "" {
        quietly tab prov, gen(_ip)
        quietly drop _ip1
        unab ip : _ip*
        local part "partial(`ip')"
        local fe "i.prov"
        local vce "vce(cluster prov)"
    }
    local sel ""
    foreach v in `varlist' `trat' `otros' {
        quietly rlasso `v' `cand' `ip' [aw = `w'], `part' robust
        local sel `sel' `e(selected)'
    }
    local sel : list uniq sel
    local sel : list sel - ip
    display as text _n "{hline 78}" _n "`nombre': `varlist' sobre `trat' `otros'" _n "Controles elegidos: `sel'"
    regress `varlist' `trat' `otros' `sel' `fe' [aw = `w'], `vce'
    return scalar b  = _b[`trat']
    return scalar se = _se[`trat']
    return scalar N  = e(N)
    if "`nombre'" != "" estimates store `nombre'
    if "`noboot'" == "" & "`nofe'" == "" {
        boottest `trat', $B
        return scalar p_wild = r(p)
    }
    restore
end

* meta [if]: meta-analisis de efectos aleatorios (DerSimonian-Laird) de b y se
capture program drop meta
program define meta
    syntax [if]
    preserve
    if "`if'" != "" quietly keep `if'
    quietly {
        gen double w = 1/se^2
        summarize w, meanonly
        scalar sw = r(sum)
        gen double wb = w*b
        summarize wb, meanonly
        scalar bfe = r(sum)/sw
        gen double q = w*(b - bfe)^2
        summarize q, meanonly
        scalar Q = r(sum)
        count
        scalar k = r(N)
        gen double w2 = w^2
        summarize w2, meanonly
        scalar tau2 = max(0, (Q - (k - 1))/(sw - r(sum)/sw))
        gen double wr = 1/(se^2 + tau2)
        summarize wr, meanonly
        scalar swr = r(sum)
        gen double wrb = wr*b
        summarize wrb, meanonly
        scalar m = r(sum)/swr
        scalar sem = 1/sqrt(swr)
        count if b > 0
        scalar npos = r(N)
    }
    display as text "  k = " k "  positivos = " npos "  media = " %6.3f m "  ee = " %6.3f sem "  p = " %6.3f 2*normal(-abs(m/sem))
    restore
end


* ------------------------------------------------------------------------------
* ETAPA 1. Base de analisis
* ------------------------------------------------------------------------------
use "$datos/base_modelos.dta", clear

* Cuadrados de los candidatos (el algoritmo elige entre niveles y cuadrados)
foreach v in nbi01 edu01 agro01 pub01 rural01 formal_2001 formal_2010 pnc_2010 pnct_2010 disc_2010 log_pob ///
    voto_k_2003 voto_k_2007 voto_k_2011 voto_k_2015 voto_k_2019 dip_k_2005 dip_k_2009 dip_k_2013 dip_k_2017 ///
    fp_baja_2010 fp_media_2010 fp_univ_2010 fo_baja_2010 fo_univ_2010 bart_formal_pp bart_ocup_pp pre_formal {
    capture gen sq_`v' = `v'^2
}
* Candidatos: niveles y cuadrados
global CAND ""
foreach v in $BASE {
    global CAND "$CAND `v' sq_`v'"
}

* P1. ¿Cuanto crecieron las PNC?
summarize pnc_2010 pnc_2022 d_pnc [aw = pob_2010]
* R1. 505 departamentos. Las PNC pasan de 2,2% a 4,2% de la poblacion de 18 a
*     59 (promedio ponderado); el aumento va de 1,1 a 6,0 puntos entre los
*     percentiles 10 y 90 de los departamentos.

* ------------------------------------------------------------------------------
* ETAPA 2. ¿Siguieron las PNC a las dificultades o a la pobreza?
* ------------------------------------------------------------------------------
* El censo 2010 pregunta por ALGUNA dificultad o limitacion permanente (ver aun
* con anteojos, oir, caminar, entender): no es la incapacidad del 76% que exige
* la pension. Ademas, quienes ya cobraban la PNC en 2010 declaran la dificultad,
* de modo que disc_2010 contiene a los propios pensionados (y la PNC de 2022
* depende mucho de la de 2010). Por eso se usa dif_sinpen: con alguna dificultad
* y sin jubilacion ni pension. Dificultades y pobreza en desvios estandar.
foreach v in dif_sinpen disc_2010 nbi01 {
    quietly summarize `v'
    gen z_`v' = (`v' - r(mean)) / r(sd)
}
global CQ1n ""
foreach v in edu01 agro01 pub01 rural01 formal_2001 log_pob {
    global CQ1n "$CQ1n `v' sq_`v'"
}
global CQ1 "$CQ1n pnc_2010 sq_pnc_2010"

* P2a. Nivel de PNC en 2022: controles elegidos (principal) y controles fijos
modelo pnc_2022, trat(z_dif_sinpen) otros(z_nbi01) cand($CQ1n) w(pob_2010) nombre(q1_niv_d)
modelo pnc_2022, trat(z_nbi01) otros(z_dif_sinpen) cand($CQ1n) w(pob_2010) nombre(q1_niv_n)
reg pnc_2022 z_dif_sinpen z_nbi01 edu01 agro01 pub01 rural01 formal_2001 log_pob i.prov [aw = pob_2010], vce(cluster prov)
estimates store q1_niv_fijos
* R2a. Controles elegidos: dificultades +0,12 (wild 0,59), pobreza +0,47 (wild
*      0,37). Controles fijos: dificultades +0,04 (0,90), pobreza +1,23 (0,004).

* P2b. Aumento 2010-2022
modelo d_pnc, trat(z_dif_sinpen) otros(z_nbi01) cand($CQ1) w(pob_2010) nombre(q1_crec_d)
modelo d_pnc, trat(z_nbi01) otros(z_dif_sinpen) cand($CQ1) w(pob_2010) nombre(q1_crec_n)
reg d_pnc z_dif_sinpen z_nbi01 edu01 agro01 pub01 rural01 formal_2001 log_pob pnc_2010 i.prov [aw = pob_2010], vce(cluster prov)
estimates store q1_crec_fijos
* R2b. Controles elegidos: dificultades +0,10 (wild 0,59), pobreza +0,46 (wild
*      0,059). Controles fijos: dificultades +0,20 (0,32), pobreza +0,68 (0,003).
*      La pobreza es positiva en todas las especificaciones; con los controles
*      elegidos pierde significatividad porque el algoritmo elige el empleo
*      registrado de 2001, otra cara de la pobreza.

* P2c. ¿Por que no la medida original? Con disc_2010 el nivel parece seguir a
*      las dificultades: es el efecto de los pensionados dentro de la medida
modelo pnc_2022, trat(z_disc_2010) otros(z_nbi01) cand($CQ1n) w(pob_2010) nombre(q1_niv_orig) noboot
* R2c. disc_2010 +1,60, pobreza +0,26.

* P2d. ¿Hay departamentos con mas pensionados que personas con dificultades?
count if ratio > 1 & !missing(ratio)
* R2d. 14 departamentos (rurales del norte, ~40% de NBI).

* P2e. Proporcionalidad: la pension exige dificultad Y falta de recursos, asi que
*      las pensiones deberian crecer con el grupo elegible (dificultad x pobreza)
gen zdzn  = z_dif_sinpen * z_nbi01
gen zdzn0 = z_disc_2010 * z_nbi01
reg pnc_2022 zdzn z_dif_sinpen z_nbi01 edu01 agro01 pub01 rural01 formal_2001 log_pob i.prov [aw = pob_2010], vce(cluster prov)
boottest zdzn, $B
reg pnc_2022 zdzn0 z_disc_2010 z_nbi01 edu01 agro01 pub01 rural01 formal_2001 log_pob i.prov [aw = pob_2010], vce(cluster prov)
boottest zdzn0, $B
gen l_pnc22 = ln(pnc_2022)
gen l_elig  = ln(dif_sinpen * nbi01 / 100)
reg l_pnc22 l_elig edu01 agro01 pub01 rural01 formal_2001 log_pob i.prov [aw = pob_2010], vce(cluster prov)
boottest l_elig, $B
* R2e. Interaccion +0,20 (wild 0,29); con la medida total, +0,61 (wild 0,030).
*      Elasticidad al grupo elegible 0,08 (wild 0,28): dentro de cada provincia
*      las pensiones crecen mucho menos que en proporcion al grupo elegible.

* P2f. Entre provincias: pensiones observadas / esperadas por dificultades y pobreza
gen l_dif = ln(dif_sinpen)
gen l_nbi = ln(nbi01)
reg l_pnc22 l_dif l_nbi [aw = pob_2010]
predict res_prov, resid
preserve
collapse (mean) res_prov [aw = pob_2010], by(prov)
gen exceso = exp(res_prov)              // exp del residuo medio de la provincia
sort exceso
list prov exceso, noobs sep(0)
restore
* R2f. De 0,72 (Neuquen) a 1,73 (Santiago del Estero): con iguales dificultades y
*      pobreza, las pensiones difieren en mas del doble entre provincias.

* ------------------------------------------------------------------------------
* ETAPA 3. P2: empleo registrado. P3: voto. Robustez
* ------------------------------------------------------------------------------
* cands varlist: devuelve en r(l) la lista de niveles y cuadrados
capture program drop cands
program define cands, rclass
    syntax varlist
    local out ""
    foreach v of local varlist {
        capture confirm variable sq_`v'
        if _rc gen sq_`v' = `v'^2
        local out `out' `v' sq_`v'
    }
    return local l "`out'"
end

* ---- P2. Empleo registrado 2010-2022 (controles elegidos por el algoritmo)
cands $BASE
modelo d_formal, trat(d_pnc) cand(`r(l)') w(pob_2010) nombre(emp_principal)
* R3a. Principal: -1,42 (p = 0,004; wild 0,001).
cands nbi01 edu01 agro01 pub01 rural01 formal_2001 formal_2010 pnc_2010 dif_sinpen log_pob
modelo d_formal, trat(d_pnc) cand(`r(l)') w(pob_2010) nombre(emp_difsinpen)
* R3a'. Con las dificultades sin pension entre los candidatos: -1,43 (wild 0,002).

cands nbi01 edu01 agro01 pub01 rural01 formal_2001 disc_2010 log_pob     // sin variables de 2010
modelo pre_formal, trat(d_pnc) cand(`r(l)') w(pob_2010) nombre(emp_placebo)
* R3b. Placebo 2001-2010: +0,64 (p = 0,274; wild 0,370).

cands $BASE pre_formal
modelo d_formal, trat(d_pnc) cand(`r(l)') w(pob_2010) nombre(emp_tendencia)
* R3c. Con la tendencia previa entre los candidatos: -0,66 (wild < 0,001).

cands nbi01 edu01 agro01 pub01 rural01 formal_2001 formal_2010 pnct_2010 disc_2010 log_pob
modelo d_formal, trat(d_pnct) cand(`r(l)') w(pob_2010) nombre(emp_todos)
* R3d. Con todos los pensionados no contributivos: -0,68 (wild 0,004).

cands $BASE bart_formal_pp bart_ocup_pp
modelo d_formal, trat(d_pnc) cand(`r(l)') w(pob_2010) nombre(emp_bartik)
* R3e. Con el shock de demanda censal (Bartik) como candidato: -0,88 (wild 0,002).

cands $BASE
modelo d_formal, trat(d_men) cand(`r(l)') w(pob_2010) nombre(emp_menores)
* R3f. Pensiones a menores (6-17) como medida de la intensidad local: -1,51 (wild 0,010).

* Por nivel educativo: empleo registrado sobre la poblacion de 18-64 de cada grupo
* (departamentos con al menos 200 personas del grupo en 2010)
foreach k in baja media univ {
    cands $BASE fp_`k'_2010
    modelo d_fp_`k', trat(d_pnc) cand(`r(l)') w(pob_2010) si(n_`k'_2010 >= 200) nombre(emp_`k')
}
* R3g. Hasta secundario incompleto -0,80 (wild 0,001); secundario completo a
*      universitario incompleto -0,55 (0,001); universitario completo -0,73 (0,049).
cands $BASE fp_baja_2010 fp_univ_2010
modelo brecha_fp, trat(d_pnc) cand(`r(l)') w(pob_2010) si(n_univ_2010 >= 200) nombre(emp_brecha_p)
cands $BASE fo_baja_2010 fo_univ_2010
modelo brecha_fo, trat(d_pnc) cand(`r(l)') w(pob_2010) si(n_univ_2010 >= 200) nombre(emp_brecha_o)
* R3h. Brecha baja educacion - universitarios: -0,61 (wild 0,71) sobre poblacion y
*      -1,03 (wild 0,40) sobre ocupados. La prueba tiene poca potencia: 168 de los
*      505 departamentos tienen menos de 200 universitarios de 18-64 en 2010. No
*      confirma ni descarta el desincentivo.

* ---- P3a. Voto nacional: cambio del voto en cada par de elecciones sobre el
*      crecimiento de las PNC en el mismo periodo (pa_ anual, src/57)
cands nbi01 edu01 agro01 pub01 rural01 formal_2001 formal_2010 disc_2010 log_pob     // sin pnc_2010
local base_cand "`r(l)'"
foreach p in 2003_2007 2007_2011 2011_2015 2015_2019 2019_2023 {
    local a = substr("`p'", 1, 4)
    cands voto_k_`a'
    modelo dk_`p', trat(g_`p') cand(`base_cand' `r(l)') w(positivos_2011) nombre(pres_`p')
}
foreach p in 2005_2009 2009_2013 2013_2017 2017_2021 {
    local a = substr("`p'", 1, 4)
    cands dip_k_`a'
    modelo dd_`p', trat(g_`p') cand(`base_cand' `r(l)') w(positivos_2011) nombre(dip_`p')
}
* R4a. Presidente: 2003-07 +0,60 (wild 0,68); 2007-11 +0,34 (0,52); 2011-15
*      +0,43 (0,23); 2015-19 -1,50 (0,40); 2019-23 -0,50 (0,69). Diputados:
*      2005-09 -1,38 (0,42); 2009-13 +1,30 (p = 0,013; wild 0,015); 2013-17
*      -1,51 (0,34); 2017-21 -1,73 (0,48). Nueve comparaciones, siete posteriores
*      al inicio de la expansion: con Bonferroni (0,05/7) ninguna es significativa.

* ---- P3b. Stock y crecimiento (exploratorio; antes de 2010 son casi colineales)
*      voto(a1) - voto de la primera eleccion; stock = PNC al inicio del periodo
foreach par in "pres 2007 2011 voto_k_ 2003" "pres 2011 2015 voto_k_ 2003" "dip 2009 2013 dip_k_ 2005" {
    tokenize `par'
    local a0 = `2'
    local a1 = `3'
    local pre "`4'"
    local b0 = `5'
    gen y_sg = `pre'`a1' - `pre'`b0'
    gen stock_sg = pa_`a0'
    gen crec_sg = pa_`a1' - pa_`a0'
    gen base_sg = `pre'`b0'
    gen sq_base_sg = base_sg^2
    modelo y_sg, trat(crec_sg) otros(stock_sg) cand(`base_cand' base_sg sq_base_sg) w(positivos_2011) nombre(sg_c_`1'`a1')
    modelo y_sg, trat(stock_sg) otros(crec_sg) cand(`base_cand' base_sg sq_base_sg) w(positivos_2011) nombre(sg_s_`1'`a1')
    drop y_sg stock_sg crec_sg base_sg sq_base_sg
}
* R4b. Presidente 2011: stock -1,09 (wild 0,58), crecimiento +1,00 (0,30); 2015:
*      stock +0,68 (0,064), crecimiento +0,37 (0,55); diputados 2013: stock -0,08
*      (0,90), crecimiento +1,19 (0,13). Es una pista, no una prueba.

* ---- P3c. Gobernador: una regresion por provincia y eleccion (sin agrupar)
use "$datos/panel_gobernador.dta", clear
foreach v in nbi01 edu01 agro01 pub01 rural01 formal_2001 formal_2010 disc_2010 log_pob base {
    gen sq_`v' = `v'^2
}
global CG "nbi01 sq_nbi01 edu01 sq_edu01 agro01 sq_agro01 pub01 sq_pub01 rural01 sq_rural01 formal_2001 sq_formal_2001 formal_2010 sq_formal_2010 disc_2010 sq_disc_2010 log_pob sq_log_pob base sq_base"
tempfile res
postfile ph int(prov a1 fpv) double(b se) using `res', replace
levelsof grupo, local(grupos)
foreach g of local grupos {
    quietly summarize a0 if grupo == `g'
    local a0 = r(mean)
    quietly summarize fpv if grupo == `g'
    local f = r(mean)
    quietly summarize prov if grupo == `g'
    local p = r(mean)
    quietly summarize a1 if grupo == `g'
    local a1 = r(mean)
    if `a0' >= 2011 {      // desde 2011 se pueden separar stock y crecimiento
        modelo y, trat(crec) otros(stock) cand($CG) w(w) si(grupo == `g') nofe nombre(gob_`g')
    }
    else {
        modelo y, trat(crec) cand($CG) w(w) si(grupo == `g') nofe nombre(gob_`g')
    }
    post ph (`p') (`a1') (`f') (r(b)) (r(se))
}
postclose ph
use `res', clear
display as text _n "Meta-analisis (efectos aleatorios) del coeficiente de crecimiento, gobernador"
display "Todas:"
meta
display "Gobernador PJ-FpV:"
meta if fpv == 1
display "PJ-FpV sin Buenos Aires:"
meta if fpv == 1 & prov != 6
display "No PJ-FpV:"
meta if fpv == 0
* R4c. (Python, HC3) 29 estimaciones: todas +1,09 (p = 0,087); PJ-FpV (16) +1,73
*      (p = 0,001); sin Buenos Aires +1,95; no PJ-FpV (13) -0,69 (p = 0,63).
*      Por provincia, con el modelo simple (crecimiento + voto base) las nueve
*      provincias PJ-FpV tienen signo positivo; con los controles elegidos, seis
*      de nueve. Antes de 2010 el "crecimiento" de cada departamento es
*      proporcional a su nivel de 2010 dentro de la provincia: esos periodos miden
*      sobre todo el stock.

* ---- ROBUSTEZ. Especificacion anterior: cinco controles fijos de 2001
use "$datos/base_modelos.dta", clear
global C01 "nbi01 edu01 agro01 pub01 rural01"
reg d_formal d_pnc formal_2010 $C01 i.prov [aw = pob_2010], vce(cluster prov)
estimates store r_lab
boottest d_pnc, $B
reg pre_formal d_pnc formal_2001 $C01 i.prov [aw = pob_2010], vce(cluster prov)
estimates store r_lab_placebo
boottest d_pnc, $B
reg d_formal d_pnc formal_2010 pre_formal $C01 i.prov [aw = pob_2010], vce(cluster prov)
estimates store r_lab_pre
boottest d_pnc, $B
reg dk_2011_2015 d_pnc voto_k_2011 pnc_2010 formal_2010 $C01 i.prov [aw = positivos_2011], vce(cluster prov)
estimates store r_pres
boottest d_pnc, $B
reg dd_2009_2013 d_pnc dip_k_2009 pnc_2010 formal_2010 $C01 i.prov [aw = positivos_2011], vce(cluster prov)
estimates store r_dip
boottest d_pnc, $B
* R5. Controles fijos de 2001: empleo -0,98 (wild 0,001); placebo +0,74 (0,28); con
*     tendencia previa -0,72 (< 0,001); presidente 2011-15 (aumento 2010-22) +0,42
*     (wild 0,10); diputados 2009-13 +1,34 (wild 0,052).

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
* R6. Empleo: -2,01 / -0,61 / -0,38 (p = 0,057) / -0,73. Presidente 2011-15:
*     +0,79 / +0,67 / +0,72 / +0,28. Diputados 2009-13: +1,52 / +1,67 / +1,49 / +1,16.

* ---- Tablas resumen
estimates table q1_niv_d q1_niv_n q1_niv_fijos q1_crec_d q1_crec_n q1_crec_fijos, keep(z_dif_sinpen z_nbi01) b(%9.3f) se(%9.3f) p(%9.3f) stats(N)
estimates table emp_principal emp_difsinpen emp_placebo emp_tendencia emp_todos emp_bartik emp_menores ///
    emp_baja emp_media emp_univ emp_brecha_p emp_brecha_o, keep(d_pnc d_pnct d_men) b(%9.3f) se(%9.3f) p(%9.3f) stats(N)
estimates table pres_2003_2007 pres_2007_2011 pres_2011_2015 pres_2015_2019 pres_2019_2023 ///
    dip_2005_2009 dip_2009_2013 dip_2013_2017 dip_2017_2021, ///
    keep(g_2003_2007 g_2007_2011 g_2011_2015 g_2015_2019 g_2019_2023 g_2005_2009 g_2009_2013 g_2013_2017 g_2017_2021) b(%9.3f) se(%9.3f) p(%9.3f) stats(N)
estimates table r_lab r_lab_placebo r_lab_pre r_pres r_dip, keep(d_pnc) b(%9.3f) se(%9.3f) p(%9.3f) stats(N)
log close

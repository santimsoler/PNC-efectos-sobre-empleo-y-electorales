* ==============================================================================
* Desarrollo Economico Aplicado - Trabajo individual
* Pablo Santiago Martinez Soler
*
* VERIFICACIONES DEL INFORME (complemento de do/pnc_empleo_voto.do)
* Reproduce en Stata todo lo que el informe no toma del dofile principal:
*   A. Reparto (seccion 4): tabla 2 completa, medida de dificultades sin
*      corregir, menores de 6 a 17, pruebas de proporcionalidad (tabla 3).
*   B. Empleo (seccion 5.1): filas 5 a 9 de la tabla 4 y la prueba del cambio
*      de la pregunta del censo 2022 (captura censal por provincia).
*   C. Mecanismos (seccion 5.2): efecto ingreso por departamento (peso de la
*      pension frente al salario local, con y sin tendencia previa) y con las
*      celdas de microdatos del censo 2010 (tabla 6 y hogar).
*   D. Voto a gobernador (seccion 6): una regresion por provincia y eleccion,
*      meta-analisis (tabla 8) y candidato que repite o cambia.
*
* Bases (todas en data/):
*   base_modelos.dta, panel_gobernador.dta, captura_censal_provincias.csv,
*   gobernadores_candidato.csv, salarios/salario_relativo_dpto_2007_2023.csv,
*   salarios/indice_salario_composicion2001.csv,
*   censo/censo2010_hogar_pnc_celdas.csv
* Requiere boottest y lassopack (se instalan si faltan).
* La seccion C con microdatos es la mas lenta (42 regresiones con 135.000
* celdas y bootstrap); para una prueba rapida, cambiar reps(9999) por reps(999).
*
* Uso: desde la carpeta raiz del repositorio, do do/pnc_robustez.do
* ==============================================================================
version 16
clear all
set more off
set varabbrev off
if "$raiz" == "" global raiz "`c(pwd)'"
global datos "$raiz/data"
capture which boottest
if _rc ssc install boottest
capture which rlasso
if _rc ssc install lassopack
capture mkdir "$raiz/resultados"
capture log close
log using "$raiz/resultados/pnc_robustez.log", replace text
global B "reps(9999) weighttype(webb) seed(12345) nograph"

* ------------------------------------------------------------------------------
* Programas
* ------------------------------------------------------------------------------
* modelo y, trat(x) cand(...) w(peso) [otros(...) si(cond) nofe nombre(n) noboot]
*   doble seleccion con rlasso (efectos fijos de provincia como regresores no
*   penalizados), regresion con la union de los controles elegidos, efectos
*   fijos de provincia, errores por provincia y wild cluster bootstrap.
*   Con nofe (una sola provincia): sin efectos fijos y errores HC3.
capture program drop modelo
program define modelo, rclass
    syntax varname(numeric), Trat(varname numeric) Cand(varlist numeric) W(varname numeric) ///
        [Otros(varlist numeric) Si(string) NOFE Nombre(name) NOBOOT]
    preserve
    if "`si'" != "" quietly keep if `si'
    quietly {
        egen byte _m = rowmiss(`varlist' `trat' `otros' `cand' `w')
        keep if _m == 0
    }
    local part ""
    local ip ""
    local fe ""
    local vce "vce(hc3)"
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

* fijos y x controles, w(peso) [si(cond)]: regresion con efectos fijos de
* provincia, errores por provincia y wild bootstrap del primer regresor
capture program drop fijos
program define fijos
    syntax varlist(min=2 numeric), W(varname numeric) [Si(string)]
    gettoken y xs : varlist
    gettoken x1 : xs
    display as text _n "{hline 78}"
    if "`si'" != "" regress `y' `xs' i.prov [aw = `w'] if `si', vce(cluster prov)
    else regress `y' `xs' i.prov [aw = `w'], vce(cluster prov)
    boottest `x1', $B
end

* meta [if]: meta-analisis de efectos aleatorios (DerSimonian-Laird) de b y se
capture program drop meta
program define meta, rclass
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
    return scalar m = m
    return scalar se = sem
    restore
end

* ==============================================================================
* A. REPARTO: ¿las PNC siguieron a las dificultades o a la pobreza?
* ==============================================================================
use "$datos/base_modelos.dta", clear
foreach v in edu01 agro01 pub01 rural01 formal_2001 log_pob nbi01 formal_2010 pnc_2010 pnct_2010 disc_2010 ///
    dif_sinpen ocup_2010 informal_2010 {
    gen sq_`v' = `v'^2
}
global C01 ""
foreach v in edu01 agro01 pub01 rural01 formal_2001 log_pob {
    global C01 "$C01 `v' sq_`v'"
}
global F01 "edu01 agro01 pub01 rural01 formal_2001 log_pob"
foreach v in dif_sinpen disc_2010 nbi01 disc617 {
    quietly summarize `v'
    gen z_`v' = (`v' - r(mean)) / r(sd)
}

* A1. Tabla 2: nivel 2022 y aumento 2010-2022, tres especificaciones
* Controles elegidos (ya en el dofile principal; se repiten para la tabla)
modelo pnc_2022, trat(z_dif_sinpen) otros(z_nbi01) cand($C01) w(pob_2010) nombre(a1_niv_d)
modelo pnc_2022, trat(z_nbi01) otros(z_dif_sinpen) cand($C01) w(pob_2010) nombre(a1_niv_n)
modelo d_pnc, trat(z_dif_sinpen) otros(z_nbi01) cand($C01 pnc_2010 sq_pnc_2010) w(pob_2010) nombre(a1_aum_d)
modelo d_pnc, trat(z_nbi01) otros(z_dif_sinpen) cand($C01 pnc_2010 sq_pnc_2010) w(pob_2010) nombre(a1_aum_n)
* Controles fijos de 2001 (en el aumento, tambien la PNC de 2010)
fijos pnc_2022 z_dif_sinpen z_nbi01 $F01, w(pob_2010)
fijos pnc_2022 z_nbi01 z_dif_sinpen $F01, w(pob_2010)
fijos d_pnc z_dif_sinpen z_nbi01 $F01 pnc_2010, w(pob_2010)
fijos d_pnc z_nbi01 z_dif_sinpen $F01 pnc_2010, w(pob_2010)
* Sin controles
fijos pnc_2022 z_dif_sinpen z_nbi01, w(pob_2010)
fijos pnc_2022 z_nbi01 z_dif_sinpen, w(pob_2010)
fijos d_pnc z_dif_sinpen z_nbi01, w(pob_2010)
fijos d_pnc z_nbi01 z_dif_sinpen, w(pob_2010)
* R-A1. Fijos: nivel +0,04 (0,90) / +1,23 (0,003); aumento +0,20 (0,32) /
*       +0,68 (0,003). Sin controles: nivel -0,77 (0,048) / +2,85 (< 0,001);
*       aumento -0,37 (0,008) / +1,40 (< 0,001).

* A2. Medida sin corregir (incluye a los pensionados de 2010)
modelo pnc_2022, trat(z_disc_2010) otros(z_nbi01) cand($C01) w(pob_2010) nombre(a2_orig)
* R-A2. Dificultades +1,53 (< 0,001), pobreza +0,51 (no significativa).

* A3. Menores de 6 a 17: la pension es casi con seguridad por invalidez
fijos pnc617_22 z_disc617 z_nbi01 $F01, w(pob_2010)
fijos pnc617_22 z_nbi01 z_disc617 $F01, w(pob_2010)
* R-A3. Dificultades +0,25 (0,073), pobreza +0,20 (0,038).

* A4. Proporcionalidad (tabla 3). Grupo elegible: dificultades x pobreza.
gen zdzn  = z_dif_sinpen * z_nbi01
gen zdzn0 = z_disc_2010 * z_nbi01
fijos pnc_2022 zdzn z_dif_sinpen z_nbi01 $F01, w(pob_2010)
fijos pnc_2022 zdzn0 z_disc_2010 z_nbi01 $F01, w(pob_2010)
modelo pnc_2022, trat(zdzn) otros(z_dif_sinpen z_nbi01) cand($C01) w(pob_2010) nombre(a4_int)
modelo pnc_2022, trat(zdzn0) otros(z_disc_2010 z_nbi01) cand($C01) w(pob_2010) nombre(a4_int0)
* R-A4a. Interaccion, controles fijos +0,20 (0,29); medida total +0,61
*        (0,027). Controles elegidos -0,17 (0,36) y +0,32 (0,39).
gen l_pnc22 = ln(pnc_2022)
gen l_elig  = ln(dif_sinpen * nbi01 / 100)
fijos l_pnc22 l_elig, w(pob_2010)
fijos l_pnc22 l_elig $F01, w(pob_2010)
modelo l_pnc22, trat(l_elig) cand($C01) w(pob_2010) nombre(a4_elast)
* R-A4b. Elasticidad sin controles 0,37 (0,12); fijos 0,08 (0,28);
*        controles elegidos 0,09 (0,30). Bajo proporcionalidad, cercana a 1.

* PNC por elegible estimado, por decil de NBI
preserve
keep if !missing(pnc_2022, dif_sinpen, nbi01, disc_2010)
xtile dec = nbi01, nq(10)
gen elig = dif_sinpen * nbi01 / 100
collapse (mean) nbi01 dif_sinpen pnc_2022 elig [aw = pob_2010], by(dec)
gen pnc_por_elegible = pnc_2022 / elig
list dec nbi01 pnc_2022 elig pnc_por_elegible, noobs sep(0)
restore
* R-A4c. 5,2 en el decil de menor NBI y 2,3 en el de mayor (minimo 2,0).

* Pares de departamentos de la misma provincia con NBI y dificultades parecidas
preserve
keep if !missing(pnc_2022, dif_sinpen, nbi01, disc_2010)
keep dpto prov nbi01 dif_sinpen pnc_2022
tempfile pares
save `pares'
rename (dpto nbi01 dif_sinpen pnc_2022) (dpto_b nbi_b dif_b pnc_b)
joinby prov using `pares'
keep if dpto < dpto_b
gen razon = max(pnc_2022, pnc_b) / min(pnc_2022, pnc_b)
keep if abs(nbi01 - nbi_b) <= 3 & abs(dif_sinpen - dif_b) <= 1.5
count
count if razon >= 2
count if razon >= 3
restore
* R-A4d. 2.609 pares; el doble o mas en 6,5%; el triple o mas en 0,3% (9).

* Entre provincias: pensiones observadas / esperadas por dificultades y pobreza
gen l_dif = ln(dif_sinpen)
gen l_nbi = ln(nbi01)
regress l_pnc22 l_dif l_nbi [aw = pob_2010]
predict res_prov, resid
preserve
collapse (mean) res_prov [aw = pob_2010], by(prov)
gen exceso = exp(res_prov)
sort exceso
list prov exceso, noobs sep(0)
restore
regress l_pnc22 i.prov [aw = pob_2010]
display as text "Parte de la varianza del log de las PNC entre provincias: " %5.3f e(r2)
* R-A4e. De 0,72 (Neuquen, 58) a 1,73 (Santiago del Estero, 86); 70% de la
*        varianza entre provincias.

count if ratio > 1 & !missing(ratio)
* R-A5. 14 departamentos con mas pensionados en 2022 que personas con alguna
*       dificultad en 2010.

* ==============================================================================
* B. EMPLEO REGISTRADO: filas 5 a 9 de la tabla 4 y captura censal
* ==============================================================================
global CAND "$C01 nbi01 sq_nbi01 formal_2010 sq_formal_2010 pnc_2010 sq_pnc_2010 disc_2010 sq_disc_2010"
global CANDE "$CAND ocup_2010 sq_ocup_2010 informal_2010 sq_informal_2010"
local c_pnct : subinstr global CANDE "pnc_2010 sq_pnc_2010" "pnct_2010 sq_pnct_2010"
local c_dsp  : subinstr global CANDE "disc_2010 sq_disc_2010" "dif_sinpen sq_dif_sinpen"

modelo d_formal, trat(d_pnct) cand(`c_pnct') w(pob_2010) nombre(b1_todos)
* R-B1. Todos los pensionados no contributivos -0,42 (wild < 0,001).
modelo d_formal, trat(d_men) cand($CANDE) w(pob_2010) nombre(b2_menores)
* R-B2. Pensiones a menores (6-17) como exposicion -0,18 (0,45).
modelo d_formal, trat(d_pnc) cand(`c_dsp') w(pob_2010) nombre(b3_difsp)
* R-B3. Dificultades sin pension entre los candidatos -0,54 (< 0,001).
fijos d_formal d_pnc nbi01 edu01 agro01 pub01 rural01 formal_2010 ocup_2010 informal_2010, w(pob_2010)
* R-B4. Controles fijos (2001 y niveles de empleo de 2010) -0,76 (< 0,001).
modelo d_formal, trat(d_pnc) cand($CAND) w(pob_2010) nombre(b5_sinocup)
* R-B5. Sin el empleo total ni el no registrado de 2010 entre los
*       candidatos, -1,42 (0,002): mas de un empleo por pensionado.

* Captura censal: participacion de cada provincia en las PNC del censo /
* participacion en las PNC de la ejecucion presupuestaria, 2022 frente a 2010
preserve
import delimited "$datos/captura_censal_provincias.csv", clear
rename p prov
tempfile cap
save `cap'
restore
merge m:1 prov using `cap', keep(master match) nogenerate
summarize cambio_captura
modelo d_formal, trat(d_pnc) cand($CANDE) w(pob_2010) si(inrange(cambio_captura, 0.85, 1.15)) nombre(b6_captura)
* R-B6. Por provincia, cociente con media 1,04 y desvio 0,19; sin las
*       provincias donde cambio mas de 15%, -0,59 (0,002), 14 jurisdicciones.

* ==============================================================================
* C. MECANISMOS: efecto ingreso
* ==============================================================================
* C1. Por departamento. Peso de la pension = -log(salario registrado local /
* mediana nacional), en desvios estandar, con tres medidas: observado 2014,
* retropolado a 2008 y composicion sectorial 2001 x salarios 2008.
preserve
import delimited "$datos/salarios/salario_relativo_dpto_2007_2023.csv", clear
keep dpto w_rel_2008 w_rel_2014_obs
tempfile sal
save `sal'
import delimited "$datos/salarios/indice_salario_composicion2001.csv", clear
merge 1:1 dpto using `sal', nogenerate
save `sal', replace
restore
merge 1:1 dpto using `sal', keep(master match) nogenerate
* pesos estandarizados (tambien se usan con los microdatos)
local i = 0
foreach v in w_rel_2014_obs w_rel_2008 w_comp01 {
    local ++i
    local nom : word `i' of obs14 ret08 c01
    gen z_`nom' = -ln(`v')
    quietly summarize z_`nom'
    replace z_`nom' = (z_`nom' - r(mean)) / r(sd)
}
preserve
keep dpto z_obs14 z_ret08 z_c01 z_nbi01
tempfile pesos
save `pesos'
restore

global CT "agro01 disc_2010 sq_disc_2010 sq_edu01 nbi01 pnc_2010 sq_pnc_2010 formal_2010 ocup_2010"
gen pnc_x_nbi = d_pnc * z_nbi01
foreach z in obs14 ret08 c01 {
    gen pnc_x_`z' = d_pnc * z_`z'
    foreach y in ocup informal {
        gen pre_x_`z'_`y' = pre_`y' * z_`z'
        display as text _n "{hline 78}" _n "Peso `z', d_`y': sin tendencia previa / con tendencia previa / con tendencia e interaccion NBI"
        fijos d_`y' pnc_x_`z' d_pnc z_`z' $CT, w(pob_2010)
        fijos d_`y' pnc_x_`z' d_pnc z_`z' pre_`y' pre_x_`z'_`y' $CT, w(pob_2010)
        fijos d_`y' pnc_x_`z' pnc_x_nbi d_pnc z_`z' pre_`y' pre_x_`z'_`y' $CT, w(pob_2010)
    }
}
* R-C1. Salario 2008: empleo total -0,16 (0,022) sin tendencia previa, -0,07
*       (0,18) con ella. No registrado, con tendencia: -0,26 (0,007); con la
*       interaccion con el NBI, -0,13 (0,050). Con las otras medidas, igual.

* C2. Microdatos del censo 2010 (celdas: departamento x pension propia x otra
* PNC en el hogar x dificultad x sexo x edad x educacion x tamanio del hogar;
* w = personas expandidas). Modelo lineal ponderado con efectos fijos de
* departamento; errores por provincia y wild bootstrap.
import delimited "$datos/censo/censo2010_hogar_pnc_celdas.csv", clear
keep if w > 0
gen prov = floor(dpto / 1000)
gen dpto_m = cond(prov == 2, 2000, dpto)
foreach v in ocup reg inf {
    gen t_`v' = 100 * `v' / w
}
replace edu_g = 9 if edu_g == -1          // educacion sin dato
rename dpto dpto_c
rename dpto_m dpto
merge m:1 dpto using `pesos', keep(master match) nogenerate
rename dpto dpto_m
rename dpto_c dpto

* Opcion 2 (tabla 6): personas de 18 a 64 con dificultad, pensionados PNC frente
* a quienes no cobran ninguna pension
preserve
keep if dif == 1
foreach y in ocup reg inf {
    display as text _n "{hline 78}" _n "Pensionados vs. con dificultad sin pension: t_`y'"
    areg t_`y' pnc_propio mujer i.edad_g i.edu_g i.tam_g [aw = w], absorb(dpto) vce(cluster prov)
    boottest pnc_propio, $B
    foreach z in ret08 c01 obs14 {
        capture drop inter inter_nbi
        gen inter = pnc_propio * z_`z'
        gen inter_nbi = pnc_propio * z_nbi01
        areg t_`y' inter pnc_propio mujer i.edad_g i.edu_g i.tam_g [aw = w], absorb(dpto) vce(cluster prov)
        boottest inter, $B
        areg t_`y' inter inter_nbi pnc_propio mujer i.edad_g i.edu_g i.tam_g [aw = w], absorb(dpto) vce(cluster prov)
        boottest inter, $B
    }
}
restore
* R-C2. Brecha media trabaja -29,5, registrado -19,7, no registrado
*       -9,8. Gradiente del no registrado por desvio del peso: salario 2008
*       -1,7 (0,007), con NBI -1,1 (0,038); composicion 2001 -1,7 (0,003), con
*       NBI -1,5 (0,003); salario 2014 -1,8 (0,005), con NBI -1,2 (0,040).

* Opcion 1: adultos de 18 a 64 sin pension, segun haya otro miembro con PNC
preserve
keep if pnc_propio == 0
foreach y in ocup reg inf {
    display as text _n "{hline 78}" _n "Adultos sin pension con otro pensionado en el hogar: t_`y'"
    areg t_`y' otro_pnc mujer dif i.edad_g i.edu_g i.tam_g [aw = w], absorb(dpto) vce(cluster prov)
    boottest otro_pnc, $B
    foreach z in ret08 c01 obs14 {
        capture drop inter inter_nbi
        gen inter = otro_pnc * z_`z'
        gen inter_nbi = otro_pnc * z_nbi01
        areg t_`y' inter otro_pnc mujer dif i.edad_g i.edu_g i.tam_g [aw = w], absorb(dpto) vce(cluster prov)
        boottest inter, $B
        areg t_`y' inter inter_nbi otro_pnc mujer dif i.edad_g i.edu_g i.tam_g [aw = w], absorb(dpto) vce(cluster prov)
        boottest inter, $B
    }
}
restore
* R-C3. Trabaja -0,95 (0,002), registrado -5,1, no registrado +4,1
*       (ambos < 0,001); sin gradiente por salario que resista el NBI.

* ==============================================================================
* D. VOTO A GOBERNADOR: una regresion por provincia y eleccion
* ==============================================================================
import delimited "$datos/gobernadores_candidato.csv", clear
keep prov a0 a1 repite
tempfile cand
save `cand'
use "$datos/panel_gobernador.dta", clear
merge m:1 prov a0 a1 using `cand', keep(master match) nogenerate
foreach v in nbi01 edu01 agro01 pub01 rural01 formal_2001 formal_2010 disc_2010 log_pob base {
    gen sq_`v' = `v'^2
}
global CG "nbi01 sq_nbi01 edu01 sq_edu01 agro01 sq_agro01 pub01 sq_pub01 rural01 sq_rural01 formal_2001 sq_formal_2001 formal_2010 sq_formal_2010 disc_2010 sq_disc_2010 log_pob sq_log_pob base sq_base"
tempfile res
postfile ph int(prov a1 fpv rep mod) double(b se) using `res', replace
levelsof grupo, local(grupos)
foreach g of local grupos {
    foreach s in a0 fpv prov a1 repite {
        quietly summarize `s' if grupo == `g'
        local `s' = r(mean)
    }
    if missing(`repite') local repite = -1
    * Modelo simple: crecimiento y voto inicial, errores HC3
    quietly regress y crec base [aw = w] if grupo == `g', vce(hc3)
    post ph (`prov') (`a1') (`fpv') (`repite') (1) (_b[crec]) (_se[crec])
    * Controles elegidos (desde 2011, tambien el stock de PNC)
    if `a0' >= 2011 {
        modelo y, trat(crec) otros(stock) cand($CG) w(w) si(grupo == `g') nofe nombre(gob_`g')
    }
    else {
        modelo y, trat(crec) cand($CG) w(w) si(grupo == `g') nofe nombre(gob_`g')
    }
    post ph (`prov') (`a1') (`fpv') (`repite') (2) (r(b)) (r(se))
}
postclose ph
use `res', clear
foreach m in 1 2 {
    display as text _n "{hline 78}" _n "Meta-analisis, modelo `m' (1 = simple, 2 = controles elegidos)"
    display "Gobernador PJ-FpV:"
    meta if mod == `m' & fpv == 1
    display "PJ-FpV sin Buenos Aires:"
    meta if mod == `m' & fpv == 1 & prov != 6
    display "Sin gobernador PJ-FpV:"
    meta if mod == `m' & fpv == 0
    display "PJ-FpV, se presenta el gobernador en ejercicio:"
    meta if mod == `m' & fpv == 1 & rep == 1
    scalar m1 = r(m)
    scalar s1 = r(se)
    display "PJ-FpV, cambia el candidato:"
    meta if mod == `m' & fpv == 1 & rep == 0
    display "Diferencia repite - cambia: " %6.3f m1 - r(m) "  p = " %6.3f 2*normal(-abs((m1 - r(m))/sqrt(s1^2 + r(se)^2)))
}
* R-D. Simple: PJ-FpV 3,18 (< 0,001), 16 de 16 positivas; sin Buenos Aires
*      3,24; sin PJ-FpV 0,81 (0,29); repite 1,99 (0,037); cambia 4,22 (0,002);
*      diferencia p = 0,18. Controles elegidos: 0,93 (0,14), 12 de 16; sin
*      Buenos Aires 1,00 (0,14); sin PJ-FpV -0,98 (0,19); repite 0,47 (0,72);
*      cambia 1,07 (0,13); diferencia p = 0,69.

log close

* ==============================================================================
* graficos.do - Figuras del informe "PNC, discapacidad, empleo registrado y voto"
* Correr despues de pnc_empleo_voto.do: usa la base y las estimaciones que
* quedan en memoria. Las figuras se guardan en figuras/.
* ==============================================================================
set scheme s1color

* ------------------------------------------------------------------------------
* Figura 1. PNC por provincia en los censos 2010 y 2022
* ------------------------------------------------------------------------------
preserve
foreach a in 2010 2022 {
    use "$datos/censo`a'_dpto_aglo.dta", clear
    keep if dpto > 0
    gen prov = floor(dpto/1000)
    replace pnc_inv18_59 = pnc_inv18_59 - pnc_inv_formal   // sin los que declaran empleo registrado
    collapse (sum) pnc_inv18_59 pob18_59, by(prov)
    gen pnc_`a' = 100 * pnc_inv18_59 / pob18_59
    keep prov pnc_`a'
    tempfile p`a'
    save `p`a''
}
use `p2010', clear
merge 1:1 prov using `p2022', nogen
label define provl 2 "CABA" 6 "Buenos Aires" 10 "Catamarca" 14 "Córdoba" 18 "Corrientes" ///
    22 "Chaco" 26 "Chubut" 30 "Entre Ríos" 34 "Formosa" 38 "Jujuy" 42 "La Pampa" 46 "La Rioja" ///
    50 "Mendoza" 54 "Misiones" 58 "Neuquén" 62 "Río Negro" 66 "Salta" 70 "San Juan" 74 "San Luis" ///
    78 "Santa Cruz" 82 "Santa Fe" 86 "Sgo. del Estero" 90 "Tucumán" 94 "T. del Fuego"
label values prov provl
graph hbar pnc_2010 pnc_2022, over(prov, sort(pnc_2022) descending label(labsize(small))) ///
    bar(1, color(eltblue)) bar(2, color(navy)) ///
    legend(label(1 "Censo 2010") label(2 "Censo 2022") rows(1)) ///
    ytitle("Personas de 18 a 59 años que cobran solo una PNC (%)")
graph export "$raiz/figuras/fig1_pnc_provincias.png", replace width(2000)
restore

* ------------------------------------------------------------------------------
* Figura 2. Pensionados 2022 frente a personas con discapacidad 2010, por
* departamento y nivel de pobreza (terciles de NBI 2001)
* ------------------------------------------------------------------------------
preserve
xtile tnbi_g = nbi01, nq(3)
quietly summarize disc_2010
local m = ceil(max(r(max), 25))
twoway (scatter pnc_2022 disc_2010 if tnbi_g == 1, mcolor(eltblue) msize(small)) ///
       (scatter pnc_2022 disc_2010 if tnbi_g == 2, mcolor(ebblue) msize(small)) ///
       (scatter pnc_2022 disc_2010 if tnbi_g == 3, mcolor(maroon) msize(small)) ///
       (function y = x, range(0 `m') lcolor(gs6) lpattern(dash)), ///
    xtitle("Personas de 18 a 59 años con alguna dificultad, censo 2010 (%)") ///
    ytitle("Personas de 18 a 59 años que cobran solo una PNC, 2022 (%)") ///
    legend(order(1 "Pobreza baja" 2 "Pobreza media" 3 "Pobreza alta" ///
        4 "Tantos pensionados como personas con alguna dificultad") rows(2) size(small))
graph export "$raiz/figuras/fig2_pnc_discapacidad.png", replace width(2000)
restore

* ------------------------------------------------------------------------------
* Figuras 3 y 4. Diagrama de dispersion por grupos (20 grupos) de los residuos:
* lo que queda de cada variable despues de sacar los efectos fijos de provincia
* y los controles. La recta tiene la pendiente de la regresion principal.
* ------------------------------------------------------------------------------
capture program drop binres
program define binres
    * sintaxis: binres y "controles" peso "titulo y" archivo
    args y ctrl w ytit archivo
    preserve
    quietly reg `y' d_pnc `ctrl' i.prov [aw = `w'], vce(cluster prov)
    local b = _b[d_pnc]
    local bs : display %4.2f `b'
    keep if e(sample)
    quietly reg `y' `ctrl' i.prov [aw = `w']
    predict ry, resid
    quietly reg d_pnc `ctrl' i.prov [aw = `w']
    predict rx, resid
    xtile bin = rx [aw = `w'], nq(20)
    collapse (mean) rx ry [aw = `w'], by(bin)
    quietly summarize ry
    local ymax = r(max)
    quietly summarize rx
    local xmin = r(min)
    twoway (scatter ry rx, mcolor(navy)) ///
           (function y = `b' * x, range(rx) lcolor(maroon) lwidth(medthick)), ///
        xtitle("Cambio de PNC 2010-2022 (residuo, pp)") ytitle("`ytit'") ///
        yline(0, lcolor(gs10)) xline(0, lcolor(gs10)) legend(off) ///
        text(`ymax' `xmin' "Pendiente = `bs'", place(e) color(maroon))
    graph export "`archivo'", replace width(2000)
    restore
end

binres d_formal "formal_2010 $C01" pob_2010 ///
    "Cambio del empleo registrado 2010-2022 (residuo, pp)" "$raiz/figuras/fig3_empleo.png"
binres dd_2009_2013 "dip_k_2009 pnc_2010 formal_2010 $C01" positivos_2011 ///
    "Cambio del voto al FdT a diputados 2009-2013 (residuo, pp)" "$raiz/figuras/fig4_voto.png"

* ------------------------------------------------------------------------------
* Figura 5. Coeficientes de PNC con intervalo de confianza del 95%
* ------------------------------------------------------------------------------
preserve
tempname h
tempfile coefs
postfile `h' panel orden b lo hi using `coefs'
local i = 0
foreach m in lab_placebo lab lab_pre pres_2003_2007 pres_2007_2011 pres_2011_2015 pres_2015_2019 ///
    pres_2019_2023 dip_2005_2009 dip_2009_2013 dip_2013_2017 dip_2017_2021 {
    local ++i
    if `i' <= 3      local panel = 1
    else if `i' <= 8 local panel = 2
    else             local panel = 3
    local orden = cond(`panel' == 1, `i', cond(`panel' == 2, `i' - 3, `i' - 8))
    estimates restore `m'
    local t = invttail(e(df_r), 0.025)
    post `h' (`panel') (`orden') (_b[d_pnc]) (_b[d_pnc] - `t'*_se[d_pnc]) (_b[d_pnc] + `t'*_se[d_pnc])
}
postclose `h'
use `coefs', clear
twoway (rcap lo hi orden, lcolor(navy)) (scatter b orden, mcolor(navy)) if panel == 1, ///
    yline(0, lcolor(gs8)) legend(off) title("A. Empleo registrado", size(medium) position(11)) ///
    xlabel(1 "Placebo 2001-10" 2 "2010-22" 3 "Con tend. previa", labsize(small)) xscale(range(0.5 3.5)) ///
    xtitle("") ytitle("Coeficiente de PNC e IC 95%") name(gA, replace)
twoway (rcap lo hi orden, lcolor(maroon)) (scatter b orden, mcolor(maroon)) if panel == 2, ///
    yline(0, lcolor(gs8)) legend(off) title("B. FdT: presidente", size(medium) position(11)) ///
    xlabel(1 "2003-07" 2 "2007-11" 3 "2011-15" 4 "2015-19" 5 "2019-23", labsize(small)) xscale(range(0.5 5.5)) ///
    xtitle("") ytitle("") name(gB, replace)
twoway (rcap lo hi orden, lcolor(dkgreen)) (scatter b orden, mcolor(dkgreen)) if panel == 3, ///
    yline(0, lcolor(gs8)) legend(off) title("C. FdT: diputados", size(medium) position(11)) ///
    xlabel(1 "2005-09" 2 "2009-13" 3 "2013-17" 4 "2017-21", labsize(small)) xscale(range(0.5 4.5)) ///
    xtitle("") ytitle("") name(gC, replace)
graph combine gA gB gC, rows(1) xsize(10) ysize(4)
graph export "$raiz/figuras/fig5_coeficientes.png", replace width(2800)
restore

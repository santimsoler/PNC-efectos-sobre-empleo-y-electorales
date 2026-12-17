"""Cambio de la pregunta de pensiones en el censo 2022: ¿cambió la captura de las PNC de manera distinta entre provincias,
y depende de eso el resultado del empleo? Captura = participación de la provincia en las PNC del censo / participación en
las PNC por invalidez de la ejecución presupuestaria. Se compara 2022 con 2010 y se reestima la especificación principal
(src/83) sin las provincias donde la captura cambió más de 15%."""
import numpy as np, pandas as pd
s = pd.read_csv("data/pnc_invalidez_provincias_anual.csv")
cap = {}
for a in (2010, 2022):
    c = pd.read_stata(f"data/censo{a}_dpto_aglo.dta"); c = c[c.dpto > 0]; c["p"] = c.dpto.astype(int) // 1000
    g = c.groupby("p").pnc_inv18_59.sum(); cap[a] = (g / g.sum()) / s[s.anio == a].set_index("prov_id").share_invalidez
d = (cap[2022] / cap[2010]).dropna().rename("cambio_captura")
d.to_csv("data/captura_censal_provincias.csv")
src = open("src/83_empleo_candidatos_ampliados.py").read(); src = src[:src.index("\nR = []")]
ns = {}; exec(src, ns); B, ols, seleccion, BASE = ns["B"], ns["ols"], ns["seleccion"], ns["BASE"]
B["p"] = B.dpto.astype(int) // 1000
R = []
for nom, filt in [("todas", lambda x: x), ("captura estable (0,85-1,15)", lambda x: x[x.p.map(d).between(0.85, 1.15)])]:
    dd = filt(B.dropna(subset=["d_formal", "d_pnc", "pob_2010"] + BASE).copy())
    dd, sel = seleccion(dd, "d_formal", ["d_pnc"], BASE, "pob_2010")
    r = ols(dd, "d_formal", ["d_pnc"] + sel, fe="prov", w="pob_2010")
    R.append(dict(muestra=nom, provincias=dd.prov.nunique(), **r)); print(nom, dd.prov.nunique(), round(r["b"], 3), round(r["p_wild"], 3), r["n"])
pd.DataFrame(R).to_csv("data/resultados_captura_censal.csv", index=False)
print(d.describe().round(2))

"""Heterogeneidad por alineamiento del gobernador con el gobierno nacional (FpV), períodos de la expansión.

data/gobernadores_alineamiento.csv: 1 si el gobernador que gobernó la mayor parte del período estaba alineado
con el FpV (codificación propia, con notas; los casos dudosos están marcados).
Con efectos fijos de provincia, un indicador provincial no se puede estimar en sí mismo: lo que se estima es
la interacción del cambio de PNC con el alineamiento.
"""
import numpy as np, pandas as pd
src = open("src/56_gobernador_pnc.py").read().split("G = pd.read_csv")[0]
ns = {}; exec(src, ns); ols, C01 = ns["ols"], ns["C01"]

AL = pd.read_csv("data/gobernadores_alineamiento.csv")
PA = pd.read_csv("data/pnc_departamento_anual.csv").pivot(index="dpto", columns="anio", values="pnc")
B = pd.read_stata("data/base_analisis.dta"); B["prov"] = B.dpto.astype(int) // 1000
filas = []
for tipo, pares in [("presidente", [(2003, 2007), (2007, 2011), (2011, 2015)]),
                    ("diputados", [(2005, 2009), (2009, 2013)])]:
    for a0, a1 in pares:
        v = "voto_k_" if tipo == "presidente" else "dip_k_"
        d = B.assign(dp=B.dpto.map(PA[a1] - PA[a0]), dv=B[f"{v}{a1}"] - B[f"{v}{a0}"], v0=B[f"{v}{a0}"],
                     w=B["positivos_2011"], tipo=tipo, par=f"{tipo}_{a0}_{a1}")
        d = d.merge(AL[["prov", f"p{a0}_{a1}"]].rename(columns={f"p{a0}_{a1}": "al"}), on="prov")
        filas.append(d)
P = pd.concat(filas)
P["dp_al"] = P.dp * P.al
P["prov_par"] = P.prov.astype(str) + "_" + P.par
R = []
for nom, s in [("diputados 2009-2013", P[P.par == "diputados_2009_2013"]),
               ("presidente 2011-2015", P[P.par == "presidente_2011_2015"]),
               ("todos los pares 2003-2015", P)]:
    fe = "prov" if s.par.nunique() == 1 else "prov_par"
    xs = ["dp", "v0", "formal_2001"] + C01
    r_no = ols(s[s.al == 0], "dv", xs, fe=fe, w="w")
    r_si = ols(s[s.al == 1], "dv", xs, fe=fe, w="w")
    r_int = ols(s, "dv", ["dp_al", "dp", "v0", "formal_2001"] + C01, fe=fe, w="w")
    for k, r in [("no alineadas: dp", r_no), ("alineadas: dp", r_si), ("diferencia (dp x alineada)", r_int)]:
        R.append(dict(muestra=nom, coef=k, **r))
R = pd.DataFrame(R)
R.to_csv("data/resultados_alineamiento.csv", index=False)
print(R[["muestra", "coef", "b", "se", "p", "p_wild", "n", "G"]].round(3).to_string(index=False))

"""Voto y expansión de PNC del mismo período, por departamento.

Para cada par de elecciones (a0, a1) el regresor es el cambio de PNC del departamento entre a0 y a1
(data/pnc_departamento_anual.csv, src/57), no el cambio 2010-2022.
  Nacionales: presidente 2003-2023 y diputados 2005-2021 (efectos fijos de provincia).
  Provinciales: gobernador, lista alineada con el FpV/FdT (efectos fijos provincia x par).
Controles: voto inicial y controles de 2001 (nbi, educación, agro, empleo público, rural) y empleo registrado
de 2001. No se controla por el nivel de PNC de 2010: antes de 2010 el cambio aproximado de cada departamento es
proporcional a ese nivel dentro de su provincia.
Ponderado por votos positivos de 2011 (nacionales, como en el análisis principal) y de la elección final (gobernador); errores por provincia; wild cluster bootstrap (Webb).
"""
import numpy as np, pandas as pd, importlib.util
spec = importlib.util.spec_from_file_location("g", "src/56_gobernador_pnc.py")
src = open("src/56_gobernador_pnc.py").read().split("G = pd.read_csv")[0]
ns = {}; exec(src, ns); ols, C01 = ns["ols"], ns["C01"]

PA = pd.read_csv("data/pnc_departamento_anual.csv").pivot(index="dpto", columns="anio", values="pnc")
B = pd.read_stata("data/base_analisis.dta")
B["prov"] = B.dpto.astype(int) // 1000
def dp(a0, a1):
    return (PA[a1] - PA[a0]).rename("dp")

R = []
def corre(df, nombre, a0, a1, fe):
    r = ols(df, "dv", ["dp", "v0", "formal_2001"] + C01, fe=fe, w="w")
    R.append(dict(eleccion=nombre, periodo=f"{a0}-{a1}", **r))

for a0, a1 in [(2003, 2007), (2007, 2011), (2011, 2015), (2015, 2019), (2019, 2023)]:
    d = B.merge(dp(a0, a1), left_on="dpto", right_index=True)
    d = d.assign(dv=d[f"voto_k_{a1}"] - d[f"voto_k_{a0}"], v0=d[f"voto_k_{a0}"], w=d["positivos_2011"])
    corre(d, "presidente", a0, a1, "prov")
for a0, a1 in [(2005, 2009), (2009, 2013), (2013, 2017), (2017, 2021)]:
    d = B.merge(dp(a0, a1), left_on="dpto", right_index=True)
    d = d.assign(dv=d[f"dip_k_{a1}"] - d[f"dip_k_{a0}"], v0=d[f"dip_k_{a0}"], w=d["positivos_2011"])
    corre(d, "diputados", a0, a1, "prov")

G = pd.read_csv("data/elecciones_provinciales/panel_gobernador_pnc.csv")
G = G.merge(B[["dpto", "formal_2001"]], on="dpto")
G["dp"] = [PA.loc[d, a1] - PA.loc[d, a0] if d in PA.index else np.nan for d, a0, a1 in zip(G.dpto, G.a0, G.a1)]
G = G.rename(columns={"gob_al0": "v0", "gob_pos": "w"})
for et, s in G.groupby("etapa"):
    r = ols(s, "dv", ["dp", "v0", "formal_2001"] + C01, fe="par", w="w")
    R.append(dict(eleccion="gobernador", periodo=et, **r))
s = G[G.etapa.str.startswith("expansión") & (G.prov != 6)]
R.append(dict(eleccion="gobernador", periodo="expansión sin Buenos Aires",
              **ols(s, "dv", ["dp", "v0", "formal_2001"] + C01, fe="par", w="w")))
s = G[G.etapa.str.startswith("expansión") & (G.prov != 18)]
R.append(dict(eleccion="gobernador", periodo="expansión sin Corrientes",
              **ols(s, "dv", ["dp", "v0", "formal_2001"] + C01, fe="par", w="w")))

R = pd.DataFrame(R)
R.to_csv("data/elecciones_provinciales/resultados_voto_expansion_periodo.csv", index=False)
print(R[["eleccion", "periodo", "b", "se", "p", "p_wild", "n", "G"]].round(3).to_string(index=False))

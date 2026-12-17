"""Versión sin ancla de 2014: índice de salario por composición sectorial (censo 2010) × salario provincial por letra
de 2008 (CEP XXI), sin prima local. No usa ningún dato posterior a 2010. Se compara con el salario observado de 2014
y se repite la prueba del efecto ingreso."""
import numpy as np, pandas as pd
from scipy.stats import spearmanr
r76 = open("src/76_salario_retropolado.py").read(); r76 = r76[:r76.index("W = pd.read_csv")]
ns0 = {}; exec(r76, ns0); I = ns0["I"]
src = open("src/73_empleo_total.py").read(); src = src[:src.index("\nR = []")]
ns = {}; exec(src, ns); B, ols = ns["B"], ns["ols"]
comp = (I[2008] / I[2008].median()).rename("w_comp08")
W = pd.read_csv("data/salarios/salario_mediano_dpto_anual.csv").set_index("dpto")
k = comp.index.intersection(W.index)
print("Spearman índice de composición 2008 vs salario observado 2014:", round(spearmanr(comp[k], W.loc[k, "w_rel_2014"], nan_policy="omit")[0], 2),
      "| corr log:", round(np.corrcoef(np.log(comp[k]), np.log(W.loc[k, "w_rel_2014"]))[0, 1], 2))
B["dpto"] = B.dpto.astype(int); B = B.merge(comp.reset_index().rename(columns={"index": "dpto"}), on="dpto", how="left")
B["peso"] = -np.log(B.w_comp08)
for c in ["edu01", "disc_2010", "pnc_2010"]: B[c + "^2"] = B[c] ** 2
CT = ["agro01", "disc_2010", "disc_2010^2", "edu01^2", "nbi01", "pnc_2010", "pnc_2010^2", "formal_2010", "ocup_2010"]
CP = ["agro01", "edu01^2", "nbi01", "formal_2001", "ocup_2001"]
B["zp"] = (B.peso - B.peso.mean()) / B.peso.std(); B["pnc_x_peso"] = B.d_pnc * B.zp
B["zn"] = (B.nbi01 - B.nbi01.mean()) / B.nbi01.std(); B["pnc_x_nbi"] = B.d_pnc * B.zn
R = []
for per, ys, ctrl in [("2010-2022", ["d_ocup", "d_formal", "d_informal"], CT),
                      ("placebo 2001-2010", ["pre_ocup", "pre_formal", "pre_informal"], CP)]:
    for y in ys:
        d = B.dropna(subset=[y, "d_pnc", "zp"] + ctrl)
        a = ols(d, y, ["pnc_x_peso", "d_pnc", "zp"] + ctrl, fe="prov", w="pob_2010")
        c = ols(d, y, ["pnc_x_peso", "pnc_x_nbi", "d_pnc", "zp"] + ctrl, fe="prov", w="pob_2010")
        R.append(dict(periodo=per, y=y, interaccion=a["b"], p_wild=a["p_wild"], interaccion_conNBI=c["b"], p_wild_conNBI=c["p_wild"]))
        print(f"  {per:18s} {y:13s} interacción {a['b']:+.3f} ({a['p_wild']:.3f}) | con interacción NBI {c['b']:+.3f} ({c['p_wild']:.3f})")
pd.DataFrame(R).to_csv("data/resultados_desincentivo_salario_composicion.csv", index=False)

"""Índice de salario estrictamente previo: estructura sectorial del censo 2001 (asalariados de 18-64, cp7 1-2) ×
salario provincial por letra de 2008 (CEP XXI, primer año disponible). Sin ningún dato del período de la expansión
salvo los salarios provinciales de 2008. Las letras del censo 2001 (CIIU rev. 3) se pasan a las de la serie (CLAE,
basada en CIIU rev. 4); cuando una letra vieja reparte en varias nuevas se usa el promedio de sus salarios.
Se excluyen administración pública, hogares, organismos extraterritoriales y sin especificar (no están en la serie
privada). Luego se repite la prueba del efecto ingreso."""
import numpy as np, pandas as pd
from scipy.stats import spearmanr
r76 = open("src/76_salario_retropolado.py").read(); r76 = r76[:r76.index("C = pd.read_csv")]
ns0 = {}; exec(r76, ns0); S = ns0["S"]
MAP = {1: ["A"], 2: ["A"], 3: ["B"], 4: ["C"], 5: ["D", "E"], 6: ["F"], 7: ["G"], 8: ["I"], 9: ["H", "J"], 10: ["K"],
       11: ["L", "M", "N"], 13: ["P"], 14: ["Q"], 15: ["R", "S"]}          # 12 (adm. pública), 16, 17, 18: fuera
C = pd.read_csv("data/censo/censo2001_rama_dpto.csv")
C = C[C.cp7.isin([1, 2]) & C.rama.isin(MAP)]
C["dpto"] = np.where(C.dpto // 1000 == 2, 2000, C.dpto)
theta = C.pivot_table(index="dpto", columns="rama", values="ocup", aggfunc="sum", fill_value=0)
theta = theta.div(theta.sum(axis=1), axis=0)
def indice(anio):
    out = {}
    for d in theta.index:
        p = d // 1000
        if (p, anio) not in S.index: continue
        w = S.loc[(p, anio)]
        out[d] = sum(theta.loc[d, r] * w[MAP[r]].mean() for r in theta.columns)
    return pd.Series(out)
I08 = indice(2008); comp01 = (I08 / I08.median()).rename("w_comp01")
W = pd.read_csv("data/salarios/salario_mediano_dpto_anual.csv").set_index("dpto")
k = comp01.index.intersection(W.index)
print("departamentos con índice 2001:", len(comp01), "| Spearman con salario observado 2014:",
      round(spearmanr(comp01[k], W.loc[k, "w_rel_2014"], nan_policy="omit")[0], 2))
comp01.reset_index().rename(columns={"index": "dpto"}).to_csv("data/salarios/indice_salario_composicion2001.csv", index=False)

src = open("src/73_empleo_total.py").read(); src = src[:src.index("\nR = []")]
ns = {}; exec(src, ns); B, ols = ns["B"], ns["ols"]
B["dpto"] = B.dpto.astype(int); B = B.merge(comp01.reset_index().rename(columns={"index": "dpto"}), on="dpto", how="left")
print("departamentos de la base sin índice:", B.w_comp01.isna().sum())
for c in ["edu01", "disc_2010", "pnc_2010"]: B[c + "^2"] = B[c] ** 2
CT = ["agro01", "disc_2010", "disc_2010^2", "edu01^2", "nbi01", "pnc_2010", "pnc_2010^2", "formal_2010", "ocup_2010"]
CP = ["agro01", "edu01^2", "nbi01", "formal_2001", "ocup_2001"]
B["zp"] = -np.log(B.w_comp01); B["zp"] = (B.zp - B.zp.mean()) / B.zp.std(); B["pnc_x_peso"] = B.d_pnc * B.zp
B["zn"] = (B.nbi01 - B.nbi01.mean()) / B.nbi01.std(); B["pnc_x_nbi"] = B.d_pnc * B.zn
R = []
for per, ys, ctrl in [("2010-2022", ["d_ocup", "d_formal", "d_informal"], CT),
                      ("placebo 2001-2010", ["pre_ocup", "pre_formal", "pre_informal"], CP)]:
    for y in ys:
        d = B.dropna(subset=[y, "d_pnc", "zp"] + ctrl)
        a = ols(d, y, ["pnc_x_peso", "d_pnc", "zp"] + ctrl, fe="prov", w="pob_2010")
        c = ols(d, y, ["pnc_x_peso", "pnc_x_nbi", "d_pnc", "zp"] + ctrl, fe="prov", w="pob_2010")
        R.append(dict(periodo=per, y=y, interaccion=a["b"], p_wild=a["p_wild"], interaccion_conNBI=c["b"], p_wild_conNBI=c["p_wild"], n=a["n"]))
        print(f"  {per:18s} {y:13s} interacción {a['b']:+.3f} ({a['p_wild']:.3f}) | con interacción NBI {c['b']:+.3f} ({c['p_wild']:.3f})  n={a['n']}")
pd.DataFrame(R).to_csv("data/resultados_desincentivo_salario_composicion2001.csv", index=False)

"""¿El efecto ingreso es reversión a la media? Se repite la interacción ΔPNC × peso de la pensión controlando por la
tendencia previa del mismo resultado (2001-2010) y por su interacción con el peso, con las cuatro medidas de salario."""
import numpy as np, pandas as pd
src = open("src/73_empleo_total.py").read(); src = src[:src.index("\nR = []")]
ns = {}; exec(src, ns); B, ols = ns["B"], ns["ols"]
B["dpto"] = B.dpto.astype(int)
W = pd.read_csv("data/salarios/salario_relativo_dpto_2007_2023.csv")
c01 = pd.read_csv("data/salarios/indice_salario_composicion2001.csv")
r76 = open("src/76_salario_retropolado.py").read(); r76 = r76[:r76.index("W = pd.read_csv")]
n0 = {}; exec(r76, n0); I = n0["I"]
c10 = (I[2008] / I[2008].median()).rename("w_comp10").reset_index().rename(columns={"index": "dpto"})
B = B.merge(W[["dpto", "w_rel_2014_obs", "w_rel_2008"]], on="dpto", how="left").merge(c01, on="dpto", how="left").merge(c10, on="dpto", how="left")
for c in ["edu01", "disc_2010", "pnc_2010"]: B[c + "^2"] = B[c] ** 2
CT = ["agro01", "disc_2010", "disc_2010^2", "edu01^2", "nbi01", "pnc_2010", "pnc_2010^2", "formal_2010", "ocup_2010"]
B["zn"] = (B.nbi01 - B.nbi01.mean()) / B.nbi01.std(); B["pnc_x_nbi"] = B.d_pnc * B.zn
R = []
for nom, v in [("observado 2014", "w_rel_2014_obs"), ("retropolado 2008", "w_rel_2008"),
               ("composición 2010 × salarios 2008", "w_comp10"), ("composición 2001 × salarios 2008", "w_comp01")]:
    B["zp"] = -np.log(B[v]); B["zp"] = (B.zp - B.zp.mean()) / B.zp.std(); B["pnc_x_peso"] = B.d_pnc * B.zp
    for y, pre in [("d_ocup", "pre_ocup"), ("d_informal", "pre_informal"), ("d_formal", "pre_formal")]:
        B["pre_x_peso"] = B[pre] * B.zp
        d = B.dropna(subset=[y, "d_pnc", "zp", pre] + CT)
        for tend, xs in [("no", []), ("sí", [pre, "pre_x_peso"])]:
            a = ols(d, y, ["pnc_x_peso", "d_pnc", "zp"] + xs + CT, fe="prov", w="pob_2010")
            c = ols(d, y, ["pnc_x_peso", "pnc_x_nbi", "d_pnc", "zp"] + xs + CT, fe="prov", w="pob_2010")
            R.append(dict(salario=nom, y=y, tendencia_previa=tend, b=a["b"], p_wild=a["p_wild"], b_conNBI=c["b"], p_wild_conNBI=c["p_wild"]))
            print(f"{nom:34s} {y:11s} tendencia previa: {tend:2s} interacción {a['b']:+.3f} ({a['p_wild']:.3f}) | con NBI {c['b']:+.3f} ({c['p_wild']:.3f})")
pd.DataFrame(R).to_csv("data/resultados_desincentivo_reversion.csv", index=False)

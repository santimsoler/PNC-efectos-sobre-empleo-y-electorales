"""Fuera del TP: efecto ingreso aproximado por el peso de la pensión respecto del salario local.
La PNC es igual en todo el país en cada mes (70% del haber mínimo), así que entre departamentos su peso relativo
depende solo del salario local: peso = -log(salario mediano registrado del departamento / mediana nacional del mes).
Salario: CEP XXI (SIPA), mediana de asalariados registrados por departamento de residencia, promedio 2014 (primer
año disponible) y, como alternativa, promedio 2014-2016. Bajo efecto ingreso, el empleo total cae más donde la
pensión pesa más (interacción ΔPNC × peso < 0), y no debería haber interacción en el placebo 2001-2010.
"""
import numpy as np, pandas as pd
src = open("src/73_empleo_total.py").read(); src = src[:src.index("\nR = []")]
ns = {}; exec(src, ns); B, ols = ns["B"], ns["ols"]
W = pd.read_csv("data/salarios/salario_mediano_dpto_anual.csv"); W["dpto"] = W.dpto.astype(int)
W["peso14"] = -np.log(W.w_rel_2014)
W["peso1416"] = -np.log(W[["w_rel_2014", "w_rel_2015", "w_rel_2016"]].mean(axis=1))
B["dpto"] = B.dpto.astype(int)
sin = sorted(set(B.dpto) - set(W.dpto)); print("departamentos de la base sin salario:", len(sin), sin[:20])
B = B.merge(W[["dpto", "peso14", "peso1416", "w_rel_2014"]], on="dpto", how="left")
print("corr peso14 con NBI:", B[["peso14", "nbi01"]].corr().iloc[0, 1].round(2),
      "| con empleo registrado 2010:", B[["peso14", "formal_2010"]].corr().iloc[0, 1].round(2))
print("cociente salario local / nacional 2014, percentiles 5-50-95:", B.w_rel_2014.quantile([.05, .5, .95]).round(2).tolist())
for c in ["edu01", "disc_2010", "pnc_2010"]: B[c + "^2"] = B[c] ** 2
CT = ["agro01", "disc_2010", "disc_2010^2", "edu01^2", "nbi01", "pnc_2010", "pnc_2010^2", "formal_2010", "ocup_2010"]
CP = ["agro01", "edu01^2", "nbi01", "formal_2001", "ocup_2001"]
R = []
def run(tag, y, xs, ctrl, test):
    d = B.dropna(subset=[y] + xs + ctrl)
    r = ols(d, y, [test] + [x for x in xs if x != test] + ctrl, fe="prov", w="pob_2010")
    R.append(dict(prueba=tag, y=y, coef=test, **r)); return r
for pv in ["peso14", "peso1416"]:
    B["zp"] = (B[pv] - B[pv].mean()) / B[pv].std(); B["pnc_x_peso"] = B.d_pnc * B.zp
    B["zn"] = (B.nbi01 - B.nbi01.mean()) / B.nbi01.std(); B["pnc_x_nbi"] = B.d_pnc * B.zn
    print(f"\n== {pv}: ΔPNC × peso de la pensión (desvío estándar) ==")
    for per, ys, ctrl in [("2010-2022", ["d_ocup", "d_formal", "d_informal"], CT),
                          ("placebo 2001-2010", ["pre_ocup", "pre_formal", "pre_informal"], CP)]:
        for y in ys:
            a = run(f"{pv} {per}", y, ["pnc_x_peso", "d_pnc", "zp"], ctrl, "pnc_x_peso")
            b = run(f"{pv} {per}", y, ["d_pnc", "pnc_x_peso", "zp"], ctrl, "d_pnc")
            c = run(f"{pv} {per} +NBI", y, ["pnc_x_peso", "pnc_x_nbi", "d_pnc", "zp"], ctrl, "pnc_x_peso")
            print(f"  {per:18s} {y:13s} ΔPNC (peso medio) {b['b']:+.3f} ({b['p_wild']:.3f})  interacción {a['b']:+.3f} ({a['p_wild']:.3f})"
                  f"  | con interacción NBI: {c['b']:+.3f} ({c['p_wild']:.3f})")
    # por terciles del peso
    B["tp"] = pd.qcut(B[pv], 3, labels=["bajo", "medio", "alto"])
    for t in ["bajo", "medio", "alto"]: B[f"pnc_{t}"] = B.d_pnc * (B.tp == t)
    for per, ys, ctrl in [("2010-2022", ["d_ocup", "d_formal", "d_informal"], CT), ("placebo 2001-2010", ["pre_ocup"], CP)]:
        for y in ys:
            out = []
            for t in ["bajo", "medio", "alto"]:
                xs = [f"pnc_{t}"] + [f"pnc_{u}" for u in ["bajo", "medio", "alto"] if u != t]
                r = run(f"{pv} {per} tercil {t}", y, xs, ctrl, f"pnc_{t}"); out.append(f"{t} {r['b']:+.2f} ({r['p_wild']:.3f})")
            print(f"  terciles de peso, {per:18s} {y:13s} " + " | ".join(out))
pd.DataFrame(R).to_csv("data/resultados_desincentivo_salario_local.csv", index=False)

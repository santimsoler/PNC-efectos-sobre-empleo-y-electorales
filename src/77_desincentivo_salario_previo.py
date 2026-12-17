"""Efecto ingreso con el salario local ANTERIOR a la expansión (retropolado, src/76): 2008 y 2010, frente a 2014.
Misma especificación que src/75: interacción ΔPNC × peso de la pensión (−log salario relativo), en desvíos estándar,
con y sin la interacción con el NBI, y el placebo 2001-2010. Además: ¿mejora el salario previo como control?"""
import numpy as np, pandas as pd
src = open("src/73_empleo_total.py").read(); src = src[:src.index("\nR = []")]
ns = {}; exec(src, ns); B, ols = ns["B"], ns["ols"]
s62 = open("src/62_empleo_controles_seleccionados.py").read().split("R = []")[0]; n2 = {}; exec(s62, n2)
seleccion, BASE = n2["seleccion"], n2["BASE"]
W = pd.read_csv("data/salarios/salario_relativo_dpto_2007_2023.csv")
for a in (2008, 2010): W[f"peso{a}"] = -np.log(W[f"w_rel_{a}"])
W["peso2014"] = -np.log(W.w_rel_2014_obs)
B["dpto"] = B.dpto.astype(int); B = B.merge(W[["dpto", "peso2008", "peso2010", "peso2014"]], on="dpto", how="left")
for c in ["edu01", "disc_2010", "pnc_2010"]: B[c + "^2"] = B[c] ** 2
CT = ["agro01", "disc_2010", "disc_2010^2", "edu01^2", "nbi01", "pnc_2010", "pnc_2010^2", "formal_2010", "ocup_2010"]
CP = ["agro01", "edu01^2", "nbi01", "formal_2001", "ocup_2001"]
B["zn"] = (B.nbi01 - B.nbi01.mean()) / B.nbi01.std(); B["pnc_x_nbi"] = B.d_pnc * B.zn
R = []
def run(tag, y, xs, ctrl, test):
    d = B.dropna(subset=[y] + xs + ctrl + ["peso2008"])
    r = ols(d, y, [test] + [x for x in xs if x != test] + ctrl, fe="prov", w="pob_2010")
    R.append(dict(prueba=tag, y=y, coef=test, **r)); return r
for pv in ["peso2008", "peso2010", "peso2014"]:
    B["zp"] = (B[pv] - B[pv].mean()) / B[pv].std(); B["pnc_x_peso"] = B.d_pnc * B.zp
    print(f"\n== {pv} ==")
    for per, ys, ctrl in [("2010-2022", ["d_ocup", "d_formal", "d_informal"], CT),
                          ("placebo 2001-2010", ["pre_ocup", "pre_formal", "pre_informal"], CP)]:
        for y in ys:
            a = run(f"{pv} {per}", y, ["pnc_x_peso", "d_pnc", "zp"], ctrl, "pnc_x_peso")
            b = run(f"{pv} {per}", y, ["d_pnc", "pnc_x_peso", "zp"], ctrl, "d_pnc")
            c = run(f"{pv} {per} +NBI", y, ["pnc_x_peso", "pnc_x_nbi", "d_pnc", "zp"], ctrl, "pnc_x_peso")
            print(f"  {per:18s} {y:13s} ΔPNC (peso medio) {b['b']:+.3f} ({b['p_wild']:.3f})  interacción {a['b']:+.3f} ({a['p_wild']:.3f})"
                  f"  | con interacción NBI: {c['b']:+.3f} ({c['p_wild']:.3f})")
    B["tp"] = pd.qcut(B[pv], 3, labels=["bajo", "medio", "alto"])
    for t in ["bajo", "medio", "alto"]: B[f"pnc_{t}"] = B.d_pnc * (B.tp == t)
    for y in ["d_ocup", "d_formal", "d_informal"]:
        out = []
        for t in ["bajo", "medio", "alto"]:
            xs = [f"pnc_{t}"] + [f"pnc_{u}" for u in ["bajo", "medio", "alto"] if u != t]
            r = run(f"{pv} tercil {t}", y, xs, CT, f"pnc_{t}"); out.append(f"{t} {r['b']:+.2f} ({r['p_wild']:.3f})")
        print(f"  terciles de peso 2010-2022 {y:13s} " + " | ".join(out))
pd.DataFrame(R).to_csv("data/resultados_desincentivo_salario_previo.csv", index=False)

# ---- ¿el salario previo como control cambia el resultado principal del empleo registrado?
print("\n== Empleo registrado 2010-2022, controles elegidos por LASSO ==")
B["lw08"] = -B.peso2008
d0 = B.dropna(subset=["d_formal", "d_pnc", "lw08"] + BASE)
for nom, cand in [("sin salario", BASE), ("con salario 2008 candidato", BASE + ["lw08"]),
                  ("salario 2008 forzado", None)]:
    if cand is None:
        d, sel = seleccion(d0.copy(), "d_formal", ["d_pnc"], BASE); sel = sel + ["lw08"]
    else:
        d, sel = seleccion(d0.copy(), "d_formal", ["d_pnc"], cand)
    r = ols(d, "d_formal", ["d_pnc"] + sel, fe="prov", w="pob_2010")
    print(f"  {nom:28s} b={r['b']:+.3f} wild={r['p_wild']:.3f} controles={sel}")

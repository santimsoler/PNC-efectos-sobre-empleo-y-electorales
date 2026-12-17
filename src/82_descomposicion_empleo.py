"""Descomposición del cambio del empleo registrado 2010-2022: registrado = total − informal (en puntos de la
población de 18-64). Para que la descomposición sume exacta, las tres regresiones usan el MISMO conjunto de controles:
la unión de los que elige la doble selección con LASSO para cada una de las tres variables (candidatos: los del empleo
registrado más los niveles de 2010 de empleo total e informal). Efectos fijos de provincia, pob 2010, wild bootstrap.
Además el placebo 2001-2010 de cada variable con el mismo criterio (solo candidatos previos a 2010)."""
import numpy as np, pandas as pd
src = open("src/73_empleo_total.py").read(); src = src[:src.index("\nR = []")]
ns = {}; exec(src, ns); B, ols = ns["B"], ns["ols"]
s62 = open("src/62_empleo_controles_seleccionados.py").read().split("R = []")[0]; n2 = {}; exec(s62, n2)
seleccion, BASE = n2["seleccion"], n2["BASE"]
R = []
for per, ys, cand in [("2010-2022", ["d_formal", "d_ocup", "d_informal"], BASE + ["ocup_2010", "informal_2010"]),
                      ("placebo 2001-2010", ["pre_formal", "pre_ocup", "pre_informal"],
                       [c for c in BASE if not c.endswith("2010")] + ["ocup_2001", "informal_2001"])]:
    d0 = B.dropna(subset=ys + ["d_pnc"] + cand).copy()
    union = []
    for y in ys:
        d, sel = seleccion(d0.copy(), y, ["d_pnc"], cand); union += [s for s in sel if s not in union]
    d = d.copy()
    print(f"\n{per}: controles (unión) = {union}")
    for y in ys:
        r = ols(d, y, ["d_pnc"] + union, fe="prov", w="pob_2010")
        R.append(dict(periodo=per, y=y, controles=", ".join(union), **r))
        print(f"  {y:13s} b={r['b']:+.3f} se={r['se']:.3f} wild={r['p_wild']:.3f} n={r['n']}")
pd.DataFrame(R).to_csv("data/resultados_descomposicion_empleo.csv", index=False)

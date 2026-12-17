"""Fuera del TP: ¿el desincentivo es mayor en los departamentos más pobres (efecto ingreso) y mayor en el empleo
formal (efecto sustitución)?
Predicciones: (1) d_ocup sobre d_pnc más negativo donde hay más NBI (interacción < 0); (2) d_formal más negativo
que d_ocup; la diferencia (paso a informalidad) es d_informal > 0. Prueba de selección: las mismas interacciones
en el período previo (2001-2010) deberían ser nulas.
Mismos controles en las tres variables para que la descomposición sume: formal = total - informal.
También descriptivo: tasa de empleo de los pensionados vs no pensionados por terciles de NBI (censos 2010 y 2022).
"""
import numpy as np, pandas as pd
src = open("src/73_empleo_total.py").read(); src = src[:src.index("\nR = []")]
ns = {}; exec(src, ns); B, ols = ns["B"], ns["ols"]
pd.set_option("display.width", 250)
for c in ["edu01", "disc_2010", "pnc_2010"]: B[c + "^2"] = B[c] ** 2
B["zn"] = (B.nbi01 - B.nbi01.mean()) / B.nbi01.std()
B["pnc_x_nbi"] = B.d_pnc * B.zn
B["ter"] = pd.qcut(B.nbi01, 3, labels=["baja", "media", "alta"])
for t in ["baja", "media", "alta"]: B[f"pnc_{t}"] = B.d_pnc * (B.ter == t)
CT = ["agro01", "disc_2010", "disc_2010^2", "edu01^2", "nbi01", "pnc_2010", "pnc_2010^2", "formal_2010", "ocup_2010"]
CP = ["agro01", "edu01^2", "nbi01", "formal_2001", "ocup_2001"]       # placebo: solo variables previas a 2010
R = []
def run(tag, y, xs, ctrl, test):
    d = B.dropna(subset=[y] + xs + ctrl)
    r = ols(d, y, [test] + [x for x in xs if x != test] + ctrl, fe="prov", w="pob_2010")
    R.append(dict(prueba=tag, y=y, coef=test, **r)); return r
print("== Interacción ΔPNC × NBI (desvío estándar): ¿más caída donde hay más pobreza? ==")
for per, ys, ctrl in [("2010-2022", ["d_ocup", "d_formal", "d_informal"], CT),
                      ("placebo 2001-2010", ["pre_ocup", "pre_formal", "pre_informal"], CP)]:
    for y in ys:
        a = run(per, y, ["pnc_x_nbi", "d_pnc"], ctrl, "pnc_x_nbi")
        b = run(per, y, ["d_pnc", "pnc_x_nbi"], ctrl, "d_pnc")
        print(f"  {per:18s} {y:13s} ΔPNC (NBI medio) {b['b']:+.3f} (wild {b['p_wild']:.3f})   interacción {a['b']:+.3f} (wild {a['p_wild']:.3f})")
print("\n== Por terciles de NBI 2001: coeficiente de ΔPNC en cada tercil ==")
for per, ys, ctrl in [("2010-2022", ["d_ocup", "d_formal", "d_informal"], CT),
                      ("placebo 2001-2010", ["pre_ocup", "pre_formal", "pre_informal"], CP)]:
    for y in ys:
        out = []
        for t in ["baja", "media", "alta"]:
            r = run(per + " tercil " + t, y, [f"pnc_{t}"] + [f"pnc_{u}" for u in ["baja", "media", "alta"] if u != t], ctrl, f"pnc_{t}")
            out.append(f"{t} {r['b']:+.2f} ({r['p_wild']:.3f})")
        print(f"  {per:18s} {y:13s} " + " | ".join(out))
pd.DataFrame(R).to_csv("data/resultados_desincentivo_pobreza.csv", index=False)

# ---- descriptivo: ¿trabajan los pensionados? (censos; pensionados = PNC por invalidez aproximada)
print("\n== Tasa de empleo de 18-59: pensionados PNC vs no pensionados, por tercil de NBI ==")
ter = B[["dpto", "ter"]]
for a in (2010, 2022):
    c = pd.read_stata(f"data/censo{a}_dpto_aglo.dta"); c["dpto"] = c.dpto.astype(int)
    g = c.groupby("dpto")[["pnc_inv18_59", "pnc_inv_ocup", "pnc_inv_formal", "nopen18_59", "nopen_ocup", "nopen_formal"]].sum().reset_index()
    g = g.merge(ter, on="dpto").groupby("ter", observed=True).sum(numeric_only=True)
    print(f" {a}: " + " | ".join(f"NBI {t}: pensionados ocupados {100*r.pnc_inv_ocup/r.pnc_inv18_59:.1f}% (registrados {100*r.pnc_inv_formal/r.pnc_inv18_59:.1f}%), "
                                  f"no pensionados {100*r.nopen_ocup/r.nopen18_59:.1f}% ({100*r.nopen_formal/r.nopen18_59:.1f}%)" for t, r in g.iterrows()))

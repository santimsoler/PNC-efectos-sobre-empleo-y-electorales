"""Especificación principal con controles elegidos por doble selección (LASSO riguroso, src/59).

Q1. Asignación: d_pnc sobre discapacidad 2010 y NBI 2001 (ambas como variables de interés en la selección).
Q3. Voto nacional: voto(a1) - voto(a0) sobre el crecimiento de PNC del mismo período (src/57), efectos fijos de
    provincia, ponderado por votos positivos de 2011; presidente 2007-2023 y diputados 2009-2021, más el
    período de expansión agrupado (efectos fijos de provincia x par).
Errores por provincia; wild cluster bootstrap restringido (Webb, 9.999, semilla 12345).
"""
import numpy as np, pandas as pd
s61 = open("src/61_stock_crecimiento_voto.py").read().split("R = []")[0]
ns = {}; exec(s61, ns)
doble_seleccion, PA, B, BASE, ols = (ns[k] for k in ["doble_seleccion", "PA", "B", "BASE", "ols"])
pd.set_option("display.width", 250, "display.max_colwidth", 100)
R = []

# ------------------------------------------------------------------ Q1: asignación
# coeficientes por desvío estándar (discapacidad y NBI están muy correlacionadas, 0,75)
d0 = B.copy(); d0["w"] = d0.pob_2010
for c in ["disc_2010", "nbi01"]:
    d0[c] = (d0[c] - d0[c].mean()) / d0[c].std()
base_c = ["edu01", "agro01", "pub01", "rural01", "formal_2001", "log_pob"]
for y, nom, cand in [("d_pnc", "aumento 2010-2022", base_c + ["pnc_2010"]),
                     ("pnc_2022", "nivel 2022", base_c)]:
    d = d0.assign(y=d0[y]).dropna(subset=["y", "disc_2010", "nbi01", "w"] + cand)
    d, sel = doble_seleccion(d, "y", ["disc_2010", "nbi01"], cand, "w", "prov")
    for modelo, ctrl in [("LASSO", sel), ("sin controles", [])]:
        for t, o in [("disc_2010", "nbi01"), ("nbi01", "disc_2010")]:
            R.append(dict(pregunta=f"Q1 asignación ({nom})", modelo=modelo, regresor=t + " (por DE)",
                          controles=", ".join(ctrl), **ols(d, "y", [t, o] + ctrl, fe="prov", w="w")))

# ------------------------------------------------------------------ Q3: voto nacional
CAND = [c for c in BASE if c != "pnc_2010"] + ["base"]
def un_periodo(tipo, v, a0, a1):
    x = B.assign(y=B[f"{v}{a1}"] - B[f"{v}{a0}"], base=B[f"{v}{a0}"], crec=B.dpto.map(PA[a1] - PA[a0]),
                 w=B["positivos_2011"], fe=B.prov, per=f"{tipo} {a0}-{a1}")
    return x.dropna(subset=["y", "crec", "w"])

def estima_crec(x, nombre, fe):
    x, sel = doble_seleccion(x, "y", ["crec"], CAND, "w", fe)
    r = ols(x, "y", ["crec"] + sel, fe=fe, w="w")
    R.append(dict(pregunta="Q3 voto", modelo="LASSO", regresor=nombre, controles=", ".join(sel), **r))

pares = {"presidente": ("voto_k_", [(2003, 2007), (2007, 2011), (2011, 2015), (2015, 2019), (2019, 2023)]),
         "diputados": ("dip_k_", [(2005, 2009), (2009, 2013), (2013, 2017), (2017, 2021)])}
for tipo, (v, ps) in pares.items():
    for a0, a1 in ps:
        estima_crec(un_periodo(tipo, v, a0, a1), f"{tipo} {a0}-{a1}", "prov")
# expansión agrupada (presidente 2003-2015; diputados 2005-2013)
for tipo, (v, ps), lim in [("presidente", pares["presidente"], 2015), ("diputados", pares["diputados"], 2013)]:
    x = pd.concat([un_periodo(tipo, v, a0, a1).assign(fe=lambda t, a=a1: t.prov.astype(str) + f"_{a}")
                   for a0, a1 in ps if a1 <= lim])
    estima_crec(x, f"{tipo} expansión agrupada (2003/05-{lim})", "fe")

R = pd.DataFrame(R)
R.to_csv("data/resultados_especificacion_principal.csv", index=False)
print(R[["pregunta", "modelo", "regresor", "b", "se", "p", "p_wild", "n", "G"]].round(3).to_string(index=False))
print(R[R.modelo == "LASSO"][["regresor", "controles"]].to_string(index=False))

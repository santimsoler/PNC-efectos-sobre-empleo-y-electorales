"""Voto, stock y crecimiento de PNC por departamento (nacionales y gobernador en provincias gobernadas por el FpV).

Hipótesis: el crecimiento reciente de las pensiones actúa a corto plazo y el stock acumulado a largo plazo
(agradecimiento o temor a perderla). Para cada elección a1 y la elección anterior a0:
    voto_a1 - voto_base = b_S * stock_a0 + b_G * crecimiento(a0 -> a1) + controles + efectos fijos
voto_base: primera elección de la serie (presidente 2003, diputados 2005, gobernador: primera disponible),
anterior a casi toda la expansión. stock_a0 + crecimiento = stock_a1: si b_S = b_G importa solo el stock total.
PNC por departamento y año: src/57 (aproximación con la serie provincial).
Gobernador: solo provincias y períodos con gobernador del PJ alineado con el FpV, voto a la lista del FpV
(oficialismo provincial). Controles: doble selección con LASSO riguroso (src/59), con todos los regresores
de interés como tratamientos. Errores por provincia; wild cluster bootstrap (Webb).
"""
import numpy as np, pandas as pd, io, contextlib
src = open("src/56_gobernador_pnc.py").read().split("G = pd.read_csv")[0]
ns = {}; exec(src, ns); ols, C01 = ns["ols"], ns["C01"]
s59 = open("src/59_seleccion_controles.py").read().split("def caso")[0].replace(
    'B = B.merge((PA[2013] - PA[2009]).rename("dp_0913"), left_on="dpto", right_index=True, how="left")', "")
ns2 = {}; exec(s59, ns2); lasso_riguroso, dentro, BASE = ns2["lasso_riguroso"], ns2["dentro"], ns2["BASE"]

PA = pd.read_csv("data/pnc_departamento_anual.csv").pivot(index="dpto", columns="anio", values="pnc")
B = pd.read_stata("data/base_analisis.dta"); B["prov"] = B.dpto.astype(int) // 1000
B["log_pob"] = np.log(B.pob_2010)

def doble_seleccion(d, y, trats, cand, w, fe):
    Z = d[cand].copy()
    for c in cand:
        Z[c + "^2"] = Z[c] ** 2
    cols = list(Z.columns); d = d.assign(**{c: Z[c] for c in cols})
    g = d[fe]
    m = d[[y] + trats + cols].mul(d[w], axis=0).groupby(g).transform("sum").div(d[w].groupby(g).transform("sum"), axis=0)
    W = d[[y] + trats + cols] - m
    X = (W[cols] - W[cols].mean()) / W[cols].std().replace(0, 1)
    sw = np.sqrt(d[w] / d[w].mean()).values
    sel = set()
    for v in [y] + trats:
        msk = lasso_riguroso(X.values * sw[:, None], W[v].values * sw)
        sel |= {c for c, k in zip(cols, msk) if k}
    return d, sorted(sel)

def estima(d, nombre, cand, fe, w="w"):
    d = d.dropna(subset=["y", "stock", "crec", w] + cand).copy()
    d, sel = doble_seleccion(d, "y", ["stock", "crec"], cand, w, fe)
    out = []
    for t, o in [("stock", "crec"), ("crec", "stock")]:
        r = ols(d, "y", [t, o] + sel, fe=fe, w=w)
        out.append(dict(eleccion=nombre, regresor=t, controles=", ".join(sel), **r))
    return out

R = []
# --- nacionales
for a0, a1 in [(2007, 2011), (2011, 2015)]:
    d = B.assign(y=B[f"voto_k_{a1}"] - B["voto_k_2003"], base=B["voto_k_2003"],
                 stock=B.dpto.map(PA[a0]), crec=B.dpto.map(PA[a1] - PA[a0]), w=B["positivos_2011"])
    R += estima(d, f"presidente {a1} (stock {a0}, crecimiento {a0}-{a1})",
                [c for c in BASE if c != "pnc_2010"] + ["base"], "prov")
for a0, a1 in [(2009, 2013)]:
    d = B.assign(y=B[f"dip_k_{a1}"] - B["dip_k_2005"], base=B["dip_k_2005"],
                 stock=B.dpto.map(PA[a0]), crec=B.dpto.map(PA[a1] - PA[a0]), w=B["positivos_2011"])
    R += estima(d, f"diputados {a1} (stock {a0}, crecimiento {a0}-{a1})",
                [c for c in BASE if c != "pnc_2010"] + ["base"], "prov")

# --- gobernador: provincias y períodos con gobernador PJ-FpV
FPV = {(6, 2003, 2007), (6, 2007, 2011), (6, 2011, 2015), (22, 2011, 2015), (30, 2011, 2015),
       (38, 2003, 2007), (38, 2007, 2011), (38, 2011, 2015), (42, 2007, 2011), (50, 2007, 2011), (50, 2011, 2015),
       (66, 2011, 2015), (70, 2003, 2007), (70, 2007, 2011), (90, 2003, 2007), (90, 2007, 2015)}
G = pd.read_csv("data/elecciones_provinciales/gobernador_alineado_dpto.csv")
base_anio = G.groupby("prov").anio.min()
filas = []
for p, a0, a1 in sorted(FPV):
    g = G[G.prov == p].set_index(["anio", "dpto"]).gob_al
    b0 = base_anio[p]
    x = pd.DataFrame({"v1": g.loc[a1], "vb": g.loc[b0]}).reset_index()
    x["y"] = x.v1 - x.vb; x["base"] = x.vb; x["prov"] = p; x["a1"] = a1; x["fe"] = f"{p}_{a1}"
    x["stock"] = x.dpto.map(PA[a0]); x["crec"] = x.dpto.map(PA[a1] - PA[a0])
    x["w"] = x.dpto.map(G[(G.prov == p) & (G.anio == a1)].set_index("dpto").gob_pos)
    x["base_es_inicio"] = b0 < a1 and not (b0 == a0 and a0 >= 2011)
    filas.append(x)
GG = pd.concat(filas).merge(B[["dpto"] + [c for c in BASE if c != "base"]], on="dpto")
GG = GG[GG.a1 > base_anio.loc[GG.prov].values]           # la elección base tiene que ser anterior
R += estima(GG, "gobernador FpV (todas las elecciones 2007-2015)", [c for c in BASE if c != "pnc_2010"] + ["base"], "fe")
R += estima(GG[GG.prov != 6], "gobernador FpV sin Buenos Aires", [c for c in BASE if c != "pnc_2010"] + ["base"], "fe")

R = pd.DataFrame(R)
R.to_csv("data/elecciones_provinciales/resultados_stock_crecimiento.csv", index=False)
pd.set_option("display.width", 250, "display.max_colwidth", 90)
print(R[["eleccion", "regresor", "b", "se", "p", "p_wild", "n", "G"]].round(3).to_string(index=False))
print("\nControles elegidos:")
print(R.drop_duplicates("eleccion")[["eleccion", "controles"]].to_string(index=False))

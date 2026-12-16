"""Voto, stock y crecimiento de PNC con controles elegidos por doble selección (LASSO), todas las elecciones.

Para cada elección a1 (a0 = a1 - 4):
    voto(a1) - voto(base) = b_S * stock(a0) + b_G * crecimiento(a0 -> a1) + controles LASSO + efectos fijos
Muestras:
  - nacionales (presidente 2007-2023, diputados 2009-2021): todas las provincias, y solo provincias con
    gobernador claramente PJ-FpV en la ventana de la elección;
  - gobernador: todas las provincias con datos departamentales (2007-2015), y solo gobernador PJ-FpV.
Controles: src/59 (LASSO riguroso, doble selección). Errores por provincia; wild cluster bootstrap (Webb).
"""
import numpy as np, pandas as pd
s61 = open("src/61_stock_crecimiento_voto.py").read().split("R = []")[0]
ns = {}; exec(s61, ns)
estima, PA, B, BASE, ols = ns["estima"], ns["PA"], ns["B"], ns["BASE"], ns["ols"]
CAND = [c for c in BASE if c != "pnc_2010"] + ["base"]

# provincias con gobernador claramente PJ-FpV por ventana (codificación propia, src/60; se excluyen los casos
# dudosos y los aliados no peronistas: Santiago del Estero, Río Negro, Corrientes, Chubut, Córdoba, TdF)
TODAS = ["2003_2007", "2005_2009", "2007_2011", "2009_2013", "2011_2015", "2013_2017", "2015_2019", "2017_2021", "2019_2023"]
PJ_FPV = {p: TODAS[:5] for p in (6, 30, 34, 38, 42, 46, 70, 78, 90)}
PJ_FPV.update({22: TODAS[2:5], 66: TODAS[2:5], 50: TODAS[2:5], 10: TODAS[4:5]})

def claros(a0, a1):
    return [p for p, v in PJ_FPV.items() if f"{a0}_{a1}" in v]

R = []
def corr_fe(d):
    x = d.dropna(subset=["stock", "crec"])
    m = x[["stock", "crec"]].groupby(x.prov).transform("mean")
    z = x[["stock", "crec"]] - m
    return float(np.corrcoef(z.stock, z.crec)[0, 1])

def corre(d, nombre, muestra, fe):
    for r in estima(d, nombre, CAND, fe):
        r["muestra"] = muestra; r["corr_stock_crec"] = round(corr_fe(d), 2); R.append(r)

# --- nacionales
espec = [("presidente", "voto_k_", 2003, [(2003, 2007), (2007, 2011), (2011, 2015), (2015, 2019), (2019, 2023)]),
         ("diputados", "dip_k_", 2005, [(2005, 2009), (2009, 2013), (2013, 2017), (2017, 2021)])]
for tipo, v, b0, pares in espec:
    for a0, a1 in pares:
        d = B.assign(y=B[f"{v}{a1}"] - B[f"{v}{b0}"], base=B[f"{v}{b0}"], w=B["positivos_2011"],
                     stock=B.dpto.map(PA[a0]), crec=B.dpto.map(PA[a1] - PA[a0]))
        nombre = f"{tipo} {a1}"
        corre(d, nombre, "todas las provincias", "prov")
        cl = claros(a0, a1)
        if len(cl) >= 6:
            corre(d[d.prov.isin(cl)], nombre, "provincias PJ-FpV", "prov")

# --- gobernador
G = pd.read_csv("data/elecciones_provinciales/gobernador_alineado_dpto.csv")
base_anio = G.groupby("prov").anio.min()
FPV_GOB = {(6, 2003, 2007), (6, 2007, 2011), (6, 2011, 2015), (22, 2011, 2015), (30, 2011, 2015),
           (38, 2003, 2007), (38, 2007, 2011), (38, 2011, 2015), (42, 2007, 2011), (50, 2007, 2011), (50, 2011, 2015),
           (66, 2011, 2015), (70, 2003, 2007), (70, 2007, 2011), (90, 2003, 2007), (90, 2007, 2015)}
filas = []
for p, gp in G.groupby("prov"):
    g = gp.set_index(["anio", "dpto"]).gob_al
    b0 = base_anio[p]
    for a1 in sorted(gp.anio.unique()):
        if a1 <= b0 or a1 < 2007 or a1 > 2015: continue
        a0 = a1 - 8 if ((p, a1 - 8, a1) in FPV_GOB and (p, a1 - 4, a1) not in FPV_GOB) else a1 - 4
        x = pd.DataFrame({"v1": g.loc[a1], "vb": g.loc[b0]}).reset_index()
        x["y"] = x.v1 - x.vb; x["base"] = x.vb; x["prov"] = p; x["a1"] = a1; x["a0"] = a0; x["fe"] = f"{p}_{a1}"
        x["stock"] = x.dpto.map(PA[a0]); x["crec"] = x.dpto.map(PA[a1] - PA[a0])
        x["w"] = x.dpto.map(gp[gp.anio == a1].set_index("dpto").gob_pos)
        x["fpv"] = (p, a0, a1) in FPV_GOB
        filas.append(x)
GG = pd.concat(filas).merge(B[["dpto"] + [c for c in BASE if c not in ("base",)]], on="dpto")
corre(GG, "gobernador 2007-2015", f"todas ({GG.prov.nunique()} provincias)", "fe")
corre(GG[GG.fpv], "gobernador 2007-2015", f"PJ-FpV ({GG[GG.fpv].prov.nunique()} provincias)", "fe")
corre(GG[GG.fpv & (GG.prov != 6)], "gobernador 2007-2015", "PJ-FpV sin Buenos Aires", "fe")
corre(GG[~GG.fpv], "gobernador 2007-2015", "no PJ-FpV", "fe")
corre(GG[(GG.a1 >= 2011)], "gobernador 2011-2015", f"todas, solo 2011 y 2015", "fe")

R = pd.DataFrame(R)
R["n_prov"] = R["G"]
R.to_csv("data/elecciones_provinciales/resultados_stock_crecimiento_completo.csv", index=False)
pd.set_option("display.width", 250)
print(R[["eleccion", "muestra", "regresor", "b", "se", "p", "p_wild", "n", "G", "corr_stock_crec"]].round(3).to_string(index=False))

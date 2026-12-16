"""(1) Por qué el voto nacional con stock + crecimiento y controles LASSO (src/63) difiere del análisis original (src/58).
(2) Gobernador: una regresión independiente por provincia y elección (sin agrupar), con meta-análisis.

(1) Pasos desde la especificación original hacia la de src/63, para presidente 2011, 2015 y diputados 2013:
    S0  original: y = voto(a1) - voto(a0); regresor: crecimiento a0->a1; controles: voto(a0), formal 2001, C01.
    S1  y = voto(a1) - voto(2003 o 2005) (como en src/63), voto base como control, solo crecimiento.
    S2  S1 + stock(a0).
    S3  S2 + controles elegidos por doble selección (= src/63).
    S4  y = voto(a1) - voto(a0), crecimiento, controles LASSO (aísla el efecto de los controles).
(2) Dentro de cada provincia, departamentos como unidades, sin efectos fijos; y = voto(a1) - voto(elección anterior
    disponible), crecimiento de PNC en ese intervalo (y stock inicial cuando el intervalo empieza en 2011 o después:
    antes de 2010 stock y crecimiento son proporcionales dentro de una provincia). Errores HC3, t con n-k gl.
    Meta-análisis: efectos aleatorios (DerSimonian-Laird) y conteo de signos.
"""
import numpy as np, pandas as pd
from scipy import stats
s61 = open("src/61_stock_crecimiento_voto.py").read().split("R = []")[0]
ns = {}; exec(s61, ns)
estima, doble_seleccion, PA, B, BASE, ols, C01 = (ns[k] for k in ["estima", "doble_seleccion", "PA", "B", "BASE", "ols", "C01"])
CAND = [c for c in BASE if c != "pnc_2010"] + ["base"]

# ---------------------------------------------------------------- (1) diagnóstico
R1 = []
def fila(paso, nombre, r, extra=""):
    R1.append(dict(paso=paso, eleccion=nombre, b=r["b"], se=r["se"], p=r["p"], p_wild=r["p_wild"], n=r["n"], nota=extra))

casos = [("presidente 2011", "voto_k_", 2003, 2007, 2011), ("presidente 2015", "voto_k_", 2003, 2011, 2015),
         ("diputados 2013", "dip_k_", 2005, 2009, 2013)]
for nombre, v, b0, a0, a1 in casos:
    d = B.assign(w=B["positivos_2011"], stock=B.dpto.map(PA[a0]), crec=B.dpto.map(PA[a1] - PA[a0]))
    # S0
    d0 = d.assign(y=d[f"{v}{a1}"] - d[f"{v}{a0}"], v0=d[f"{v}{a0}"])
    fila("S0 original", nombre, ols(d0, "y", ["crec", "v0", "formal_2001"] + C01, fe="prov", w="w"))
    # S1, S2, S3: base fija
    d1 = d.assign(y=d[f"{v}{a1}"] - d[f"{v}{b0}"], base=d[f"{v}{b0}"])
    fila("S1 y contra elección base, solo crecimiento", nombre, ols(d1, "y", ["crec", "base", "formal_2001"] + C01, fe="prov", w="w"))
    fila("S2 + stock (controles originales)", nombre, ols(d1, "y", ["crec", "stock", "base", "formal_2001"] + C01, fe="prov", w="w"))
    r3 = [r for r in estima(d1, nombre, CAND, "prov") if r["regresor"] == "crec"][0]
    fila("S3 + stock + controles LASSO (src/63)", nombre, r3, r3["controles"])
    # S4: y consecutivo, controles LASSO, solo crecimiento
    d4 = d.assign(y=d[f"{v}{a1}"] - d[f"{v}{a0}"], base=d[f"{v}{a0}"]).dropna(subset=["y", "crec", "w"])
    d4, sel = doble_seleccion(d4, "y", ["crec"], CAND, "w", "prov")
    fila("S4 y consecutivo, solo crecimiento, controles LASSO", nombre, ols(d4, "y", ["crec"] + sel, fe="prov", w="w"), ", ".join(sel))
R1 = pd.DataFrame(R1)
R1.to_csv("data/elecciones_provinciales/diagnostico_diferencias_nacional.csv", index=False)
pd.set_option("display.width", 250, "display.max_colwidth", 80)
print("(1) coeficiente del crecimiento de PNC, presidente/diputados, todas las provincias")
print(R1[["eleccion", "paso", "b", "se", "p", "p_wild", "n"]].round(3).to_string(index=False))

# ---------------------------------------------------------------- (2) gobernador por provincia y elección
FPV_GOB = {(6, 2003, 2007), (6, 2007, 2011), (6, 2011, 2015), (22, 2011, 2015), (30, 2011, 2015),
           (38, 2003, 2007), (38, 2007, 2011), (38, 2011, 2015), (42, 2007, 2011), (50, 2007, 2011), (50, 2011, 2015),
           (66, 2011, 2015), (70, 2003, 2007), (70, 2007, 2011), (90, 2003, 2007), (90, 2007, 2015)}
NOM = {2: "CABA", 6: "Buenos Aires", 18: "Corrientes", 22: "Chaco", 30: "Entre Ríos", 38: "Jujuy", 42: "La Pampa",
       50: "Mendoza", 58: "Neuquén", 66: "Salta", 70: "San Juan", 82: "Santa Fe", 90: "Tucumán"}
G = pd.read_csv("data/elecciones_provinciales/gobernador_alineado_dpto.csv")
Bx = B[["dpto"] + [c for c in BASE if c != "base"]]

def hc3(d, y, xs, w):
    d = d.dropna(subset=[y] + xs + [w])
    X = np.column_stack([np.ones(len(d))] + [d[c].values for c in xs]); sw = np.sqrt(d[w].values / d[w].mean())
    Xw, yw = X * sw[:, None], d[y].values * sw
    A = np.linalg.pinv(Xw.T @ Xw); b = A @ Xw.T @ yw; u = yw - Xw @ b
    h = np.einsum("ij,jk,ik->i", Xw, A, Xw); h = np.minimum(h, 0.999)
    V = A @ (Xw.T * (u / (1 - h)) ** 2) @ Xw @ A
    k = len(b); gl = len(d) - k
    return b[1:], np.sqrt(np.diag(V))[1:], gl, len(d)

R2 = []
for p, gp in G.groupby("prov"):
    anios = sorted(gp.anio.unique())
    for a0, a1 in zip(anios[:-1], anios[1:]):
        if a1 < 2007: continue
        g0 = gp[gp.anio == a0].set_index("dpto"); g1 = gp[gp.anio == a1].set_index("dpto")
        d = g0[["gob_al"]].join(g1[["gob_al", "gob_pos"]], lsuffix="0", rsuffix="1", how="inner").reset_index()
        d["y"] = d.gob_al1 - d.gob_al0; d["base"] = d.gob_al0; d["w"] = d.gob_pos
        d["crec"] = d.dpto.map(PA[a1] - PA[a0]); d["stock"] = d.dpto.map(PA[a0])
        d["prov"] = p; d = d.merge(Bx, on="dpto").dropna(subset=["y", "crec", "w"])
        fpv = any(t[0] == p and t[2] == a1 for t in FPV_GOB)
        conj = a0 >= 2011      # stock y crecimiento separables solo desde 2011
        trats = ["crec", "stock"] if conj else ["crec"]
        d2 = d.assign(fe=1)
        d2, sel = doble_seleccion(d2, "y", trats, [c for c in CAND if c != "base"] + ["base"], "w", "fe")
        for modelo, xs in [("A: crecimiento + voto base", ["crec", "base"]),
                           ("B: controles LASSO", trats + sel)]:
            b, se, gl, n = hc3(d, "y", xs, "w")
            for i, nm in enumerate(xs[:len(trats)] if modelo.startswith("B") else ["crec"]):
                R2.append(dict(provincia=NOM.get(p, p), prov=p, a0=a0, a1=a1, pjfpv=fpv, modelo=modelo, regresor=nm,
                               b=b[i], se=se[i], p=2 * stats.t.sf(abs(b[i] / se[i]), gl), n=n,
                               controles=", ".join(sel) if modelo.startswith("B") else "base"))
R2 = pd.DataFrame(R2)
R2.to_csv("data/elecciones_provinciales/gobernador_por_eleccion.csv", index=False)
print("\n(2) gobernador, una regresión por provincia y elección (crecimiento; modelo B incluye stock si a0>=2011)")
x = R2[R2.regresor == "crec"]
print(x[["provincia", "a0", "a1", "pjfpv", "modelo", "b", "se", "p", "n"]].round(3).to_string(index=False))

def dl(b, se):
    b, se = np.asarray(b), np.asarray(se); w = 1 / se ** 2; fe = (w * b).sum() / w.sum()
    Q = (w * (b - fe) ** 2).sum(); k = len(b)
    t2 = max(0, (Q - (k - 1)) / (w.sum() - (w ** 2).sum() / w.sum()))
    wr = 1 / (se ** 2 + t2); m = (wr * b).sum() / wr.sum(); s = 1 / np.sqrt(wr.sum())
    return m, s, 2 * stats.norm.sf(abs(m / s)), t2 ** .5

print("\nMeta-análisis (efectos aleatorios) del coeficiente de crecimiento")
M = []
for modelo in x.modelo.unique():
    for nom, s in [("todas", x[x.modelo == modelo]), ("PJ-FpV", x[(x.modelo == modelo) & x.pjfpv]),
                   ("PJ-FpV sin Buenos Aires", x[(x.modelo == modelo) & x.pjfpv & (x.prov != 6)]),
                   ("no PJ-FpV", x[(x.modelo == modelo) & ~x.pjfpv]),
                   ("2007-2011 (pico) todas", x[(x.modelo == modelo) & (x.a1.between(2007, 2011))])]:
        if len(s) < 2: continue
        m, se_, p_, tau = dl(s.b, s.se)
        M.append(dict(modelo=modelo, muestra=nom, k=len(s), positivos=int((s.b > 0).sum()), media=m, se=se_, p=p_, tau=tau))
M = pd.DataFrame(M); M.to_csv("data/elecciones_provinciales/gobernador_por_eleccion_meta.csv", index=False)
print(M.round(3).to_string(index=False))
y = R2[(R2.regresor == "stock")]
if len(y):
    print("\nStock (solo intervalos que empiezan en 2011 o después)")
    print(y[["provincia", "a0", "a1", "pjfpv", "b", "se", "p", "n"]].round(3).to_string(index=False))

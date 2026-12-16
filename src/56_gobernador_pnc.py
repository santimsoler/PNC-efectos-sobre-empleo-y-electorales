"""Cambio del voto a gobernador (lista alineada con el FpV/FdT) entre elecciones consecutivas vs aumento de PNC
2010-2022 por departamento. Comparación dentro de cada provincia y par de elecciones (efectos fijos
provincia x par), controles de 2001 y voto inicial, ponderado por votos positivos, errores por provincia y
wild cluster bootstrap restringido (Webb)."""
import numpy as np, pandas as pd
from scipy import stats

WEBB = np.array([-np.sqrt(1.5), -1, -np.sqrt(.5), np.sqrt(.5), 1, np.sqrt(1.5)])
C01 = ["nbi01", "edu01", "agro01", "pub01", "rural01"]

def ols(df, y, x, fe, w, cl="prov", B=9999, seed=12345):
    d = df.dropna(subset=[y] + x + [w]).copy()
    X = np.column_stack([np.ones(len(d))] + [d[c].values for c in x] +
                        [(d[fe] == v).values.astype(float) for v in sorted(d[fe].unique())[1:]])
    sw = np.sqrt(d[w].values / d[w].mean()); Xw, yw = X * sw[:, None], d[y].values * sw
    g = d[cl].values; G = np.unique(g); N, K = X.shape
    c = len(G) / (len(G) - 1) * (N - 1) / (N - K)
    A = np.linalg.pinv(Xw.T @ Xw); aj = (A @ Xw.T)[1]
    def ts(Y):
        Bh = A @ Xw.T @ Y; U = Y - Xw @ Bh
        v = c * sum(((aj[g == q, None] * U[g == q]).sum(0)) ** 2 for q in G)
        return Bh[1] / np.sqrt(v), Bh[1], np.sqrt(v)
    t0, b0, se0 = (float(v[0]) for v in ts(yw[:, None]))
    Xr = np.delete(Xw, 1, axis=1); fit = Xr @ np.linalg.lstsq(Xr, yw, rcond=None)[0]; ur = yw - fit
    rng = np.random.default_rng(seed); gi = np.searchsorted(G, g); T = []
    for k in range(0, B, 2000):
        m = min(2000, B - k); W = WEBB[rng.integers(0, 6, size=(len(G), m))]
        T.append(ts(fit[:, None] + ur[:, None] * W[gi])[0])
    return dict(b=b0, se=se0, p=2 * stats.t.sf(abs(t0), len(G) - 1),
                p_wild=float(np.mean(np.abs(np.concatenate(T)) >= abs(t0))), n=N, G=len(G))

G = pd.read_csv("data/elecciones_provinciales/gobernador_alineado_dpto.csv")
B = pd.read_stata("data/base_analisis.dta")[["dpto", "d_pnc", "pob_2010"] + C01]
filas = []
for p, g in G.groupby("prov"):
    anios = sorted(g.anio.unique())
    for a0, a1 in zip(anios[:-1], anios[1:]):
        x = g[g.anio == a0].set_index("dpto"); z = g[g.anio == a1].set_index("dpto")
        j = x[["gob_al"]].join(z[["gob_al", "gob_pos"]], lsuffix="0", rsuffix="1", how="inner")
        j["dv"] = j.gob_al1 - j.gob_al0; j["prov"] = p; j["par"] = f"{p}_{a0}_{a1}"
        j["a0"], j["a1"] = a0, a1
        filas.append(j.reset_index())
D = pd.concat(filas).merge(B, on="dpto", how="inner")
D["etapa"] = np.select([D.a1 <= 2007, D.a0 >= 2013], ["antes (hasta 2007)", "después (desde 2013)"], "expansión (2007-2015)")
D.to_csv("data/elecciones_provinciales/panel_gobernador_pnc.csv", index=False)

R = {}
print(D.groupby(["etapa", "par"]).size().to_string())
for et, s in D.groupby("etapa"):
    R[et] = ols(s, "dv", ["d_pnc", "gob_al0"] + C01, fe="par", w="gob_pos")
s = D[(D.etapa == "expansión (2007-2015)") & (D.prov != 18)]
R["expansión sin Corrientes"] = ols(s, "dv", ["d_pnc", "gob_al0"] + C01, fe="par", w="gob_pos")
s = D[(D.etapa == "expansión (2007-2015)") & (D.prov != 6)]
R["expansión sin Buenos Aires"] = ols(s, "dv", ["d_pnc", "gob_al0"] + C01, fe="par", w="gob_pos")
for k, v in R.items():
    print(f"{k:32s} b={v['b']:+.3f} se={v['se']:.3f} p={v['p']:.3f} p_wild={v['p_wild']:.3f} n={v['n']} G={v['G']}")
pd.DataFrame(R).T.to_csv("data/elecciones_provinciales/resultados_gobernador.csv")

"""Selección de controles por doble selección con LASSO (Belloni, Chernozhukov y Hansen, 2014).

1. Se sacan los efectos fijos de provincia (desvíos respecto de la media ponderada de la provincia).
2. LASSO del resultado sobre los controles candidatos y LASSO del tratamiento sobre los mismos candidatos
   Penalidad principal: la "rigurosa" de Belloni, Chernozhukov y Hansen (lambda = 2c sqrt(n) Phi^-1(1 - g/2p),
   c = 1,1, g = 0,1/log(n), con cargas heterocedásticas iteradas), que es la recomendada para inferencia.
   Como comparación se reporta la validación cruzada de 5 partes, que tiende a elegir de más.
3. MCO del resultado sobre el tratamiento, la unión de los controles elegidos en (2) y los efectos fijos,
   con errores por provincia y wild cluster bootstrap.
Candidatos: los controles de 2001, niveles iniciales y sus cuadrados.
"""
import numpy as np, pandas as pd
from sklearn.linear_model import LassoCV, Lasso
from scipy.stats import norm
src = open("src/56_gobernador_pnc.py").read().split("G = pd.read_csv")[0]
ns = {}; exec(src, ns); ols = ns["ols"]

B = pd.read_stata("data/base_analisis.dta")
B["prov"] = B.dpto.astype(int) // 1000
B["log_pob"] = np.log(B.pob_2010)
PA = pd.read_csv("data/pnc_departamento_anual.csv").pivot(index="dpto", columns="anio", values="pnc")
B = B.merge((PA[2013] - PA[2009]).rename("dp_0913"), left_on="dpto", right_index=True, how="left")

BASE = ["nbi01", "edu01", "agro01", "pub01", "rural01", "formal_2001", "formal_2010", "pnc_2010",
        "disc_2010", "log_pob"]

def dentro(d, cols, w):
    m = d[cols].mul(w, axis=0).groupby(d.prov).transform("sum").div(w.groupby(d.prov).transform("sum"), axis=0)
    return d[cols] - m

def lasso_riguroso(X, y):
    n, p = X.shape
    lam = 2 * 1.1 * np.sqrt(n) * norm.ppf(1 - 0.1 / np.log(n) / (2 * p))
    e = y - y.mean()
    for _ in range(5):
        psi = np.sqrt(((X ** 2) * (e ** 2)[:, None]).mean(0))
        m = Lasso(alpha=lam / (2 * n), fit_intercept=True, max_iter=100000).fit(X / psi, y)
        sel = np.abs(m.coef_) > 1e-10
        if sel.any():
            b = np.linalg.lstsq(np.column_stack([np.ones(n), X[:, sel]]), y, rcond=None)[0]
            e = y - np.column_stack([np.ones(n), X[:, sel]]) @ b
        else:
            e = y - y.mean()
    return sel

def lasso_sel(d, y, t, cand, w, metodo="riguroso"):
    Z = d[cand].copy()
    for c in cand:
        Z[c + "^2"] = Z[c] ** 2
    cols = list(Z.columns); d = d.assign(**{c: Z[c] for c in cols})
    W = dentro(d, [y, t] + cols, d[w])
    X = (W[cols] - W[cols].mean()) / W[cols].std()
    sw = np.sqrt(d[w] / d[w].mean()).values
    elegidos = set()
    for v in (y, t):
        if metodo == "riguroso":
            msk = lasso_riguroso(X.values * sw[:, None], W[v].values * sw)
            sel = [c for c, k in zip(cols, msk) if k]
        else:
            m = LassoCV(cv=5, random_state=1, max_iter=50000).fit(X.values * sw[:, None], W[v].values * sw)
            sel = [c for c, b in zip(cols, m.coef_) if abs(b) > 1e-8]
        print(f"   LASSO de {v}: {sel}")
        elegidos |= set(sel)
    return d, sorted(elegidos)

def caso(nombre, y, t, cand, w, extra=None, metodo="riguroso"):
    d = B.dropna(subset=[y, t, w] + cand).copy()
    print(f"\n== {nombre} [{metodo}] ==")
    d, sel = lasso_sel(d, y, t, cand, w, metodo)
    xs = [t] + sel + (extra or [])
    r = ols(d, y, xs, fe="prov", w=w)
    print(f"   controles elegidos: {sel}")
    print(f"   {t}: b={r['b']:+.3f} se={r['se']:.3f} p={r['p']:.3f} p_wild={r['p_wild']:.3f} n={r['n']}")
    return dict(caso=nombre, metodo=metodo, controles=", ".join(sel), **r)

R = []
for metodo in ["riguroso", "cv"]:
    R.append(caso("Empleo registrado 2010-2022", "d_formal", "d_pnc", BASE, "pob_2010", metodo=metodo))
    R.append(caso("Diputados 2009-2013 (expansión del período)", "dd_2009_2013", "dp_0913",
                  [c for c in BASE if c != "pnc_2010"] + ["dip_k_2009"], "positivos_2011", metodo=metodo))
    R.append(caso("Presidente 2011-2015 (expansión 2010-2022)", "dk_2011_2015", "d_pnc",
                  BASE + ["voto_k_2011"], "positivos_2011", metodo=metodo))
pd.DataFrame(R).to_csv("data/resultados_seleccion_controles.csv", index=False)

"""Pregunta 1 (asignación): LASSO riguroso, LASSO-CV, ridge y elastic net comparados por capacidad predictiva
fuera de muestra, con efectos fijos de provincia (desvíos respecto de la media ponderada de la provincia) y pesos pob_2010.

Dos validaciones: (a) 5 partes al azar repetidas 10 veces (generaliza a departamentos nuevos de provincias ya vistas);
(b) provincias enteras afuera (generaliza a provincias nuevas). Los hiperparámetros se eligen dentro de cada
partición de entrenamiento (validación cruzada anidada). R2 fuera de muestra = 1 - SCR / sum(w y^2), con y ya
medido respecto de la media de su provincia.
Luego: aporte de discapacidad y NBI (R2 que se pierde al sacarlas) con el mejor método, y coeficientes del mejor
método con bootstrap por provincia (hiperparámetros fijos).
"""
import numpy as np, pandas as pd
from sklearn.linear_model import RidgeCV, LassoCV, ElasticNetCV, Lasso
from sklearn.model_selection import KFold
import warnings; warnings.filterwarnings("ignore")
s61 = open("src/61_stock_crecimiento_voto.py").read().split("R = []")[0]
ns = {}; exec(s61, ns)
B, lasso_riguroso, dentro_ = ns["B"], ns["lasso_riguroso"], None
pd.set_option("display.width", 250)

def dentro(d, cols, w):
    m = d[cols].mul(w, axis=0).groupby(d.prov).transform("sum").div(w.groupby(d.prov).transform("sum"), axis=0)
    return d[cols] - m

base_c = ["edu01", "agro01", "pub01", "rural01", "formal_2001", "log_pob"]
CASOS = [("nivel 2022", "pnc_2022", base_c), ("aumento 2010-22", "d_pnc", base_c + ["pnc_2010"])]
ALPHAS = np.logspace(-3, 1.5, 40)
L1 = [.1, .3, .5, .7, .9, .95, 1.0]

def prepara(d, y, regs, cuad):
    cols = list(regs)
    Z = d[cols].copy()
    if cuad:
        for c in regs:
            Z[c + "^2"] = d[c] ** 2
    cols = list(Z.columns)
    W = dentro(d.assign(**{c: Z[c] for c in cols}), [y] + cols, d.w)
    X = (W[cols] - W[cols].mean()) / W[cols].std().replace(0, 1)
    sw = np.sqrt(d.w / d.w.mean()).values
    return X.values * sw[:, None], W[y].values * sw, cols

def ajusta(m, Xa, ya):
    """devuelve función de predicción y coeficientes"""
    if m == "OLS":
        b = np.linalg.lstsq(Xa, ya, rcond=None)[0]
    elif m == "Ridge":
        b = RidgeCV(alphas=ALPHAS * 50, fit_intercept=False).fit(Xa, ya).coef_
    elif m == "LASSO-CV":
        b = LassoCV(alphas=ALPHAS / 10, cv=5, fit_intercept=False, max_iter=50000).fit(Xa, ya).coef_
    elif m == "Elastic net":
        b = ElasticNetCV(l1_ratio=L1, alphas=ALPHAS / 10, cv=5, fit_intercept=False, max_iter=50000).fit(Xa, ya).coef_
    elif m == "LASSO riguroso + MCO":
        s = lasso_riguroso(Xa, ya); b = np.zeros(Xa.shape[1])
        if s.any(): b[s] = np.linalg.lstsq(Xa[:, s], ya, rcond=None)[0]
    return b

METODOS = ["OLS", "Ridge", "LASSO-CV", "Elastic net", "LASSO riguroso + MCO"]
def r2_cv(X, y, grupos, metodo, rep=10, por_provincia=False):
    out = []
    if por_provincia:
        provs = np.unique(grupos); rng = np.random.default_rng(1)
        pr = rng.permutation(provs); folds = np.array_split(pr, 6)
        splits = [(~np.isin(grupos, f), np.isin(grupos, f)) for f in folds]; reps = [splits]
    else:
        reps = []
        for r in range(rep):
            reps.append([(np.isin(np.arange(len(y)), tr), np.isin(np.arange(len(y)), te))
                         for tr, te in KFold(5, shuffle=True, random_state=r).split(X)])
    for splits in reps:
        sce = sct = 0
        for tr, te in splits:
            b = ajusta(metodo, X[tr], y[tr])
            sce += ((y[te] - X[te] @ b) ** 2).sum(); sct += (y[te] ** 2).sum()
        out.append(1 - sce / sct)
    return float(np.mean(out))

R, COEF = [], []
d0 = B.copy(); d0["w"] = d0.pob_2010
for nom, y, cand in CASOS:
    d = d0.dropna(subset=[y, "disc_2010", "nbi01", "w"] + cand).reset_index(drop=True)
    regs = ["disc_2010", "nbi01"] + cand
    print(f"\n=== {nom}: n={len(d)}, provincias={d.prov.nunique()} ===")
    for cuad in (False, True):
        X, yy, cols = prepara(d, y, regs, cuad)
        for m in METODOS:
            R.append(dict(caso=nom, cuadrados=cuad, metodo=m, p=len(cols),
                          r2_azar=r2_cv(X, yy, d.prov.values, m),
                          r2_provincias=r2_cv(X, yy, d.prov.values, m, por_provincia=True)))
            print(f"  cuad={cuad!s:5} {m:22s} R2 azar {R[-1]['r2_azar']:+.3f}  R2 provincias enteras {R[-1]['r2_provincias']:+.3f}")
R = pd.DataFrame(R); R.to_csv("data/regularizadores_q1_ajuste.csv", index=False)

# ---------- aporte de discapacidad y NBI con cada método (solo términos lineales y con cuadrados) y coeficientes
AP = []
for nom, y, cand in CASOS:
    d = d0.dropna(subset=[y, "disc_2010", "nbi01", "w"] + cand).reset_index(drop=True)
    for cuad in (False, True):
        for m in ["Ridge", "Elastic net", "LASSO-CV"]:
            fila = dict(caso=nom, cuadrados=cuad, metodo=m)
            for etiqueta, regs in [("completo", ["disc_2010", "nbi01"] + cand), ("sin discapacidad", ["nbi01"] + cand),
                                   ("sin NBI", ["disc_2010"] + cand), ("sin ninguna", cand)]:
                X, yy, cols = prepara(d, y, regs, cuad)
                fila[etiqueta] = r2_cv(X, yy, d.prov.values, m)
            fila["aporte_disc"] = fila["completo"] - fila["sin discapacidad"]
            fila["aporte_nbi"] = fila["completo"] - fila["sin NBI"]
            fila["aporte_ambas"] = fila["completo"] - fila["sin ninguna"]
            AP.append(fila)
AP = pd.DataFrame(AP); AP.to_csv("data/regularizadores_q1_aporte.csv", index=False)
print("\n== Aporte (caída del R2 fuera de muestra, 5 partes) al sacar la variable ==")
print(AP[["caso", "cuadrados", "metodo", "completo", "aporte_disc", "aporte_nbi", "aporte_ambas"]].round(3).to_string(index=False))

# coeficientes (términos lineales) con bootstrap por provincia; hiperparámetros del ajuste completo
rng = np.random.default_rng(12345)
for nom, y, cand in CASOS:
    d = d0.dropna(subset=[y, "disc_2010", "nbi01", "w"] + cand).reset_index(drop=True)
    regs = ["disc_2010", "nbi01"] + cand
    X, yy, cols = prepara(d, y, regs, False)
    sy = d[y].std()  # coeficientes en pp de PNC por DE de la variable (X ya estandarizada)
    ajuste = {}
    for m in ["Ridge", "Elastic net", "LASSO-CV"]:
        mod = {"Ridge": RidgeCV(alphas=ALPHAS * 50, fit_intercept=False),
               "Elastic net": ElasticNetCV(l1_ratio=L1, alphas=ALPHAS / 10, cv=5, fit_intercept=False, max_iter=50000),
               "LASSO-CV": LassoCV(alphas=ALPHAS / 10, cv=5, fit_intercept=False, max_iter=50000)}[m].fit(X, yy)
        ajuste[m] = mod
    for m, mod in ajuste.items():
        b0 = mod.coef_; reps = []
        provs = d.prov.unique()
        for _ in range(300):
            ps = rng.choice(provs, len(provs), replace=True)
            idx = np.concatenate([np.where(d.prov.values == p)[0] for p in ps])
            if m == "Ridge":
                from sklearn.linear_model import Ridge
                bb = Ridge(alpha=mod.alpha_, fit_intercept=False).fit(X[idx], yy[idx]).coef_
            elif m == "Elastic net":
                from sklearn.linear_model import ElasticNet
                bb = ElasticNet(alpha=mod.alpha_, l1_ratio=mod.l1_ratio_, fit_intercept=False, max_iter=50000).fit(X[idx], yy[idx]).coef_
            else:
                bb = Lasso(alpha=mod.alpha_, fit_intercept=False, max_iter=50000).fit(X[idx], yy[idx]).coef_
            reps.append(bb)
        reps = np.array(reps)
        for j in range(2):
            COEF.append(dict(caso=nom, metodo=m, regresor=cols[j] + " (por DE)", b=b0[j], p025=np.percentile(reps[:, j], 2.5),
                             p975=np.percentile(reps[:, j], 97.5), frec_cero=float((np.abs(reps[:, j]) < 1e-10).mean()),
                             hiper=(f"alpha={mod.alpha_:.3g}" + (f", l1={mod.l1_ratio_}" if m == "Elastic net" else ""))))
COEF = pd.DataFrame(COEF); COEF.to_csv("data/regularizadores_q1_coeficientes.csv", index=False)
print("\n== Coeficientes lineales (pp de PNC por DE), bootstrap por provincia, 300 réplicas ==")
print(COEF.round(3).to_string(index=False))

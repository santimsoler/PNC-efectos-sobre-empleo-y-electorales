# -*- coding: utf-8 -*-
"""Complementos con aprendizaje automatico (Python; el resto del analisis esta en do/pnc_empleo_voto.do).

1. Exceso de PNC: se predice el aumento de PNC 2010-2022 de cada departamento solo con indicadores previos
   (discapacidad 2010, pobreza, educacion, estructura productiva y ruralidad de 2001, empleo registrado y PNC
   de 2010, poblacion) con un bosque aleatorio y validacion cruzada. Exceso = aumento real - aumento predicho.
   a) por provincia (promedio ponderado por poblacion) y su relacion con el voto K de 2007;
   b) dentro de cada provincia: exceso departamental contra el voto K previo (2007 presidente, 2005 diputados).
2. Double machine learning (Chernozhukov et al., 2018): coeficiente de las PNC con los mismos controles
   tratados de forma flexible (bosque aleatorio, validacion cruzada en 5 partes, dentro de cada provincia),
   errores agrupados por provincia.

Uso: desde la raiz del repositorio, python src/48_ml_robustez.py
Salida: resultados/ml_exceso_provincias.csv, resultados/ml_robustez.csv
"""
import os
import numpy as np
import pandas as pd
from scipy import stats
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import KFold

D, OUT = "data", "resultados"
os.makedirs(OUT, exist_ok=True)


def recodificar(d):
    d = d.copy()
    d["dpto"] = np.where(d.dpto // 1000 == 2, 2000, d.dpto)       # CABA como un departamento
    return d


def censo(a):
    d = recodificar(pd.read_stata(os.path.join(D, "censo%d_dpto_aglo.dta" % a)))
    d = d[d.dpto > 0]
    if "pnc_inv18_59" not in d:
        d["pnc_inv18_59"] = d.pnc18_59
    if "pnc_inv_formal" not in d:
        d["pnc_inv_formal"] = 0
    d["pnc_noreg"] = d.pnc_inv18_59 - d.pnc_inv_formal
    t = d.groupby("dpto")[["pob18_59", "pnc_noreg", "pob18_64", "formal18_64"]].sum()
    return pd.DataFrame({"pnc_%d" % a: 100 * t.pnc_noreg / t.pob18_59, "formal_%d" % a: 100 * t.formal18_64 / t.pob18_64,
                         "pob_%d" % a: t.pob18_64})


P = censo(2010).join(censo(2022), how="inner").join(censo(2001)[["formal_2001"]], how="left")
P = P[P.pob_2010 > 500].reset_index()
dis = recodificar(pd.read_stata(os.path.join(D, "discapacidad_dpto.dta"))).groupby("dpto").sum().reset_index()
dis["disc_2010"] = 100 * dis.disc18_59 / dis.pob18_59_10
dis["elig_2010"] = 100 * dis.disc_elig18_59 / dis.pob18_59_10
dis["nbi01"] = 100 * dis.pob01_nbi / dis.pob01_nbi_dato
c1 = recodificar(pd.read_stata(os.path.join(D, "controles2001_dpto.dta"))).groupby("dpto").sum().reset_index()
c1["edu01"] = 100 * c1.edu_sec25_59 / c1.pob25_59
c1["agro01"] = 100 * c1.ocup_agro / c1.ocup18_64
c1["pub01"] = 100 * c1.ocup_pub / c1.ocup18_64
c1["rural01"] = 100 * c1.pob01_rural / c1.pob01
P = P.merge(dis[["dpto", "disc_2010", "elig_2010", "nbi01"]], on="dpto").merge(
    c1[["dpto", "edu01", "agro01", "pub01", "rural01"]], on="dpto")
P = P.merge(pd.read_stata(os.path.join(D, "votos_presidente_dpto_2007_2023.dta")), on="dpto", how="left")
P = P.merge(pd.read_stata(os.path.join(D, "votos_diputados_dpto_2005_2017.dta")), on="dpto", how="left")
P = P.merge(pd.read_stata(os.path.join(D, "votos_diputados_dpto_2021.dta")), on="dpto", how="left")
P["prov"] = P.dpto // 1000
P["d_pnc"] = P.pnc_2022 - P.pnc_2010
P["d_formal"] = P.formal_2022 - P.formal_2010
P["pre_formal"] = P.formal_2010 - P.formal_2001
for a, b in [(2007, 2011), (2011, 2015), (2015, 2019), (2019, 2023)]:
    P["dk_%d_%d" % (a, b)] = P["voto_k_%d" % b] - P["voto_k_%d" % a]
for a, b in [(2005, 2009), (2009, 2013), (2013, 2017), (2017, 2021)]:
    P["dd_%d_%d" % (a, b)] = P["dip_k_%d" % b] - P["dip_k_%d" % a]
P["lpob"] = np.log(P.pob_2010)
X_COLS = ["disc_2010", "elig_2010", "nbi01", "edu01", "agro01", "pub01", "rural01", "formal_2001", "formal_2010",
          "pnc_2010", "lpob"]


def bosque():
    return RandomForestRegressor(n_estimators=500, min_samples_leaf=5, random_state=0, n_jobs=-1)


def pred_cruzada(X, y, semilla=0):
    pr = np.zeros(len(y))
    for tr, te in KFold(5, shuffle=True, random_state=semilla).split(X):
        pr[te] = bosque().fit(X[tr], y[tr]).predict(X[te])
    return pr


def mco_prov(d, y, x, w):
    """MCO ponderado con efectos fijos de provincia y errores agrupados por provincia."""
    X = np.column_stack([np.ones(len(d)), d[x].values] + [(d.prov == p).values.astype(float) for p in sorted(d.prov.unique())[1:]])
    sw = np.sqrt(d[w].values / d[w].mean())
    Xw, yw = X * sw[:, None], d[y].values * sw
    A = np.linalg.pinv(Xw.T @ Xw)
    b = A @ Xw.T @ yw
    u = yw - Xw @ b
    g = d.prov.values
    G = np.unique(g)
    M = sum(np.outer(Xw[g == q].T @ u[g == q], Xw[g == q].T @ u[g == q]) for q in G)
    N, K = X.shape
    se = np.sqrt(np.diag(len(G) / (len(G) - 1) * (N - 1) / (N - K) * A @ M @ A))
    return b[1], 2 * stats.t.sf(abs(b[1] / se[1]), len(G) - 1)


# ---------------------------------------------------------------- 1. exceso de PNC
d = P.dropna(subset=X_COLS + ["d_pnc"]).reset_index(drop=True)
pr = pred_cruzada(d[X_COLS].values, d.d_pnc.values)
r2 = 1 - ((d.d_pnc - pr) ** 2).sum() / ((d.d_pnc - d.d_pnc.mean()) ** 2).sum()
d["exceso"] = d.d_pnc - pr
print("Prediccion del aumento de PNC con indicadores previos: R2 fuera de muestra = %.2f" % r2)
Pv = d.groupby("prov").apply(lambda z: pd.Series({
    "aumento_real": np.average(z.d_pnc, weights=z.pob_2010), "aumento_predicho": np.average(z.d_pnc - z.exceso, weights=z.pob_2010),
    "exceso": np.average(z.exceso, weights=z.pob_2010),
    "voto_k_2007": np.average(z.voto_k_2007.fillna(z.voto_k_2007.mean()), weights=z.positivos_2007.fillna(0) + 1e-9)}))
Pv.reset_index().round(3).to_csv(os.path.join(OUT, "ml_exceso_provincias.csv"), index=False)
r, p = stats.pearsonr(Pv.exceso, Pv.voto_k_2007)
print("Exceso provincial contra voto K 2007: r = %.2f (p = %.2f, %d provincias)" % (r, p, len(Pv)))
filas = [dict(analisis="R2 del modelo de necesidad", coef=r2, p=np.nan, N=len(d)),
         dict(analisis="Exceso provincial vs voto K 2007 (correlacion)", coef=r, p=p, N=len(Pv))]
for v in ["voto_k_2007", "dip_k_2005"]:
    dd = d.dropna(subset=[v])
    b, pv = mco_prov(dd, "exceso", v, "pob_2010")
    print("Exceso dentro de provincia contra %s: %+.3f pp por punto (p = %.3f)" % (v, b, pv))
    filas.append(dict(analisis="Exceso dentro de provincia vs %s" % v, coef=b, p=pv, N=len(dd)))

# ---------------------------------------------------------------- 2. double machine learning
def dml(y, w, extra=(), excluir=(), semilla=1):
    cols = [c for c in X_COLS if c not in excluir] + list(extra)
    dd = P.dropna(subset=cols + [y, w, "d_pnc"]).reset_index(drop=True)
    dm = lambda s: (dd[s] - dd.groupby("prov")[s].transform("mean")).values
    X = np.column_stack([dm(c) for c in cols])
    ry = dm(y) - pred_cruzada(X, dm(y), semilla)
    rd = dm("d_pnc") - pred_cruzada(X, dm("d_pnc"), semilla)
    ww = dd[w].values / dd[w].mean()
    b = (ww * rd * ry).sum() / (ww * rd * rd).sum()
    u = ry - b * rd
    g = dd.prov.values
    G = np.unique(g)
    se = np.sqrt(sum(((ww * rd * u)[g == q].sum()) ** 2 for q in G)) / (ww * rd * rd).sum() * np.sqrt(len(G) / (len(G) - 1))
    return b, 2 * stats.t.sf(abs(b / se), len(G) - 1), len(dd)


casos = [("Empleo registrado 2010-2022", "d_formal", "pob_2010", (), ()),
         ("Placebo empleo 2001-2010", "pre_formal", "pob_2010", (), ("formal_2010",))]
casos += [("Presidente %d-%d" % (a, b), "dk_%d_%d" % (a, b), "positivos_2011", ("voto_k_%d" % a,), ())
          for a, b in [(2007, 2011), (2011, 2015), (2015, 2019), (2019, 2023)]]
casos += [("Diputados %d-%d" % (a, b), "dd_%d_%d" % (a, b), "positivos_2011", ("dip_k_%d" % a,), ())
          for a, b in [(2005, 2009), (2009, 2013), (2013, 2017), (2017, 2021)]]
print("\nDouble machine learning (bosque aleatorio, dentro de provincia):")
for nom, y, w, extra, excl in casos:
    b, pv, n = dml(y, w, extra, excl)
    print("  %-28s %+.2f (p = %.3f, N = %d)" % (nom, b, pv, n))
    filas.append(dict(analisis="DML: " + nom, coef=b, p=pv, N=n))
pd.DataFrame(filas).round(4).to_csv(os.path.join(OUT, "ml_robustez.csv"), index=False)
print("\nGuardado en", OUT)

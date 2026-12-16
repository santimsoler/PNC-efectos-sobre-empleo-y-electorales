"""
Panel provincial 2003-2023: las tres preguntas con la serie anual de PNC por invalidez.

  P1 Reparto: aumento de PNC por invalidez por 100 habitantes 2003-2015 vs pobreza (NBI 2001)
     y discapacidad (censo 2010), corte transversal de 24 provincias.
  P2 Empleo: requiere el empleo registrado anual por provincia (SIPA/OEDE); se agrega cuando
     esté data/sipa_provincias_anual.csv (columnas: anio, prov_id, asal_priv_reg).
  P3 Voto: cambio del voto al FdT entre elecciones vs cambio de PNC por 100 habitantes en el
     mismo período, con efectos fijos de período; placebo con el cambio de PNC del período siguiente.

Inferencia: errores agrupados por provincia (CR1) y wild cluster bootstrap restringido (Webb).
"""
import numpy as np
import pandas as pd
import os

D = "data/"
WEBB = np.array([-np.sqrt(1.5), -1, -np.sqrt(.5), np.sqrt(.5), 1, np.sqrt(1.5)])

# ---------------------------------------------------------------- población por provincia y año
def prov_sum(f, cols, sel=None):
    d = pd.read_stata(D + f)
    d["prov_id"] = d["dpto"].astype(int) // 1000
    return d.groupby("prov_id")[cols].sum()

p01 = prov_sum("censo2001_dpto_aglo.dta", ["pob"])["pob"]
p10 = prov_sum("censo2010_dpto_aglo.dta", ["pob"])["pob"]
p22 = prov_sum("censo2022_dpto_aglo.dta", ["pob"])["pob"]
pop = {}
for a in range(1996, 2026):
    if a <= 2010:
        w = (a - 2001) / 9; pop[a] = np.exp((1 - w) * np.log(p01) + w * np.log(p10))
    else:
        w = (a - 2010) / 12; pop[a] = np.exp((1 - w) * np.log(p10) + w * np.log(p22))
pop = pd.DataFrame(pop).stack().rename("pob").reset_index().rename(columns={"level_1": "anio"})

pnc = pd.read_csv(D + "pnc_invalidez_provincias_anual.csv")
pnc = pnc.merge(pop, on=["prov_id", "anio"])
pnc["pnc100"] = 100 * pnc["pnc_invalidez"] / pnc["pob"]
pnc["pob_sh"] = pnc["pob"] / pnc.groupby("anio")["pob"].transform("sum")
pnc["rel"] = pnc["share_invalidez"] / pnc["pob_sh"]          # intensidad relativa al promedio del país
P = pnc.pivot(index="prov_id", columns="anio", values="pnc100")
REL = pnc.pivot(index="prov_id", columns="anio", values="rel")

# ---------------------------------------------------------------- regresión con CR1 y wild bootstrap
def ols(df, y, x, fe=None, w=None, cl="prov_id", B=9999, seed=12345):
    d = df.dropna(subset=[y] + x + ([w] if w else [])).copy()
    X = [np.ones(len(d))] + [d[c].values for c in x]
    if fe:
        X += [(d[fe] == v).values.astype(float) for v in sorted(d[fe].unique())[1:]]
    X = np.column_stack(X)
    sw = np.sqrt(d[w].values / d[w].mean()) if w else np.ones(len(d))
    Xw, yw = X * sw[:, None], d[y].values * sw
    g = d[cl].values; G = np.unique(g); N, K = X.shape
    c = len(G) / (len(G) - 1) * (N - 1) / (N - K)
    A = np.linalg.pinv(Xw.T @ Xw); aj = (A @ Xw.T)[1]
    def tstat(Y):
        Bh = A @ Xw.T @ Y; U = Y - Xw @ Bh
        var = c * sum(((aj[g == q, None] * U[g == q]).sum(0)) ** 2 for q in G)
        return Bh[1] / np.sqrt(var), Bh[1], np.sqrt(var)
    t0, b0, se0 = (float(v[0]) for v in tstat(yw[:, None]))
    from scipy import stats
    p_cr1 = 2 * stats.t.sf(abs(t0), len(G) - 1)
    Xr = np.delete(Xw, 1, axis=1); br = np.linalg.lstsq(Xr, yw, rcond=None)[0]
    fit = Xr @ br; ur = yw - fit
    rng = np.random.default_rng(seed); gi = np.searchsorted(G, g)
    ts = []
    for k in range(0, B, 2000):
        m = min(2000, B - k); W = WEBB[rng.integers(0, 6, size=(len(G), m))]
        ts.append(tstat(fit[:, None] + ur[:, None] * W[gi])[0])
    p_w = float(np.mean(np.abs(np.concatenate(ts)) >= abs(t0)))
    return dict(b=b0, se=se0, p=p_cr1, p_wild=p_w, n=N, G=len(G))


def hc1(df, y, x):
    """Corte transversal: errores robustos HC1."""
    d = df.dropna(subset=[y] + x)
    X = np.column_stack([np.ones(len(d))] + [d[c].values for c in x]); Y = d[y].values
    A = np.linalg.inv(X.T @ X); b = A @ X.T @ Y; u = Y - X @ b
    N, K = X.shape; V = A @ (X.T * u ** 2) @ X @ A * N / (N - K)
    from scipy import stats
    se = np.sqrt(np.diag(V)); t = b / se
    return {c: dict(b=b[i + 1], se=se[i + 1], p=2 * stats.t.sf(abs(t[i + 1]), N - K)) for i, c in enumerate(x)} | {"n": N}

R = {}
# ---------------------------------------------------------------- P1 reparto
dis = pd.read_stata(D + "discapacidad_dpto.dta"); dis["prov_id"] = dis["dpto"].astype(int) // 1000
dis = dis.groupby("prov_id")[["disc_10", "pob_10", "pob01_nbi", "pob01_nbi_dato"]].sum()
cs = pd.DataFrame({"d_pnc": P[2015] - P[2003], "d_pnc_0309": P[2009] - P[2003], "d_pnc_0915": P[2015] - P[2009],
                   "pnc03": P[2003]})
cs["disc"] = 100 * dis["disc_10"] / dis["pob_10"]
cs["nbi"] = 100 * dis["pob01_nbi"] / dis["pob01_nbi_dato"]
cs = cs.reset_index()
for y in ["d_pnc", "d_pnc_0309", "d_pnc_0915"]:
    R[f"p1_{y}_disc"] = hc1(cs, y, ["disc"])
    R[f"p1_{y}_nbi"] = hc1(cs, y, ["nbi"])
    R[f"p1_{y}_ambas"] = hc1(cs, y, ["disc", "nbi"])

# ---------------------------------------------------------------- P3 voto
vp = pd.read_stata(D + "votos_presidente_dpto_2007_2023.dta").merge(
    pd.read_stata(D + "votos_presidente_dpto_2003.dta"), on="dpto", how="outer")
vd = pd.read_stata(D + "votos_diputados_dpto_2005_2017.dta").merge(
    pd.read_stata(D + "votos_diputados_dpto_2021.dta"), on="dpto", how="outer")
def agrega(v, pref, pos, anios):
    v = v.copy(); v["prov_id"] = v["dpto"].astype(int) // 1000
    out = {}
    for a in anios:
        k, n = f"{pref}{a}", f"{pos}{a}"
        s = v.dropna(subset=[k, n])
        out[a] = s.assign(_x=s[k] * s[n]).groupby("prov_id")["_x"].sum() / s.groupby("prov_id")[n].sum()
        out[f"n{a}"] = s.groupby("prov_id")[n].sum()
    return pd.DataFrame(out)
VP = agrega(vp, "voto_k_", "positivos_", [2003, 2007, 2011, 2015, 2019, 2023])
VD = agrega(vd, "dip_k_", "positivos_dip_", [2005, 2009, 2013, 2017, 2021])

def panel(V, pares, pnc_m):
    filas = []
    for i, (a0, a1) in enumerate(pares):
        sig = pares[i + 1] if i + 1 < len(pares) else None
        for p in V.index:
            if p not in pnc_m.index:
                continue
            filas.append(dict(prov_id=p, periodo=f"{a0}-{a1}", dv=V.loc[p, a1] - V.loc[p, a0],
                              v0=V.loc[p, a0], dp=pnc_m.loc[p, a1] - pnc_m.loc[p, a0],
                              dp_sig=(pnc_m.loc[p, sig[1]] - pnc_m.loc[p, sig[0]]) if sig else np.nan,
                              w=V.loc[p, f"n{a1}"]))
    return pd.DataFrame(filas)

pres_exp = [(2003, 2007), (2007, 2011), (2011, 2015)]
dip_exp = [(2005, 2009), (2009, 2013)]
pres_all = pres_exp + [(2015, 2019), (2019, 2023)]
dip_all = dip_exp + [(2013, 2017), (2017, 2021)]
PV = panel(VP, pres_exp, P); DV = panel(VD, dip_exp, P)
PVr = panel(VP, pres_all, REL); DVr = panel(VD, dip_all, REL)
for nom, df in [("pres", PV), ("dip", DV)]:
    R[f"p3_{nom}"] = ols(df, "dv", ["dp", "v0"], fe="periodo", w="w")
    R[f"p3_{nom}_sinpeso"] = ols(df, "dv", ["dp", "v0"], fe="periodo")
    R[f"p3_{nom}_placebo"] = ols(df, "dv", ["dp_sig", "v0"], fe="periodo", w="w")
    for per, s in df.groupby("periodo"):
        R[f"p3_{nom}_{per}"] = hc1(s, "dv", ["dp", "v0"])["dp"]
for nom, df in [("pres_rel", PVr), ("dip_rel", DVr)]:
    R[f"p3_{nom}"] = ols(df, "dv", ["dp", "v0"], fe="periodo", w="w")

# ---------------------------------------------------------------- P2 empleo (SIPA/OEDE, asalariados privados registrados)
f = D + "sipa_provincias_anual.csv"
if os.path.exists(f):
    s = pd.read_csv(f)
    SECT = [c for c in s.columns if c not in ("anio", "prov_id", "asal_priv_reg")]
    s = s.merge(pop, on=["prov_id", "anio"])
    s["emp100"] = 100 * s["asal_priv_reg"] / s["pob"]
    E = s.pivot(index="prov_id", columns="anio", values="emp100")
    # Bartik: empleo que la provincia habría ganado si cada sector creciera como en el resto del país
    S = s.set_index(["prov_id", "anio"])[SECT]
    nat = S.groupby("anio").sum()
    bart = {}
    for (pr, a), row in S.iterrows():
        if (pr, a - 1) not in S.index:
            continue
        prev = S.loc[(pr, a - 1)]
        g = (nat.loc[a] - S.loc[(pr, a)]) / (nat.loc[a - 1] - prev) - 1      # crecimiento sin la provincia
        bart[(pr, a)] = 100 * (prev * g).sum() / s.set_index(["prov_id", "anio"]).loc[(pr, a), "pob"]
    BART = pd.Series(bart).unstack()
    filas = []
    for a in range(2004, 2016):
        for p in P.index:
            filas.append(dict(prov_id=p, anio=a, de=E.loc[p, a] - E.loc[p, a - 1],
                              de_sig=E.loc[p, a + 1] - E.loc[p, a],
                              dp=P.loc[p, a] - P.loc[p, a - 1],
                              dp_sig=P.loc[p, a + 1] - P.loc[p, a] if a + 1 in P.columns else np.nan,
                              bart=BART.loc[p, a], bart_sig=BART.loc[p, a + 1]))
    EP = pd.DataFrame(filas)
    R["p2_contemp"] = ols(EP, "de", ["dp"], fe="anio")
    R["p2_contemp_bartik"] = ols(EP, "de", ["dp", "bart"], fe="anio")
    R["p2_pnc_antes"] = ols(EP, "de_sig", ["dp", "bart_sig"], fe="anio")     # PNC hoy -> empleo el año siguiente
    R["p2_empleo_antes"] = ols(EP, "dp_sig", ["de", "bart"], fe="anio")      # empleo hoy -> PNC el año siguiente
    R["p2_bartik_antes"] = ols(EP, "dp_sig", ["bart"], fe="anio")            # shock de demanda hoy -> PNC el año siguiente
    # diferencia larga 2003-2015
    ld = pd.DataFrame({"de": E[2015] - E[2003], "dp": P[2015] - P[2003],
                       "bart": BART.loc[:, 2004:2015].sum(axis=1)}).join(cs.set_index("prov_id")[["nbi"]]).reset_index()
    R["p2_largo"] = hc1(ld, "de", ["dp"])
    R["p2_largo_bartik"] = hc1(ld, "de", ["dp", "bart"])
    R["p2_largo_bartik_nbi"] = hc1(ld, "de", ["dp", "bart", "nbi"])
    R["p2_placebo_9603"] = hc1(ld.assign(de_pre=(E[2003] - E[1996]).values), "de_pre", ["dp"])
    EP.to_csv(D + "presupuesto/panel_empleo.csv", index=False)
    ld.to_csv(D + "presupuesto/largo_empleo.csv", index=False)

cs.to_csv(D + "presupuesto/corte_provincial.csv", index=False)
pd.concat([PV.assign(tipo="pres"), DV.assign(tipo="dip")]).to_csv(D + "presupuesto/panel_voto.csv", index=False)

if __name__ == "__main__":
    import json
    for k, v in R.items():
        print(k, {kk: (round(vv, 4) if isinstance(vv, float) else vv) for kk, vv in v.items()})
    json.dump(R, open(D + "presupuesto/resultados_provinciales.json", "w"), indent=1, default=float)

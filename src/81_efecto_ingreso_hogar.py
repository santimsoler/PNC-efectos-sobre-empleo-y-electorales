"""Efecto ingreso con microdatos del censo 2010 (celdas de src: script de Colab en el chat; data/censo/censo2010_hogar_pnc_celdas.csv).

Opción 1 (efecto ingreso puro): adultos de 18-64 SIN pensión. ¿Trabajan menos si en el hogar hay otro miembro con PNC
y dificultad? La incompatibilidad no los alcanza, así que no hay sustitución: una caída es efecto ingreso.
Opción 2: personas de 18-64 con dificultad: pensionados PNC frente a quienes no cobran ninguna pensión.
En ambas: efectos fijos de departamento, controles por sexo, edad (3), educación (4), dificultad y tamaño del hogar (3);
el gradiente es la interacción con el peso de la pensión frente al salario local del departamento (desvío estándar):
retropolado 2008, composición 2001 × salarios 2008, observado 2014. Robustez: con la interacción con el NBI.
Regresión ponderada a nivel de celda (equivale al modelo lineal de probabilidad individual ponderado por exph),
errores por provincia y wild cluster bootstrap restringido (Webb, 9.999)."""
import numpy as np, pandas as pd
from scipy import stats
WEBB = np.array([-np.sqrt(1.5), -1, -np.sqrt(.5), np.sqrt(.5), 1, np.sqrt(1.5)])

def fe_ols(d, y, xs, fe, w, cl="prov", B=9999, seed=12345):
    d = d.dropna(subset=[y] + xs + [w]).copy()
    ww = d[w].values; grp = d[fe].values
    def dm(v):
        s = pd.Series(v * ww).groupby(grp).transform("sum").values / pd.Series(ww).groupby(grp).transform("sum").values
        return v - s
    X = np.column_stack([dm(d[c].values.astype(float)) for c in xs]); Y = dm(d[y].values.astype(float))
    sw = np.sqrt(ww / ww.mean()); Xw, yw = X * sw[:, None], Y * sw
    g = d[cl].values; G = np.unique(g); N, K = X.shape; K += d[fe].nunique()
    c = len(G) / (len(G) - 1) * (N - 1) / (N - K)
    A = np.linalg.pinv(Xw.T @ Xw); aj = (A @ Xw.T)[0]
    gi = np.searchsorted(G, g)
    def ts(Yb):
        Bh = A @ (Xw.T @ Yb); U = Yb - Xw @ Bh
        S = np.zeros((len(G), Yb.shape[1])); np.add.at(S, gi, aj[:, None] * U)
        v = c * (S ** 2).sum(0); return Bh[0] / np.sqrt(v), Bh[0], np.sqrt(v)
    t0, b0, se0 = (float(v[0]) for v in ts(yw[:, None]))
    Xr = Xw[:, 1:]; fit = Xr @ np.linalg.lstsq(Xr, yw, rcond=None)[0]; ur = yw - fit
    rng = np.random.default_rng(seed); T = []
    for k in range(0, B, 250):
        m = min(250, B - k); Wb = WEBB[rng.integers(0, 6, size=(len(G), m))]
        T.append(ts(fit[:, None] + ur[:, None] * Wb[gi])[0])
    return dict(b=b0, se=se0, p=2 * stats.t.sf(abs(t0), len(G) - 1),
                p_wild=float(np.mean(np.abs(np.concatenate(T)) >= abs(t0))), n=N, G=len(G))

C = pd.read_csv("data/censo/censo2010_hogar_pnc_celdas.csv")
C = C[C.w > 0].copy()
C["prov"] = C.dpto // 1000
C["dpto_m"] = np.where(C.prov == 2, 2000, C.dpto)
for v in ["ocup", "reg", "inf"]: C[f"t_{v}"] = 100 * C[v] / C.w
# peso de la pensión (−log salario relativo) por departamento
W = pd.read_csv("data/salarios/salario_relativo_dpto_2007_2023.csv")[["dpto", "w_rel_2008", "w_rel_2014_obs"]]
c01 = pd.read_csv("data/salarios/indice_salario_composicion2001.csv")
N = pd.read_stata("data/base_analisis.dta")[["dpto", "nbi01"]]; N["dpto"] = N.dpto.astype(int)
P = W.merge(c01, on="dpto", how="outer").merge(N, on="dpto", how="left")
for nom, v in [("ret08", "w_rel_2008"), ("c01", "w_comp01"), ("obs14", "w_rel_2014_obs")]:
    P[f"z_{nom}"] = -np.log(P[v]); P[f"z_{nom}"] = (P[f"z_{nom}"] - P[f"z_{nom}"].mean()) / P[f"z_{nom}"].std()
P["z_nbi"] = (P.nbi01 - P.nbi01.mean()) / P.nbi01.std()
C = C.merge(P.drop(columns=["w_rel_2008", "w_rel_2014_obs", "w_comp01", "nbi01"]).rename(columns={"dpto": "dpto_m"}), on="dpto_m", how="left")
print("celdas:", len(C), "| sin peso:", C.z_ret08.isna().sum())
# controles categóricos
D = pd.get_dummies(C[["edad_g", "edu_g", "tam_g"]].astype(str), drop_first=True).astype(float)
CTRL = ["mujer", "dif"] + list(D.columns); C = pd.concat([C, D], axis=1)

R = []
def corre(op, tag, d, trat, inter, y, extra=[]):
    xs = [inter, trat] + extra + CTRL if inter else [trat] + CTRL
    r = fe_ols(d, y, xs, "dpto", "w"); R.append(dict(opcion=op, prueba=tag, y=y, coef=xs[0], **r)); return r

for op, d, trat, ctrl_drop in [("1: otros adultos del hogar", C[C.pnc_propio == 0], "otro_pnc", None),
                               ("2: pensionados vs. con dificultad sin pensión", C[(C.dif == 1)], "pnc_propio", "dif")]:
    if ctrl_drop: CTRL_ = [c for c in CTRL if c != ctrl_drop]
    else: CTRL_ = CTRL
    globals()["CTRL"], keep = CTRL_, CTRL
    print(f"\n=== Opción {op} (celdas {len(d)}, personas expandidas {d.w.sum():,.0f}) ===")
    for y in ["t_ocup", "t_reg", "t_inf"]:
        b = corre(op, "nivel", d, trat, None, y)
        out = [f"{y:7s} efecto medio {b['b']:+.2f} pp (wild {b['p_wild']:.3f})"]
        for z in ["z_ret08", "z_c01", "z_obs14"]:
            d = d.copy(); d["inter"] = d[trat] * d[z]; d["inter_nbi"] = d[trat] * d.z_nbi
            a = corre(op, f"gradiente {z}", d, trat, "inter", y)
            c = corre(op, f"gradiente {z} +NBI", d, trat, "inter", y, ["inter_nbi"])
            out.append(f"{z}: {a['b']:+.2f} ({a['p_wild']:.3f}) | +NBI {c['b']:+.2f} ({c['p_wild']:.3f})")
        print("  " + "  ||  ".join(out))
    globals()["CTRL"] = keep
pd.DataFrame(R).to_csv("data/resultados_efecto_ingreso_hogar.csv", index=False)

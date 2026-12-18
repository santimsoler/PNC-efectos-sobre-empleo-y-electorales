"""Figuras 3 a 6 del informe con la especificación principal (controles elegidos por doble selección).
fig3: empleo registrado 2010-22 y cambio de PNC (residuos de efectos fijos de provincia y controles elegidos).
fig4: voto a diputados 2009-13 y crecimiento de PNC del período (ídem).
fig5: coeficientes e intervalos del 95% (empleo; presidente; diputados).
fig6: gobernador, estadístico t de cada provincia y elección (modelo con controles elegidos).
"""
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from scipy import stats
s61 = open("src/61_stock_crecimiento_voto.py").read().split("R = []")[0]
ns = {}; exec(s61, ns)
doble_seleccion, PA, B, BASE = ns["doble_seleccion"], ns["PA"], ns["B"], ns["BASE"]
NAVY, MAR, GR = "#1a476f", "#90353b", "#55752f"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.color": "#dddddd", "grid.linewidth": 0.6, "axes.axisbelow": True})
O = "figuras/"

def residuo(d, v, xs, w, fe="prov"):
    X = np.column_stack([np.ones(len(d))] + [d[c] for c in xs] + [(d[fe] == p).astype(float) for p in sorted(d[fe].unique())[1:]])
    sw = np.sqrt(d[w].values)
    b = np.linalg.lstsq(X * sw[:, None], d[v].values * sw, rcond=None)[0]
    return d[v].values - X @ b

def binscatter(d, y, x, cand, w, fname, xlab, ylab, b, sel=None):
    d = d.dropna(subset=[y, x, w] + cand).copy()
    if sel is None: d, sel = doble_seleccion(d, y, [x], cand, w, "prov")
    d["ry"] = residuo(d, y, sel, w); d["rx"] = residuo(d, x, sel, w)
    o = d.sort_values("rx"); cw = o[w].cumsum() / o[w].sum(); o["bin"] = np.minimum(np.ceil(cw * 20), 20)
    g = o.groupby("bin").apply(lambda z: pd.Series({"rx": np.average(z.rx, weights=z[w]), "ry": np.average(z.ry, weights=z[w])}))
    fig, ax = plt.subplots(figsize=(6.2, 4.2)); ax.scatter(g.rx, g.ry, s=34, color=NAVY, zorder=3)
    xx = np.linspace(g.rx.min(), g.rx.max(), 50); ax.plot(xx, b * xx, color=MAR, lw=1.6)
    ax.axhline(0, color="#999", lw=0.7); ax.axvline(0, color="#999", lw=0.7)
    ax.set_xlabel(xlab); ax.set_ylabel(ylab)
    ax.text(0.02, 0.95, f"Pendiente = {b:.2f}".replace(".", ",").replace("-", "−"), transform=ax.transAxes, va="top", color=MAR)
    fig.tight_layout(); fig.savefig(O + fname, dpi=200); plt.close()

R = pd.read_csv("data/resultados_especificacion_principal.csv")
E = pd.read_csv("data/resultados_empleo_candidatos_ampliados.csv")       # especificación principal del empleo (src/83)
for a in (2010,):                                                          # empleo total e informal de 2010 (candidatos)
    c = pd.read_stata(f"data/censo{a}_dpto_aglo.dta"); c["dpto"] = c.dpto.astype(int)
    g = c.groupby("dpto")[["pob18_64", "ocup18_64", "formal18_64"]].sum()
    g[f"ocup_{a}"] = 100 * g.ocup18_64 / g.pob18_64; g[f"informal_{a}"] = 100 * (g.ocup18_64 - g.formal18_64) / g.pob18_64
    B["dpto"] = B.dpto.astype(int); B = B.merge(g[[f"ocup_{a}", f"informal_{a}"]].reset_index(), on="dpto", how="left")
# Los coeficientes de las figuras son los del dofile de Stata (resultados/pnc_empleo_voto.log, data/resultados_stata.csv)
S = pd.read_csv("data/resultados_stata.csv").set_index("analisis")
SEL_EMP = ("edu01 sq_pub01 sq_rural01 sq_formal_2001 nbi01 sq_formal_2010 disc_2010 informal_2010 agro01 rural01 log_pob "
           "sq_nbi01 pnc_2010 sq_disc_2010 ocup_2010").split()          # controles que eligió rlasso en Stata (e2_principal)
for c in ["pub01", "rural01", "formal_2001", "formal_2010", "nbi01", "disc_2010"]: B["sq_" + c] = B[c] ** 2
b_emp = float(S.loc["e2_principal", "b"])
b_dip = float(R.loc[R.regresor == "diputados 2009-2013", "b"].iloc[0])
B["log_pob"] = np.log(B.pob_2010)
B["log_pob"] = np.log(B.pob_2010)
binscatter(B, "d_formal", "d_pnc", BASE + ["ocup_2010", "informal_2010"], "pob_2010", "fig3_empleo.png",
           "Cambio de PNC 2010-2022 (residuo, pp)", "Cambio del empleo registrado 2010-2022\n(residuo, pp)", b_emp, sel=SEL_EMP)
d = B.assign(y=B.dip_k_2013 - B.dip_k_2009, base=B.dip_k_2009, crec=B.dpto.map(PA[2013] - PA[2009]), w=B.positivos_2011)
binscatter(d, "y", "crec", [c for c in BASE if c != "pnc_2010"] + ["base"], "w", "fig4_voto.png",
           "Crecimiento de PNC 2009-2013 (residuo, pp)", "Cambio del voto al FdT a diputados 2009-2013\n(residuo, pp)", b_dip)

# ---- fig5: coeficientes
def ic(r):
    if "lo" in r.index and pd.notna(r.get("lo")): return r.b, r.lo, r.hi   # intervalo de wild bootstrap (Stata)
    g = r.G - 1
    return r.b, r.b - stats.t.ppf(0.975, g) * r.se, r.b + stats.t.ppf(0.975, g) * r.se
fig, axs = plt.subplots(1, 3, figsize=(9.8, 4.0), gridspec_kw={"width_ratios": [4, 5, 4]})
def panel(ax, filas, titulo):
    for i, (lab, r, col) in enumerate(filas):
        b, lo, hi = ic(r); ax.plot([lo, hi], [i, i], color=col, lw=1.6); ax.plot(b, i, "o", color=col, ms=5)
    ax.axvline(0, color="#777", lw=0.8); ax.set_yticks(range(len(filas))); ax.set_yticklabels([f[0] for f in filas], fontsize=8)
    ax.invert_yaxis(); ax.set_title(titulo, fontsize=9.5, loc="left"); ax.grid(axis="y", visible=False)
panel(axs[0], [("Principal 2010-22", S.loc["e2_principal"], NAVY), ("Placebo 2001-10", S.loc["e2_placebo"], "#888"),
               ("Con tendencia previa", S.loc["e2_tendencia"], NAVY), ("Con Bartik", S.loc["e2_bartik"], NAVY)],
      "A. Empleo registrado")
pr = [(f"{a0}-{a1}", S.loc[f"pres_{a0}_{a1}"], "#888" if a0 == 2003 else NAVY)
      for a0, a1 in [(2003, 2007), (2007, 2011), (2011, 2015), (2015, 2019), (2019, 2023)]]
panel(axs[1], [("Presidente " + l, r, c) for l, r, c in pr], "B. Voto presidencial al FdT")
dp = [(f"{a0}-{a1}", S.loc[f"dip_{a0}_{a1}"], NAVY) for a0, a1 in [(2005, 2009), (2009, 2013), (2013, 2017), (2017, 2021)]]
panel(axs[2], [("Diputados " + l, r, c) for l, r, c in dp], "C. Voto a diputados al FdT")
for ax in axs: ax.set_xlabel("Coeficiente de PNC (pp)", fontsize=8.5)
fig.tight_layout(); fig.savefig(O + "fig5_coeficientes.png", dpi=200); plt.close()

# ---- fig6: gobernador por provincia y elección
G = pd.read_csv("data/resultados_stata_gobernador.csv").rename(columns={"provincia": "_p", "nombre": "provincia"})   # do/pnc_robustez.do, sección D
G = G.sort_values(["pjfpv", "provincia", "a1"], ascending=[False, True, True]).reset_index(drop=True)
fig, ax = plt.subplots(figsize=(6.6, 7.0))
for i, r in G.iterrows():
    ax.plot(r.t, i, "o", color=NAVY if r.pjfpv else "#999999", ms=5)
ax.axvline(0, color="#777", lw=0.8)
for v in (-1.96, 1.96): ax.axvline(v, color="#bbb", lw=0.8, ls="--")
ax.set_yticks(range(len(G))); ax.set_yticklabels([f"{r.provincia} {r.a1}" for _, r in G.iterrows()], fontsize=7.5)
ax.invert_yaxis(); ax.grid(axis="y", visible=False); ax.set_xlim(-4, 4)
ax.set_xlabel("Estadístico t del crecimiento de PNC (controles elegidos)")
ax.plot([], [], "o", color=NAVY, label="Gobernador PJ-FpV"); ax.plot([], [], "o", color="#999999", label="Otros")
ax.legend(frameon=False, loc="lower right", fontsize=8)
fig.tight_layout(); fig.savefig(O + "fig6_gobernador.png", dpi=200); plt.close()
print("ok", b_emp, b_dip, len(G))


# ---- fig7: mecanismos del empleo
Dm = pd.read_csv("data/resultados_descomposicion_empleo.csv")
H = pd.read_csv("data/resultados_efecto_ingreso_hogar.csv")
fig, axs = plt.subplots(1, 2, figsize=(10.2, 3.9), gridspec_kw={"width_ratios": [5, 4]})
lab = {"formal": "Registrado", "ocup": "Total", "informal": "No registrado"}
filas = []
for per, pre, col in [("2010-2022", "d_", NAVY), ("placebo 2001-2010", "pre_", "#888")]:
    for v in ["formal", "ocup", "informal"]:
        r = S.loc[pre + v]
        filas.append((f"{lab[v]}, {'2010-22' if pre == 'd_' else '2001-10 (placebo)'}", r, col))
panel(axs[0], filas, "A. Empleo y crecimiento de las PNC, por departamento")
axs[0].set_xlabel("Puntos de empleo por punto de PNC", fontsize=8.5)
SM = pd.read_csv("data/resultados_stata_mecanismos.csv").set_index("analisis")   # do/pnc_robustez.do, sección C2
filas = []
for z, nom in [("z_ret08", "salario 2008"), ("z_c01", "composición 2001"), ("z_obs14", "salario 2014")]:
    for sfx, extra, col in [("", "", MAR), (" +NBI", ", con NBI", NAVY)]:
        r = SM.loc[f"gradiente {z}{sfx}"]
        filas.append((f"{nom}{extra}", r, col))
panel(axs[1], filas, "B. Pensionados: brecha de empleo\nno registrado por desvío estándar\ndel peso de la pensión")
axs[1].set_xlabel("Puntos porcentuales", fontsize=8.5)
fig.tight_layout(); fig.savefig(O + "fig7_mecanismos.png", dpi=200); plt.close()

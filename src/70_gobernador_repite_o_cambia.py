"""Gobernador: ¿el efecto del crecimiento de las PNC depende de que el candidato oficialista sea el mismo que
gobernaba (repite) o cambie el nombre?  Elecciones del PJ-FpV (16 provincia x elección, panel_gobernador.csv).
data/gobernadores_candidato.csv: codificación propia con fuentes periodísticas (ver nota de cada fila).
Con efectos fijos de provincia x elección, 'repite' queda absorbido: se estima la interacción crec x repite.
Errores por provincia y wild cluster bootstrap restringido (Webb, 9.999)."""
import numpy as np, pandas as pd
from scipy import stats
src = open("src/56_gobernador_pnc.py").read().split("G = pd.read_csv")[0]
ns = {}; exec(src, ns); ols, C01 = ns["ols"], ns["C01"]
pd.set_option("display.width", 250)

P = pd.read_csv("data/panel_gobernador.csv")
K = pd.read_csv("data/gobernadores_candidato.csv")
P = P[P.fpv == 1].merge(K[["prov", "a0", "a1", "repite", "ambiguo", "gano_fpv"]], on=["prov", "a0", "a1"], how="left")
assert P.repite.notna().all(), "faltan elecciones sin codificar"
P["fe"] = P.prov.astype(str) + "_" + P.a1.astype(str)
P["crec_rep"] = P.crec * P.repite
CTR = C01 + ["formal_2001"]
R = []
def corre(nombre, d, xs, ctl):
    r = ols(d, "y", xs, fe="fe", w="w")
    R.append(dict(muestra=nombre, regresor=xs[0], ctl="con controles" if ctl else "solo voto base", **r))
    return r

print("== Dpto-nivel: efecto de crec (pp de voto por punto de PNC), efectos fijos provincia x elección ==")
for etiq, d in [("todas (16)", P), ("sin Jujuy 2007-11 (ambigua)", P[P.ambiguo == 0]),
                ("sin Buenos Aires", P[P.prov != 6]), ("solo elecciones 2015", P[P.a1 == 2015]),
                ("sin 2003-07", P[P.a0 != 2003])]:
    for ctl in (False, True):
        xs0 = ["crec", "base"] + (CTR if ctl else [])
        for g, nm in [(1, "repite"), (0, "cambia el nombre")]:
            s = d[d.repite == g]
            if s.prov.nunique() >= 3 and len(s.fe.unique()) >= 2:
                corre(f"{etiq} | {nm}", s, xs0, ctl)
        # diferencia (interacción): coeficiente de crec_rep con crec incluido
        if d.repite.nunique() == 2:
            corre(f"{etiq} | diferencia repite - cambia", d, ["crec_rep", "crec", "base"] + (CTR if ctl else []), ctl)
R = pd.DataFrame(R)
print(R[["muestra", "ctl", "b", "se", "p", "p_wild", "n", "G"]].round(3).to_string(index=False))
R.to_csv("data/resultados_gobernador_repite.csv", index=False)

# ---------- meta-análisis con las regresiones por provincia y elección (src/64)
E = pd.read_csv("data/elecciones_provinciales/gobernador_por_eleccion.csv")
E = E[(E.regresor == "crec") & E.pjfpv].merge(K[["prov", "a0", "a1", "repite", "ambiguo", "gano_fpv"]], on=["prov", "a0", "a1"])
def dl(b, se):
    b, se = np.asarray(b), np.asarray(se); w = 1 / se ** 2; fe = (w * b).sum() / w.sum()
    Q = (w * (b - fe) ** 2).sum(); k = len(b)
    t2 = max(0, (Q - (k - 1)) / (w.sum() - (w ** 2).sum() / w.sum())) if k > 1 else 0
    wr = 1 / (se ** 2 + t2); m = (wr * b).sum() / wr.sum(); s = 1 / np.sqrt(wr.sum())
    return m, s
M = []
for modelo in E.modelo.unique():
    x = E[E.modelo == modelo]
    for etiq, s in [("todas", x), ("sin ambigua", x[x.ambiguo == 0]), ("sin Buenos Aires", x[x.prov != 6])]:
        mm = {}
        for g in (1, 0):
            z = s[s.repite == g]; m, se = dl(z.b, z.se); mm[g] = (m, se)
            M.append(dict(modelo=modelo, muestra=etiq, grupo="repite" if g else "cambia el nombre", k=len(z),
                          positivos=int((z.b > 0).sum()), media=m, se=se, p=2 * stats.norm.sf(abs(m / se))))
        d = mm[1][0] - mm[0][0]; sd = np.hypot(mm[1][1], mm[0][1])
        M.append(dict(modelo=modelo, muestra=etiq, grupo="diferencia (repite - cambia)", k=len(s), positivos=np.nan,
                      media=d, se=sd, p=2 * stats.norm.sf(abs(d / sd))))
M = pd.DataFrame(M); M.to_csv("data/resultados_gobernador_repite_meta.csv", index=False)
print("\n== Meta-análisis (efectos aleatorios) por grupo ==")
print(M.round(3).to_string(index=False))

# ---------- comparación dentro de la misma provincia (provincias con elecciones de ambos tipos)
print("\n== Dentro de la misma provincia: estimación cuando repite vs cuando cambia (modelo A) ==")
A = E[E.modelo.str.startswith("A")]
filas = []
for p, g in A.groupby("provincia"):
    if g.repite.nunique() == 2:
        r1, r0 = g[g.repite == 1], g[g.repite == 0]
        filas.append(dict(provincia=p, repite=", ".join(f"{a}({b:+.1f})" for a, b in zip(r1.a1, r1.b)),
                          cambia=", ".join(f"{a}({b:+.1f})" for a, b in zip(r0.a1, r0.b)),
                          prom_repite=r1.b.mean(), prom_cambia=r0.b.mean()))
print(pd.DataFrame(filas).round(2).to_string(index=False))
print("\n== Estimaciones por elección con la codificación (modelo A) ==")
print(A[["provincia", "a0", "a1", "repite", "gano_fpv", "b", "se", "p", "n"]].round(2).sort_values(["repite", "provincia", "a1"]).to_string(index=False))

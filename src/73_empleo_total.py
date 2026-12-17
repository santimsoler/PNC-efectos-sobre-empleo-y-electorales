"""Fuera del TP: PNC y empleo total (formal + informal) por departamento.
ocup_AAAA = ocupados 18-64 / población 18-64; informal_AAAA = (ocupados - registrados) / población 18-64.
Por construcción, d_formal = d_ocup - d_informal: el coeficiente del empleo registrado se reparte entre los dos.
Misma especificación que el empleo registrado (src/62): doble selección con LASSO, EF de provincia, pob 2010,
errores por provincia, wild bootstrap Webb 9.999."""
import numpy as np, pandas as pd
s62 = open("src/62_empleo_controles_seleccionados.py").read().split("R = []")[0]
ns = {}; exec(s62, ns); B, seleccion, ols, BASE = ns["B"], ns["seleccion"], ns["ols"], ns["BASE"]
for a in (2001, 2010, 2022):
    c = pd.read_stata(f"data/censo{a}_dpto_aglo.dta"); c["dpto"] = c.dpto.astype(int)
    g = c.groupby("dpto")[["pob18_64", "ocup18_64", "formal18_64"]].sum()
    g[f"ocup_{a}"] = 100 * g.ocup18_64 / g.pob18_64
    g[f"informal_{a}"] = 100 * (g.ocup18_64 - g.formal18_64) / g.pob18_64
    g[f"formalchk_{a}"] = 100 * g.formal18_64 / g.pob18_64
    B = B.drop(columns=[c for c in g.columns if c in B.columns and c.endswith(str(a))], errors="ignore")
    B["dpto"] = B.dpto.astype(int); B = B.merge(g[[f"ocup_{a}", f"informal_{a}", f"formalchk_{a}"]].reset_index(), on="dpto", how="left")
print("chequeo formal:", np.abs(B.formalchk_2010 - B.formal_2010).max().round(3), np.abs(B.formalchk_2022 - B.formal_2022).max().round(3))
for v in ("ocup", "informal"):
    B[f"d_{v}"] = B[f"{v}_2022"] - B[f"{v}_2010"]; B[f"pre_{v}"] = B[f"{v}_2010"] - B[f"{v}_2001"]
print(B[["ocup_2001", "ocup_2010", "ocup_2022", "informal_2010", "informal_2022", "formal_2010", "formal_2022"]]
      .apply(lambda s: np.average(s.dropna(), weights=B.loc[s.dropna().index, "pob_2010"])).round(1).to_string())
R = []
def corre(nom, y, trat, cand, pre=False):
    d = B.dropna(subset=[y, trat] + cand).copy()
    d, sel = seleccion(d, y, [trat], cand)
    r = ols(d, y, [trat] + sel, fe="prov", w="pob_2010")
    R.append(dict(analisis=nom, y=y, controles=", ".join(sel), **r))
    print(f"{nom:52s} {y:12s} b={r['b']:+.3f} se={r['se']:.3f} wild={r['p_wild']:.3f}  [{', '.join(sel)}]")
PRE = [c for c in BASE if not c.endswith("2010")]
for y, lev, pre in [("d_formal", "formal_2010", "pre_formal"), ("d_ocup", "ocup_2010", "pre_ocup"), ("d_informal", "informal_2010", "pre_informal")]:
    cand = BASE + ([lev] if lev not in BASE else [])
    corre("principal 2010-2022", y, "d_pnc", cand)
    corre("placebo 2001-2010", pre, "d_pnc", PRE + [lev.replace("2010", "2001")] if lev != "formal_2010" else PRE)
    corre("con tendencia 2001-2010 como candidata", y, "d_pnc", cand + [pre])
    corre("con Bartik como candidato", y, "d_pnc", cand + ["bart_formal_pp", "bart_ocup_pp"])
pd.DataFrame(R).to_csv("data/resultados_empleo_total.csv", index=False)

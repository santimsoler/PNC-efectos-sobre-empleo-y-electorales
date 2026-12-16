"""Empleo registrado y PNC con controles elegidos por doble selección con LASSO riguroso (especificación principal).

Para cada regresión se eligen los controles entre los candidatos (controles de 2001, niveles iniciales,
discapacidad, población y sus cuadrados) con src/59; efectos fijos de provincia, ponderado por población
de 2010, errores por provincia y wild cluster bootstrap (Webb, 9.999).
  1. Principal: cambio del empleo registrado 2010-2022 sobre el cambio de PNC.
  2. Placebo 2001-2010 (candidatos solo de 2001 y discapacidad; sin variables de 2010 que formen el resultado).
  3. Con la tendencia previa 2001-2010 como candidata.
  4. Exposición con todos los pensionados no contributivos.
  5. Con el shock de demanda censal (Bartik) como candidato.
  6. Pensiones a menores como medida de la intensidad local de otorgamiento.
  7. Por nivel educativo (empleo registrado sobre población 18-64 de cada grupo).
  8. Brecha baja educación - universitarios dentro del departamento (sobre población y sobre ocupados).
"""
import numpy as np, pandas as pd
src = open("src/56_gobernador_pnc.py").read().split("G = pd.read_csv")[0]
ns = {}; exec(src, ns); ols = ns["ols"]
s59 = open("src/59_seleccion_controles.py").read().split("def caso")[0].replace(
    'B = B.merge((PA[2013] - PA[2009]).rename("dp_0913"), left_on="dpto", right_index=True, how="left")', "")
ns2 = {}; exec(s59, ns2); lasso_riguroso, BASE = ns2["lasso_riguroso"], ns2["BASE"]

B = pd.read_stata("data/base_analisis.dta"); B["prov"] = B.dpto.astype(int) // 1000
B["log_pob"] = np.log(B.pob_2010)
B = B.merge(pd.read_csv("data/censo/bartik_dpto.csv")[["dpto", "bart_formal_pp", "bart_ocup_pp"]], on="dpto", how="left")
e = pd.read_csv("data/pnc_edades_dpto.csv"); e["dpto"] = np.where(e.dpto // 1000 == 2, 2000, e.dpto)
e = e.groupby("dpto").sum(numeric_only=True)
B = B.merge((100 * e.pnc6_17_2022 / e.pob6_17_2022 - 100 * e.pnc6_17_2010 / e.pob6_17_2010).rename("d_men"),
            left_on="dpto", right_index=True, how="left")
ed = pd.read_csv("data/censo/censo_educ_dpto.csv"); ed["dpto"] = np.where(ed.dpto // 1000 == 2, 2000, ed.dpto)
GR = {2010: {"baja": [1, 2, 3, 5], "media": [4, 6, 7, 9], "univ": [8]},
      2022: {"baja": [1, 2, 3, 4], "media": [5, 6, 7, 8], "univ": [9, 10, 11]}}
for k in ["baja", "media", "univ"]:
    for a in (2010, 2022):
        s = ed[(ed.anio == a) & ed.mni.isin(GR[a][k])].groupby("dpto")[["pob18_64", "ocup18_64", "formal18_64"]].sum()
        B = B.merge(pd.DataFrame({f"fp_{k}_{a}": 100 * s.formal18_64 / s.pob18_64,
                                  f"fo_{k}_{a}": 100 * s.formal18_64 / s.ocup18_64,
                                  f"n_{k}_{a}": s.pob18_64}), left_on="dpto", right_index=True, how="left")
    B[f"d_fp_{k}"] = B[f"fp_{k}_2022"] - B[f"fp_{k}_2010"]
    B[f"d_fo_{k}"] = B[f"fo_{k}_2022"] - B[f"fo_{k}_2010"]
for m in ["fp", "fo"]:
    B[f"brecha_{m}"] = B[f"d_{m}_baja"] - B[f"d_{m}_univ"]

def seleccion(d, y, trats, cand, w="pob_2010"):
    Z = d[cand].copy()
    for c in cand:
        Z[c + "^2"] = Z[c] ** 2
    cols = list(Z.columns); d = d.assign(**{c: Z[c] for c in cols})
    m = d[[y] + trats + cols].mul(d[w], axis=0).groupby(d.prov).transform("sum").div(
        d[w].groupby(d.prov).transform("sum"), axis=0)
    W = d[[y] + trats + cols] - m
    X = (W[cols] - W[cols].mean()) / W[cols].std().replace(0, 1)
    sw = np.sqrt(d[w] / d[w].mean()).values
    sel = set()
    for v in [y] + trats:
        msk = lasso_riguroso(X.values * sw[:, None], W[v].values * sw)
        sel |= {c for c, k in zip(cols, msk) if k}
    return d, sorted(sel)

R = []
def corre(nombre, y, t, cand, filtro=None, w="pob_2010"):
    d = B.dropna(subset=[y, t, w] + cand)
    if filtro is not None:
        d = d[filtro(d)]
    d, sel = seleccion(d.copy(), y, [t], cand, w)
    r = ols(d, y, [t] + sel, fe="prov", w=w)
    R.append(dict(analisis=nombre, regresor=t, controles=", ".join(sel), **r))
    print(f"{nombre:58s} b={r['b']:+.3f} se={r['se']:.3f} p={r['p']:.3f} wild={r['p_wild']:.3f} n={r['n']}  [{', '.join(sel)}]")

C2001 = ["nbi01", "edu01", "agro01", "pub01", "rural01", "formal_2001", "disc_2010", "log_pob"]
corre("1. Principal 2010-2022", "d_formal", "d_pnc", BASE)
corre("2. Placebo 2001-2010", "pre_formal", "d_pnc", C2001)
corre("3. Con tendencia previa como candidata", "d_formal", "d_pnc", BASE + ["pre_formal"])
corre("4. Todos los pensionados no contributivos", "d_formal", "d_pnct", [c if c != "pnc_2010" else "pnct_2010" for c in BASE])
corre("5. Con Bartik censal como candidato", "d_formal", "d_pnc", BASE + ["bart_formal_pp", "bart_ocup_pp"])
corre("6. Pensiones a menores (6-17) como exposición", "d_formal", "d_men", BASE)
for k, lab in [("baja", "hasta secundario incompleto"), ("media", "secundario completo a univ. incompleto"),
               ("univ", "universitario completo")]:
    corre(f"7. Educación {lab} (sobre población)", f"d_fp_{k}", "d_pnc", BASE + [f"fp_{k}_2010"],
          filtro=lambda d, k=k: d[f"n_{k}_2010"] >= 200)
corre("8. Brecha baja - universitarios (sobre población)", "brecha_fp", "d_pnc", BASE + ["fp_baja_2010", "fp_univ_2010"],
      filtro=lambda d: d.n_univ_2010 >= 200)
corre("8. Brecha baja - universitarios (sobre ocupados)", "brecha_fo", "d_pnc", BASE + ["fo_baja_2010", "fo_univ_2010"],
      filtro=lambda d: d.n_univ_2010 >= 200)
pd.DataFrame(R).to_csv("data/resultados_empleo_controles_seleccionados.csv", index=False)

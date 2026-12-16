"""Pregunta 1 con la medida de dificultad corregida.

La «discapacidad» del censo 2010 (alguna dificultad o limitación permanente, 18-59) incluye a quienes ya cobraban
la PNC por invalidez en 2010, que casi con seguridad declaran la dificultad. Regresar las PNC sobre esa medida es en
parte regresar las pensiones sobre sí mismas. Medida principal (dif_sinpen): con dificultad y sin jubilación ni pensión, de los microdatos del censo 2010
(src/46). Alternativa (dif_neta = disc_2010 - pnc_2010): resta a todos los pensionados de 2010.

Salida: data/resultados_q1_dificultad.csv (coeficientes por desvío estándar; EF de provincia, pob 2010, errores por
provincia, wild cluster bootstrap Webb 9.999). También: empleo principal con dificultad_neta entre los candidatos.
"""
import numpy as np, pandas as pd
s61 = open("src/61_stock_crecimiento_voto.py").read().split("R = []")[0]
ns = {}; exec(s61, ns); doble_seleccion, B, ols = ns["doble_seleccion"], ns["B"], ns["ols"]
pd.set_option("display.width", 250)

d0 = B.copy(); d0["w"] = d0.pob_2010
d0["dif_neta"] = d0.disc_2010 - d0.pnc_2010
D = pd.read_stata("data/discapacidad_dpto.dta"); D["dpto"] = D.dpto.astype(int)
D["dif_sinpen"] = 100 * D.disc_sinpen18_59 / D.pob18_59_10   # microdatos: con dificultad y sin jubilación ni pensión
d0["dpto"] = d0.dpto.astype(int); d0 = d0.merge(D[["dpto", "dif_sinpen"]], on="dpto", how="left")
print("dptos sin dif_sinpen:", d0.dif_sinpen.isna().sum(), "| corr sinpen-neta", round(d0[["dif_sinpen","dif_neta"]].corr().iloc[0,1],3))
print(f"corr(sin pensión, NBI) = {d0[['dif_sinpen','nbi01']].corr().iloc[0,1]:.2f}; corr(neta, NBI) = {d0[['dif_neta','nbi01']].corr().iloc[0,1]:.2f}; "
      f"corr(dificultad original, NBI) = {d0[['disc_2010','nbi01']].corr().iloc[0,1]:.2f}")
for c in ["disc_2010", "dif_neta", "dif_sinpen", "nbi01", "disc617"]:
    d0[c + "_z"] = (d0[c] - d0[c].mean()) / d0[c].std()
C01 = ["edu01", "agro01", "pub01", "rural01", "formal_2001", "log_pob"]
R = []
def fila(y, nom, dif, espec, d, ctrl):
    for t, o in [(dif, "nbi01_z"), ("nbi01_z", dif)]:
        r = ols(d, "y", [t, o] + ctrl, fe="prov", w="w")
        R.append(dict(resultado=nom, medida=dif, espec=espec, regresor=t, controles=", ".join(ctrl), **r))

for y, nom, cand in [("pnc_2022", "nivel 2022", C01), ("d_pnc", "aumento 2010-22", C01 + ["pnc_2010"])]:
    for dif in ["dif_sinpen_z", "dif_neta_z", "disc_2010_z"]:
        d = d0.assign(y=d0[y]).dropna(subset=["y", dif, "nbi01_z", "w"] + cand)
        dd, sel = doble_seleccion(d, "y", [dif, "nbi01_z"], cand, "w", "prov")
        fila(y, nom, dif, "LASSO", dd, sel)
        fila(y, nom, dif, "controles fijos 2001", d, cand)
        fila(y, nom, dif, "sin controles", d, [])
# menores 6-17: nivel 2022 (no hay contaminación comparable: se usa la dificultad 6-17 tal cual)
d = d0.assign(y=d0.pnc617_22).dropna(subset=["y", "disc617_z", "nbi01_z", "w"] + C01)
fila("pnc617_22", "menores 6-17, nivel 2022", "disc617_z", "controles fijos 2001", d, C01)
R = pd.DataFrame(R)
R.to_csv("data/resultados_q1_dificultad.csv", index=False)
print(R[["resultado", "medida", "espec", "regresor", "b", "se", "p", "p_wild", "n"]].round(3).to_string(index=False))
print(R[R.espec == "LASSO"][["resultado", "medida", "controles"]].drop_duplicates().to_string(index=False))

# ---- empleo principal con la dificultad neta entre los candidatos (robustez)
s62 = open("src/62_empleo_controles_seleccionados.py").read().split("R = []")[0]
n2 = {}; exec(s62, n2); E, seleccion, BASE = n2["B"], n2["seleccion"], n2["BASE"]
E["dpto"] = E.dpto.astype(int); E = E.merge(D[["dpto", "dif_sinpen"]], on="dpto", how="left")
cand = [c if c != "disc_2010" else "dif_sinpen" for c in BASE]
d = E.dropna(subset=["d_formal", "d_pnc"] + cand).copy()
d, sel = seleccion(d, "d_formal", ["d_pnc"], cand)
r = ols(d, "d_formal", ["d_pnc"] + sel, fe="prov", w="pob_2010")
pd.DataFrame([dict(analisis="Empleo 2010-22 con dificultad sin pensión entre candidatos", controles=", ".join(sel), **r)]).to_csv(
    "data/resultados_empleo_dificultad_sin_pension.csv", index=False)
print(f"\nEmpleo con dificultad sin pensión: b={r['b']:+.3f} se={r['se']:.3f} p={r['p']:.3f} wild={r['p_wild']:.3f} [{', '.join(sel)}]")

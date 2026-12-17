"""Salario local por departamento 2007-2013 retropolado desde el ancla de 2014.

Insumos: salario mediano registrado por departamento 2014-2023 (CEP XXI, SIPA, por residencia;
data/salarios/salario_mediano_dpto_anual.csv); salario promedio del sector privado por provincia y letra
2007-2023 (CEP XXI, por ubicación del establecimiento; data/salarios/salario_provincia_letra_privado_anual.csv);
empleo registrado de 18-64 por departamento y letra del censo 2010 (data/censo/censo_rama2010_dpto.csv).

Índice sectorial: I_dt = sum_s theta_ds * w_{p(d),s,t}, con theta = participación de la letra s en el empleo registrado
del departamento (letras que la serie provincial cubre: A-N, P-S; sin administración pública, hogares ni sin dato).
Prima local fija: pi_d = w_d,2014 / I_d,2014.  Retropolación: w_dt = pi_d * I_dt.
Salario relativo: w_rel_dt = w_dt / mediana de los departamentos en el año t (el valor de la pensión se cancela).
Validación hacia adelante: con la prima de 2014 se predice 2015-2023 y se compara con el salario observado, frente a
la alternativa ingenua de suponer que el salario relativo no cambia.
Salida: data/salarios/salario_relativo_dpto_2007_2023.csv
"""
import numpy as np, pandas as pd
from scipy.stats import spearmanr
PROV = {"CAPITAL FEDERAL": 2, "BUENOS AIRES": 6, "CATAMARCA": 10, "CORDOBA": 14, "CORRIENTES": 18, "CHACO": 22,
        "CHUBUT": 26, "ENTRE RIOS": 30, "FORMOSA": 34, "JUJUY": 38, "LA PAMPA": 42, "LA RIOJA": 46, "MENDOZA": 50,
        "MISIONES": 54, "NEUQUEN": 58, "RIO NEGRO": 62, "SALTA": 66, "SAN JUAN": 70, "SAN LUIS": 74, "SANTA CRUZ": 78,
        "SANTA FE": 82, "SANTIAGO DEL ESTERO": 86, "TUCUMAN": 90, "TIERRA DEL FUEGO": 94}
LETRAS = list("ABCDEFGHIJKLMN") + list("PQRS")

S = pd.read_csv("data/salarios/salario_provincia_letra_privado_anual.csv")
S["prov"] = S.zona_prov.map(PROV); assert S.prov.notna().all()
S = S[S.letra.isin(LETRAS)].pivot_table(index=["prov", "anio"], columns="letra", values="w_mean")
# provincia-letra sin dato en algún año: se completa con el salario nacional de la letra (promedio simple de provincias)
nac = S.groupby(level="anio").mean()
S = S.apply(lambda col: col.fillna(nac[col.name].reindex(S.index.get_level_values("anio")).set_axis(S.index)))

C = pd.read_csv("data/censo/censo_rama2010_dpto.csv", dtype={"rama": str})
C["dpto"] = np.where(C.dpto // 1000 == 2, 2000, C.dpto)
C = C[C.rama.isin(LETRAS)].pivot_table(index="dpto", columns="rama", values="formal18_64", aggfunc="sum", fill_value=0)
C = C.reindex(columns=LETRAS, fill_value=0)
theta = C.div(C.sum(axis=1), axis=0)

anios = sorted(S.index.get_level_values("anio").unique())
I = pd.DataFrame({a: [(theta.loc[d] * S.loc[(d // 1000, a)]).sum() for d in theta.index] for a in anios}, index=theta.index)

W = pd.read_csv("data/salarios/salario_mediano_dpto_anual.csv"); W["dpto"] = W.dpto.astype(int); W = W.set_index("dpto")
comun = I.index.intersection(W.index[W.w_med_2014.notna()])
print("departamentos con ancla 2014 e índice sectorial:", len(comun))
pi = W.loc[comun, "w_med_2014"] / I.loc[comun, 2014]
print("prima local 2014 (percentiles 5-50-95):", pi.quantile([.05, .5, .95]).round(2).tolist())

pred = I.loc[comun].mul(pi, axis=0)
rel = lambda df: df.div(df.median(axis=0), axis=1)
pred_rel = rel(pred)

# ---- validación hacia adelante
print("\nValidación 2015-2023: correlación (log) con el salario relativo observado")
filas = []
for a in range(2015, 2024):
    obs = np.log(W.loc[comun, f"w_rel_{a}"]); ok = obs.notna()
    p = np.log(pred_rel.loc[comun, a]); n0 = np.log(W.loc[comun, "w_rel_2014"])
    d_obs, d_p, d_n = obs[ok] - n0[ok], p[ok] - n0[ok], 0
    filas.append(dict(anio=a, corr_retropolado=np.corrcoef(p[ok], obs[ok])[0, 1], corr_ingenuo=np.corrcoef(n0[ok], obs[ok])[0, 1],
                      spearman_retropolado=spearmanr(p[ok], obs[ok])[0], spearman_ingenuo=spearmanr(n0[ok], obs[ok])[0],
                      corr_cambios=np.corrcoef(d_p, d_obs)[0, 1],
                      ecm_retropolado=np.sqrt(((p[ok] - obs[ok]) ** 2).mean()), ecm_ingenuo=np.sqrt(((n0[ok] - obs[ok]) ** 2).mean())))
V = pd.DataFrame(filas); print(V.round(3).to_string(index=False))
V.to_csv("data/salarios/validacion_retropolacion.csv", index=False)

# ---- serie final: retropolada 2007-2013, observada desde 2014
out = pd.DataFrame(index=comun)
for a in anios:
    out[f"w_rel_{a}"] = pred_rel.loc[comun, a] if a < 2014 else W.loc[comun, f"w_rel_{a}"]
out["w_rel_2014_obs"] = W.loc[comun, "w_rel_2014"]
out["prima_2014"] = pi
print("\nPersistencia hacia atrás del orden (Spearman con 2014 observado):",
      {a: round(spearmanr(out[f"w_rel_{a}"], out.w_rel_2014_obs)[0], 2) for a in range(2007, 2014)})
out.reset_index().rename(columns={"index": "dpto"}).to_csv("data/salarios/salario_relativo_dpto_2007_2023.csv", index=False)

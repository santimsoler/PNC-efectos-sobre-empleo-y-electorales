"""PNC por invalidez por departamento y año, 2003-2023 (aproximación).

El censo da la proporción de PNC (18-59) por departamento solo en 2010 y 2022. Para medir la expansión de cada
departamento en el período de cada elección se combina con la serie anual provincial (src/52):
  t <= 2010:        pnc_d,t = pnc_d,2010 * I_p,t / I_p,2010
  2010 < t <= 2023: pnc_d,t = pnc_d,2010 + (pnc_d,2022 - pnc_d,2010) * (I_p,t - I_p,2010) / (I_p,2022 - I_p,2010)
donde I_p,t son las PNC por invalidez por 100 habitantes de la provincia. Supuesto: dentro de cada provincia,
cada departamento sigue el calendario de la provincia (antes de 2010 crece en proporción a su nivel de 2010;
entre 2010 y 2022 recorre su propio cambio censal al ritmo de la provincia). No hay datos públicos de PNC por
departamento y año que permitan evitar este supuesto.
Total nacional de PNC por invalidez: Mareño Sempertegui y Britos (2020) para 2003-2015; 2023 = 1.208.487
(Boletín Estadístico de la Seguridad Social); 2016-2022 interpolado linealmente.
Salida: data/pnc_departamento_anual.csv
"""
import numpy as np, pandas as pd

D = "data/"
SER = {2003: 80593, 2004: 89407, 2005: 123458, 2006: 154694, 2007: 201477, 2008: 264311, 2009: 372715,
       2010: 504946, 2011: 654735, 2012: 795775, 2013: 917394, 2014: 1018165, 2015: 1058835, 2023: 1208487}
for a in range(2016, 2023):
    SER[a] = SER[2015] + (SER[2023] - SER[2015]) * (a - 2015) / 8

def prov_pob(f):
    d = pd.read_stata(D + f); d["prov_id"] = d.dpto.astype(int) // 1000
    return d.groupby("prov_id").pob.sum()
p01, p10, p22 = prov_pob("censo2001_dpto_aglo.dta"), prov_pob("censo2010_dpto_aglo.dta"), prov_pob("censo2022_dpto_aglo.dta")
def pob(a):
    if a <= 2010: w = (a - 2001) / 9; return np.exp((1 - w) * np.log(p01) + w * np.log(p10))
    w = (a - 2010) / 12; return np.exp((1 - w) * np.log(p10) + w * np.log(p22))

s = pd.read_csv(D + "pnc_invalidez_provincias_anual.csv")
I = {a: 100 * s[s.anio == a].set_index("prov_id").share_invalidez * SER[a] / pob(a) for a in range(2003, 2024)}
I = pd.DataFrame(I)                                              # provincia x año

b = pd.read_stata(D + "base_analisis.dta")[["dpto", "pnc_2010", "pnc_2022"]]
b["prov_id"] = b.dpto.astype(int) // 1000
filas = []
for _, r in b.iterrows():
    Ip = I.loc[r.prov_id]
    for a in range(2003, 2024):
        if a <= 2010:
            v = r.pnc_2010 * Ip[a] / Ip[2010]
        else:
            v = r.pnc_2010 + (r.pnc_2022 - r.pnc_2010) * (Ip[a] - Ip[2010]) / (Ip[2022] - Ip[2010])
        filas.append((int(r.dpto), a, v))
out = pd.DataFrame(filas, columns=["dpto", "anio", "pnc"])
out.to_csv(D + "pnc_departamento_anual.csv", index=False)
print(out.pivot(index="dpto", columns="anio", values="pnc").describe().T[["mean", "std"]].round(2).to_string())

"""
PNC por invalidez por provincia y año, 2003-2023, a partir de la ejecución presupuestaria.

Entrada:
  data/presupuesto/pnc_gasto_largo.csv  (extracción del programa de PNC de los archivos
      credito-anual-AAAA.zip de la Subsecretaría de Presupuesto)
  data/pnc_invalidez_provincias_2006.csv (Cuenta de Inversión 2006)
  data/censo2010_dpto_aglo.dta, data/censo2022_dpto_aglo.dta (validación)

Método
  2018-2023: gasto observado de ANDIS, actividad 40 (PNC por invalidez); se excluyen
             coordinación (act. 1) y subsidios/refuerzos (act. 2 de 2022-2023).
  2003-2017: el programa 23 de Desarrollo Social no separa la invalidez de las otras PNC
             (vejez, madres de 7 hijos, graciables, leyes especiales). Para cada provincia
             se calcula su peso relativo de invalidez r = (inv_p / total_p) / (inv / total)
             en dos anclajes: 2006 (beneficiarios de la Cuenta de Inversión sobre el gasto
             total) y 2019 (ANDIS sobre ANDIS + ANSES). r se mantiene en el valor de 2006
             antes de ese año y se interpola linealmente entre 2006 y 2019.
  Calidad: en 2017 el gasto de ANSES figura todo en CABA y se reparte como el de Desarrollo
             Social; la distribución de 2005, 2006, 2011 y 2013 es anómala y se interpola.
             La proporción de cada provincia en las PNC por invalidez del país es
             r_pt * total_pt / sum_q(r_qt * total_qt). El haber se cancela porque es igual
             en todas las provincias en un mismo año.
  Beneficiarios: proporción x total nacional (Mareño Sempertegui y Britos, 2020), 2003-2015.
"""
import re, unicodedata
import numpy as np
import pandas as pd

D = "data/"
PROV = {2: "CABA", 6: "Buenos Aires", 10: "Catamarca", 14: "Córdoba", 18: "Corrientes", 22: "Chaco",
        26: "Chubut", 30: "Entre Ríos", 34: "Formosa", 38: "Jujuy", 42: "La Pampa", 46: "La Rioja",
        50: "Mendoza", 54: "Misiones", 58: "Neuquén", 62: "Río Negro", 66: "Salta", 70: "San Juan",
        74: "San Luis", 78: "Santa Cruz", 82: "Santa Fe", 86: "Santiago del Estero", 90: "Tucumán",
        94: "Tierra del Fuego"}
SER = {2003: 80593, 2004: 89407, 2005: 123458, 2006: 154694, 2007: 201477, 2008: 264311,
       2009: 372715, 2010: 504946, 2011: 654735, 2012: 795775, 2013: 917394, 2014: 1018165,
       2015: 1058835}


def norm(s):
    s = unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode().upper()
    return re.sub(r"\s+", " ", s).strip()


df = pd.read_csv(D + "presupuesto/pnc_gasto_largo.csv")
df = df[df["inciso_desc"].map(norm).str.contains("TRANSFER")].copy()
serv = df["servicio_desc"].map(norm)
act = df["actividad_id"].astype(int)
df["tipo"] = None
df.loc[serv.str.contains("DESARROLLO SOCIAL") & (act == 2), "tipo"] = "mixto"
df.loc[serv.str.contains("SEGURIDAD SOCIAL") & (df["programa_id"] == 31) & act.isin([1, 41, 42]), "tipo"] = "otras"
df.loc[serv.str.contains("DISCAPACIDAD") & (act == 40), "tipo"] = "invalidez"
df = df[df["tipo"].notna()]

# lo no asignado a provincias (códigos 96-99) se prorratea; en estos datos es prácticamente nulo
na = df[df["ug"] >= 96].groupby(["anio", "tipo"])["credito_devengado"].sum()
df = df[df["ug"].isin(PROV.keys())].copy()
df["prov_id"] = df["ug"].astype(int)
g = df.pivot_table(index=["anio", "prov_id"], columns="tipo", values="credito_devengado",
                   aggfunc="sum", fill_value=0.0).reset_index()
for c in ["mixto", "otras", "invalidez"]:
    if c not in g:
        g[c] = 0.0
for (a, t), v in na.items():
    m = g["anio"] == a
    g.loc[m, t] += v * g.loc[m, t] / g.loc[m, t].sum()
g["total"] = g[["mixto", "otras", "invalidez"]].sum(axis=1)

# --- calidad de la imputación geográfica
# 2017: ANSES imputa todo su gasto a CABA -> se reparte como el gasto de Desarrollo Social de ese año.
m17 = g["anio"] == 2017
anses17 = g.loc[m17, "otras"].sum()
g.loc[m17, "otras"] = anses17 * g.loc[m17, "mixto"] / g.loc[m17, "mixto"].sum()
g["total"] = g[["mixto", "otras", "invalidez"]].sum(axis=1)
# Años con distribución provincial anómala: 2005 repite exactamente 2004, 2006 y 2011 tienen
# saltos que se revierten al año siguiente, 2013 casi repite 2012. Su distribución se reemplaza
# por la interpolación lineal entre los años limpios vecinos (el total nacional del año se mantiene).
ANOMALOS = [2005, 2006, 2011, 2013]
sh = g.pivot(index="anio", columns="prov_id", values="total")
tot = sh.sum(axis=1)
sh = sh.div(tot, axis=0)
sh.loc[ANOMALOS] = np.nan
sh = sh.interpolate(axis=0)
g = g.merge(sh.mul(tot, axis=0).stack().rename("total_corr").reset_index(), on=["anio", "prov_id"])
g["total_obs"] = g["total"]
g["total"] = np.where(g["anio"].isin(ANOMALOS), g["total_corr"], g["total"])

# anclajes
c06 = pd.read_csv(D + "pnc_invalidez_provincias_2006.csv").rename(columns={"prov": "prov_id"})
a06 = g[g.anio == 2006].merge(c06[["prov_id", "pnc_invalidez_2006"]], on="prov_id")
r06 = (a06["pnc_invalidez_2006"] / a06["total"]) / (a06["pnc_invalidez_2006"].sum() / a06["total"].sum())
r06.index = a06["prov_id"]
a19 = g[g.anio == 2019].set_index("prov_id")
r19 = (a19["invalidez"] / a19["total"]) / (a19["invalidez"].sum() / a19["total"].sum())

filas = []
for a in range(2003, 2024):
    ga = g[g.anio == a].set_index("prov_id")
    if a >= 2018:
        peso = ga["invalidez"]
        metodo = "observado"
    else:
        w = min(max((a - 2006) / (2019 - 2006), 0.0), 1.0)
        r = (1 - w) * r06 + w * r19
        peso = r.reindex(ga.index) * ga["total"]
        metodo = "estimado"
    sh = peso / peso.sum()
    for p in ga.index:
        filas.append(dict(anio=a, prov_id=p, provincia=PROV[p], gasto_total_pnc=ga.loc[p, "total"],
                          gasto_total_pnc_obs=ga.loc[p, "total_obs"], interpolado=a in ANOMALOS,
                          gasto_invalidez=ga.loc[p, "invalidez"] if a >= 2018 else np.nan,
                          share_invalidez=sh.loc[p],
                          pnc_invalidez=sh.loc[p] * SER[a] if a in SER else np.nan,
                          metodo=metodo))
out = pd.DataFrame(filas)
out.to_csv(D + "pnc_invalidez_provincias_anual.csv", index=False)

# validación con los censos: proporción de cada provincia en las PNC 18-59 sin madres de 7 hijos
val = []
for anio, f in [(2010, "censo2010_dpto_aglo.dta"), (2022, "censo2022_dpto_aglo.dta")]:
    c = pd.read_stata(D + f)
    c["prov_id"] = (c["dpto"].astype(int) // 1000)
    c = c.groupby("prov_id")[["pnc18_59", "pnc_m7_18_59"]].sum()
    c["censo"] = (c["pnc18_59"] - c["pnc_m7_18_59"])
    c["censo"] /= c["censo"].sum()
    e = out[out.anio == anio].set_index("prov_id")["share_invalidez"]
    v = c[["censo"]].join(e.rename("presupuesto"), how="inner")
    v["anio"] = anio
    val.append(v.reset_index())
val = pd.concat(val)
val.to_csv(D + "presupuesto/validacion_censo.csv", index=False)

if __name__ == "__main__":
    pd.set_option("display.width", 200)
    print("r 2006 y 2019:\n", pd.DataFrame({"r06": r06, "r19": r19}).rename(index=PROV).round(2))
    for a, v in val.groupby("anio"):
        print(a, "correlación censo-presupuesto:", round(v["censo"].corr(v["presupuesto"]), 3))
    print(out.pivot(index="provincia", columns="anio", values="share_invalidez").mul(100).round(1).to_string())

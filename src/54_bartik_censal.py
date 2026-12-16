"""Shock de demanda tipo Bartik por departamento con los censos 2010 y 2022.
Composición por rama (letras CIIU rev.4 agrupadas en 9 grandes sectores) de ocupados y de ocupados con empleo registrado de 18-64 en 2010,
multiplicada por el crecimiento nacional de cada rama 2010-2022 sin el propio departamento.
2022 tiene ~25% de ocupados sin rama: se reparten en proporción a las ramas codificadas de cada departamento.
Salida: data/censo/bartik_dpto.csv (bart_formal_pp y bart_ocup_pp: cambio predicho, en puntos de la población 18-64)."""
import string, numpy as np, pandas as pd
R = "data/censo/"
COD = list(string.ascii_uppercase[:21])
# Grandes sectores: las letras sueltas cambian mucho entre 2010 y 2022 por diferencias de codificación
# (p. ej. N -51%, O -24%, F +90%); agregando se atenúa la reclasificación entre letras vecinas.
GRAN = {"A": "primario", "B": "primario", "C": "industria", "D": "industria", "E": "industria",
        "F": "construccion", "G": "comercio", "I": "comercio", "H": "transporte_com", "J": "transporte_com",
        "K": "empresas", "L": "empresas", "M": "empresas", "N": "empresas",
        "O": "estado_educ_salud", "P": "estado_educ_salud", "Q": "estado_educ_salud",
        "R": "personales_hogares", "S": "personales_hogares", "T": "personales_hogares", "U": "personales_hogares"}
a = pd.read_csv(R + "censo_rama2010_dpto.csv", dtype={"rama": str})
b = pd.read_csv(R + "censo_rama_dpto.csv"); b = b[b.anio == 2022].copy()
b["rama"] = b.rama.map({i + 1: c for i, c in enumerate(COD)}).fillna("Z")
def ancho(d, v):
    d = d.assign(dpto=np.where(d.dpto // 1000 == 2, 2000, d.dpto))
    return d.pivot_table(index="dpto", columns="rama", values=v, aggfunc="sum", fill_value=0)
out = {}
for v, nom in [("ocup18_64", "bart_ocup"), ("formal18_64", "bart_formal")]:
    A, B = ancho(a, v), ancho(b, v)
    B = B[COD].mul(B.sum(axis=1) / B[COD].sum(axis=1), axis=0)      # reparte lo no codificado
    A = A.reindex(columns=COD, fill_value=0)
    A, B = A.T.groupby(GRAN).sum().T, B.T.groupby(GRAN).sum().T
    idx = A.index.intersection(B.index); A, B = A.loc[idx], B.loc[idx]
    N10, N22 = A.sum(), B.sum()
    print(v, "crecimiento nacional por rama 2010-2022 (%):\n", (100 * (N22 / N10 - 1)).round(1).to_string())
    g = (N22 - B) / (N10 - A) - 1                                        # sin el propio departamento
    out[nom] = (A * g).sum(axis=1)
pob = pd.read_csv(R + "censo_educ_dpto.csv")
pob = pob[pob.anio == 2010].assign(dpto=lambda d: np.where(d.dpto // 1000 == 2, 2000, d.dpto)).groupby("dpto").pob18_64.sum()
BT = pd.DataFrame(out)
BT["bart_formal_pp"] = 100 * BT.bart_formal / pob
BT["bart_ocup_pp"] = 100 * BT.bart_ocup / pob
BT.to_csv(R + "bartik_dpto.csv")
print(BT.describe().round(2))

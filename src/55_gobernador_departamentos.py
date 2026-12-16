"""Voto a gobernador por departamento, lista alineada con el gobierno nacional (FpV / FdT).

Fuente: Datina (github.com/germanargsmart/datina), datos/manual/mesas_jurisdiccion_departamentos.csv,
licencia CC BY 4.0; compila escrutinios de tribunales electorales provinciales y planillas de la DINE.
Se usan las provincias y años con resultados por departamento entre 2003 y 2019 y una lista claramente
alineada con el FpV/FdT. Quedan afuera Córdoba (el PJ provincial no estuvo alineado), La Rioja 2007 y
San Luis (dos listas peronistas enfrentadas), CABA (una sola unidad en el análisis) y las provincias sin
datos por departamento en el período (Formosa, Santiago del Estero, Misiones antes de 2015, Catamarca).
Corrientes 2009: se suman las dos listas alineadas con el gobierno nacional (Frente de Todos y Frente
Correntinos por el Cambio).
"""
import pandas as pd
import numpy as np

ALINEADA = {
    (6, 2003): ["Partido Justicialista"], (6, 2007): ["Frente para la Victoria"], (6, 2011): ["Frente para la Victoria"],
    (6, 2015): ["Alianza Frente para la Victoria"], (6, 2019): ["Frente de Todos"],
    (18, 2009): ["Frente de Todos", "Frente Correntinos por el Cambio"], (18, 2013): ["Frente para la Victoria"],
    (18, 2017): ["Frente Corrientes Podemos Más"],
    (22, 2011): ["Alianza Frente Chaco Merece Más"], (22, 2015): ["Frente Chaco Merece Más"], (22, 2019): ["Frente Chaqueño"],
    (30, 2011): ["Frente Justicialista para la Victoria"], (30, 2015): ["Frente para la Victoria"],
    (30, 2019): ["Frente Justicialista Creer Entre Ríos"],
    (38, 2003): ["Partido Justicialista"], (38, 2007): ["Alianza Frente para la Victoria"], (38, 2011): ["Frente para la Victoria"],
    (38, 2015): ["Frente para la Victoria"],
    (42, 2007): ["Justicialista"], (42, 2011): ["Partido Justicialista"],
    (50, 2003): ["Alianza Frente Partido Justicialista Compromiso con Mendoza"], (50, 2007): ["Justicialista"],
    (50, 2011): ["Frente para la Victoria"], (50, 2015): ["Frente para la Victoria"],
    (58, 2003): ["Justicialista"], (58, 2007): ["Concertación Neuquina para la Victoria"],
    (66, 2011): ["Frente Justicialista Renovador de la Victoria"], (66, 2015): ["Frente Justicialista Renovador para la Victoria"],
    (66, 2019): ["Frente de Todos"],
    (70, 2003): ["Alianza Frente para la Victoria"], (70, 2007): ["Frente para la Victoria"], (70, 2011): ["Frente para la Victoria"],
    (82, 2003): ["Partido Justicialista"], (82, 2007): ["Frente para la Victoria"], (82, 2011): ["Frente Santa Fe para Todos"],
    (82, 2015): ["Frente Justicialista para la Victoria"], (82, 2019): ["Juntos"],
    (90, 2003): ["Frente Fundacional"], (90, 2007): ["Alianza Frente para la Victoria"], (90, 2015): ["Alianza Frente para la Victoria"],
    (90, 2019): ["Frente Justicialista por Tucumán"],
}

d = pd.read_csv("data/elecciones_provinciales/datina_gobernador_departamentos.csv")
d = d[(d.cargo == "gobernador") & (d.vuelta == "general")]
filas = []
for (p, a), g in d.groupby(["codigo_indec", "anio"]):
    if (p, a) not in ALINEADA:
        continue
    listas = ALINEADA[(p, a)]
    faltan = [l for l in listas if not any(g.lista.str.startswith(l[:40]))]
    assert not faltan, (p, a, faltan)
    g = g.assign(al=g.lista.map(lambda s: any(s.startswith(l[:40]) for l in listas)))
    t = g.groupby("codigo_departamento").apply(
        lambda x: pd.Series({"gob_al": 100 * x.loc[x.al, "votos"].sum() / x.votos.sum(), "gob_pos": x.votos.sum()}))
    t["prov"], t["anio"] = p, a
    filas.append(t.reset_index())
G = pd.concat(filas)
G["dpto"] = pd.to_numeric(G.codigo_departamento, errors="coerce").astype("Int64")
G = G.dropna(subset=["dpto"])
G.to_csv("data/elecciones_provinciales/gobernador_alineado_dpto.csv", index=False)
print(G.groupby(["prov", "anio"]).agg(n=("dpto", "size"), voto=("gob_al", "mean")).round(1).to_string())

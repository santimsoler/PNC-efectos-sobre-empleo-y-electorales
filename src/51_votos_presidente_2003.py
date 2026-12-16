# -*- coding: utf-8 -*-
"""Voto presidencial al Frente para la Victoria por departamento, eleccion de 2003 (para el placebo 2003-2007).

Fuente: escrutinios provisorios de la DINE por mesa, repositorio PoliticaArgentina/data_warehouse
  https://github.com/PoliticaArgentina/data_warehouse/blob/master/electorAr/data/escrutinios_provisorios/arg_presi_gral2003.csv
  (guardarlo en data/elecciones/). Lista 0135: Alianza Frente para la Victoria (Nestor Kirchner).
Voto = votos de la lista / votos positivos. Departamentos de la DINE al codigo INDEC con las mismas reglas que
44_votos_departamento.py. Salida: data/votos_presidente_dpto_2003.csv y .dta
"""
import os
import re
import difflib
import unicodedata
import numpy as np
import pandas as pd

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(RAIZ, "data")
ELEC = os.path.join(DATA, "elecciones")

# codigo del partido kirchnerista en cada archivo (columnas de votos por lista)
PARTIDO = {2003: "0135"}
# provincia DINE -> provincia INDEC
PROV = dict(zip(["%02d" % i for i in range(1, 25)],
                [2, 6, 10, 14, 18, 22, 26, 30, 34, 38, 42, 46, 50, 54, 58, 62, 66, 70, 74, 78, 82, 86, 90, 94]))
# nombres de la DINE que no coinciden con los del INDEC (provincia DINE, nombre normalizado) -> codigo INDEC
ALIAS = {("02", "coronelrosales"): 6182, ("02", "lasheras"): 6329, ("02", "juarez"): 6084, ("02", "nuevedejulio"): 6588,
         ("02", "veinticincodemayo"): 6854, ("02", "fameghino"): 6277, ("02", "puan"): 6651, ("02", "jcpaz"): 6412,
         ("03", ""): 10028, ("04", "roquesaenzpena"): 14084, ("06", "primerodemayo"): 22126,
         ("06", "pciadelaplaza"): 22119, ("06", "libgralsanmartin"): 22084, ("07", "fameguino"): 26028,
         ("07", "fameghino"): 26028, ("08", "paranacampana"): 30084, ("10", "generalbelgrano"): 38021,
         ("12", "felipevarela"): 46028, ("13", "lujan"): 50063, ("14", "concepciondelasierra"): 54035,
         ("14", "lgeneralsanmartin"): 54077, ("16", "nuevedejulio"): 62049, ("17", "sanmartin"): 66056,
         ("17", "oran"): 66126, ("18", "nuevedejulio"): 70063, ("19", "capital"): 74056, ("19", "pueyrredon"): 74056,
         ("19", "pringles"): 74021, ("19", "pedernera"): 74035, ("19", "sanmartin"): 74063,
         ("21", "nuevedejulio"): 82077, ("21", "rosariobarr"): 82084, ("21", "rosariocamp"): 82084,
         ("22", "matara"): 86098, ("22", "taboada"): 86077, ("23", "alberdi"): 90042}


def nz(s):
    s = unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z]", "", s)


DN = pd.read_csv(os.path.join(DATA, "dpto2022.csv"), encoding="latin-1")
DN["pk"], DN["n"] = DN.dpto // 1000, DN.nomdpto.map(nz)


def codigo(r):
    if r.pk == 2:
        return 2000
    if (r.codprov, nz(r.depto)) in ALIAS:
        return ALIAS[(r.codprov, nz(r.depto))]
    c = DN[DN.pk == r.pk]
    sc = c.n.map(lambda x: difflib.SequenceMatcher(None, x, nz(r.depto)).ratio())
    return int(c.dpto.iloc[int(sc.argmax())]) if sc.max() >= 0.8 else np.nan



d = pd.read_csv(os.path.join(ELEC, "arg_presi_gral2003.csv"), dtype=str)
listas = [c for c in d.columns if c.isdigit()]
for c in listas + ["electores"]:
    d[c] = pd.to_numeric(d[c], errors="coerce").fillna(0)
d["depto"] = d.depto.fillna(d.codprov + d.coddepto)
d["positivos"] = d[listas].sum(axis=1)
d["k"] = d[PARTIDO[2003]]
g = d.groupby(["codprov", "coddepto"]).agg(depto=("depto", "first"), k=("k", "sum"), positivos=("positivos", "sum")).reset_index()
g["pk"] = g.codprov.map(PROV)
g["dpto"] = g.apply(codigo, axis=1)
print("Sin asignar:", g.loc[g.dpto.isna(), ["codprov", "depto"]].values.tolist())
print("FpV 2003 nacional: %.2f%%" % (100 * g.k.sum() / g.positivos.sum()))
g = g.dropna(subset=["dpto"]).groupby("dpto")[["k", "positivos"]].sum().reset_index()
g["dpto"] = g.dpto.astype(int)
g["voto_k_2003"] = (100 * g.k / g.positivos).round(4)
g = g.rename(columns={"positivos": "positivos_2003"})[["dpto", "voto_k_2003", "positivos_2003"]]
g.to_csv(os.path.join(DATA, "votos_presidente_dpto_2003.csv"), index=False)
g.to_stata(os.path.join(DATA, "votos_presidente_dpto_2003.dta"), write_index=False, version=118)
print("Departamentos:", len(g))

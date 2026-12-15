# -*- coding: utf-8 -*-
"""Voto presidencial del kirchnerismo por departamento (2007, 2011, 2015, 2019).

Fuente: escrutinios provisorios de la DINE por mesa, repositorio PoliticaArgentina/data_warehouse
  https://github.com/PoliticaArgentina/data_warehouse/tree/master/electorAr/data/escrutinios_provisorios
  archivos arg_presi_gral2007.csv, arg_presi_gral2011.csv, arg_presi_gral2015.csv, arg_presi_gral2019.csv
  (guardarlos en data/elecciones/).
  2023: resultados provisorios por mesa de la DINE procesados en el repositorio cnavarreteliz/atlas-elections-data
  https://github.com/cnavarreteliz/atlas-elections-data/blob/main/data_output/Argentina/2023_first_round_polling_station.csv.gz
  (guardarlo en data/elecciones/). Trae solo votos positivos; el departamento sale del codigo de seccion,
  que coincide con el de 2019 salvo en Santa Fe, donde la numeracion cambio (se reasigna con SF_2023).
Partido: Frente para la Victoria (2007, 2011, 2015), Frente de Todos (2019) y Union por la Patria (2023).
Voto K = votos del partido / votos positivos (suma de todas las listas, sin blancos ni nulos).
Los departamentos de la DINE se pasan al codigo INDEC por nombre dentro de cada provincia; CABA es un solo
departamento (2000), igual que en los censos. Salida: data/votos_presidente_dpto_2007_2023.csv y .dta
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
PARTIDO = {2007: "0134", 2011: "0131", 2015: "0131", 2019: "00005"}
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


# Santa Fe 2023: seccion -> codigo de departamento de la DINE en 2019 (mismo orden de las mesas y cantidad de mesas)
SF_2023 = {1: "009", 2: "011", 3: "018", 4: "005", 5: "003", 6: "021", 7: "016", 8: "019", 9: "007", 10: "022",
           11: "017", 12: "012", 13: "013", 14: "002", 15: "004", 16: "006", 17: "001", 18: "008", 19: "020"}

tablas, sin_match, MAPA = [], [], {}
for anio, cod in PARTIDO.items():
    d = pd.read_csv(os.path.join(ELEC, "arg_presi_gral%d.csv" % anio), dtype=str)
    listas = [c for c in d.columns if c.isdigit()]
    for c in listas + ["electores"]:
        d[c] = pd.to_numeric(d[c], errors="coerce").fillna(0)
    d["depto"] = d.depto.fillna(d.codprov + d.coddepto)
    d["positivos"] = d[listas].sum(axis=1)
    d["k"] = d[cod]
    g = d.groupby(["codprov", "coddepto"]).agg(depto=("depto", "first"), k=("k", "sum"),
                                                positivos=("positivos", "sum"), electores=("electores", "sum")).reset_index()
    g["pk"] = g.codprov.map(PROV)
    g["dpto"] = g.apply(codigo, axis=1)
    if anio == 2019:
        MAPA = dict(zip(zip(g.codprov, g.coddepto), g.dpto))
    sin_match += [(anio, x) for x in g.depto[g.dpto.isna()]]
    g = g.dropna(subset=["dpto"]).groupby("dpto")[["k", "positivos", "electores"]].sum()
    g["anio"] = anio
    tablas.append(g.reset_index())

# 2023 (primera vuelta): votos positivos por mesa
x = pd.read_csv(os.path.join(ELEC, "2023_first_round_polling_station.csv.gz"))
idm = x.polling_id.str.split("-", expand=True)
x["codprov"] = idm[0].astype(int).map("{:02d}".format)
sec = idm[2].astype(int)
x["coddepto"] = np.where(x.codprov == "21", sec.map(SF_2023), sec.map("{:03d}".format))
x["dpto"] = [MAPA.get(k) for k in zip(x.codprov, x.coddepto)]
x["k"] = np.where(x.candidate == "SERGIO MASSA", x.value, 0)
sin_match += [(2023, k) for k in x.loc[x.dpto.isna(), ["codprov", "coddepto"]].drop_duplicates().itertuples(index=False)]
g = x.dropna(subset=["dpto"]).groupby("dpto").agg(k=("k", "sum"), positivos=("value", "sum"))
g["electores"] = np.nan          # el archivo no trae el padron
g["anio"] = 2023
tablas.append(g.reset_index())
PARTIDO[2023] = None

V = pd.concat(tablas)
V["dpto"] = V.dpto.astype(int)
tot = V.groupby("anio")[["k", "positivos"]].sum()
print("Voto K nacional (% positivos):\n", (100 * tot.k / tot.positivos).round(2))
print("Sin asignar:", sin_match)
W = V.pivot(index="dpto", columns="anio", values=["k", "positivos", "electores"])
W.columns = ["%s_%d" % c for c in W.columns]
for a in PARTIDO:
    W["voto_k_%d" % a] = 100 * W["k_%d" % a] / W["positivos_%d" % a]
cols = ["voto_k_%d" % a for a in PARTIDO] + ["positivos_%d" % a for a in PARTIDO] + ["electores_%d" % a for a in PARTIDO if a < 2023]
T = W[cols].round(4).reset_index()
T.to_csv(os.path.join(DATA, "votos_presidente_dpto_2007_2023.csv"), index=False)
T.to_stata(os.path.join(DATA, "votos_presidente_dpto_2007_2023.dta"), write_index=False, version=118)
print("Departamentos:", len(W))

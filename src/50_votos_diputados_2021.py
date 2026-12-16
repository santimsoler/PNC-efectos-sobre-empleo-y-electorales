# -*- coding: utf-8 -*-
"""Voto al FdT a diputados nacionales por departamento, legislativas 2021.

Fuente: Direccion Nacional Electoral, resultados provisorios por mesa de las elecciones generales 2021
  https://www.argentina.gob.ar/sites/default/files/2021-provisorios_generales.zip (ResultadosElectorales.csv),
  publicado en https://datos.gob.ar/dataset/interior-resultados-provisionales-elecciones-2021 .
  Se agrega por distrito, seccion y agrupacion (cargo diputados nacionales) y se guarda en
  data/elecciones/diputados_2021_seccion.csv (la celda de Colab que lo genera esta en el README).
Lista del FdT: Frente de Todos en cada provincia; como en 2005-2017, Frente Civico por Santiago y Frente
  Renovador de la Concordia (Misiones), y en San Luis, Unidos por San Luis. Tierra del Fuego queda afuera.
Las secciones se asignan a departamentos del INDEC con las mismas reglas que 45_votos_diputados.py.
Salida: data/votos_diputados_dpto_2021.csv y .dta; agrega 2021 a data/listas_elegidas.csv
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



ALIAS.update({("12", "coronelfelipevarela"): 46028, ("21", "villaconstitucion"): 82028})


def limpiar(t):
    return unicodedata.normalize("NFKD", str(t).strip().upper()).encode("ascii", "ignore").decode()


# ---------------------------------------------------------------- 2021
# Archivo generado desde el zip de la DINE (ResultadosElectorales.csv, cargo diputados nacionales),
# agregado por distrito, seccion y agrupacion: data/elecciones/diputados_2021_seccion.csv
A = pd.read_csv(os.path.join(ELEC, "diputados_2021_seccion.csv"))
A = A[(A.votos_tipo.str.upper() == "POSITIVO") & (A.distrito_id != 24)].copy()
A["codprov"] = A.distrito_id.map(lambda x: "%02d" % x)
# lista del FdT: Frente de Todos; aliados provinciales como en los anios anteriores
OVR21 = {"22": "FRENTE CIVICO POR SANTIAGO", "14": "FRENTE RENOVADOR DE LA CONCORDIA", "19": "UNIDOS POR SAN LUIS"}
A["nom"] = A.agrupacion_nombre.map(limpiar)
def es_fdt(r):
    pat = OVR21.get(r.codprov)
    return (r.nom == pat) if pat else ("FRENTE DE TODOS" in r.nom)
A["fdt"] = A.apply(es_fdt, axis=1)
el = A[A.fdt].groupby(["codprov", "agrupacion_nombre"]).votos.sum().reset_index()
tot = A.groupby("codprov").votos.sum()
el["pct_provincia"] = 100 * el.votos / el.codprov.map(tot)
print(el.to_string())
A["k"] = np.where(A.fdt, A.votos, 0)
g = A.groupby(["codprov", "seccion_id"]).agg(depto=("seccion_nombre", "first"), k=("k", "sum"), positivos=("votos", "sum")).reset_index()
g["pk"] = g.codprov.map(PROV)
g["dpto"] = g.apply(codigo, axis=1)
print("secciones sin departamento:", g[g.dpto.isna()][["codprov", "depto"]].to_string())
g = g.dropna(subset=["dpto"]).groupby("dpto")[["k", "positivos"]].sum().reset_index()
g["dpto"] = g.dpto.astype(int)
g["dip_k_2021"] = (100 * g.k / g.positivos).round(4)
g = g.rename(columns={"positivos": "positivos_dip_2021"})[["dpto", "dip_k_2021", "positivos_dip_2021"]]
g.to_csv(os.path.join(DATA, "votos_diputados_dpto_2021.csv"), index=False)
g.to_stata(os.path.join(DATA, "votos_diputados_dpto_2021.dta"), write_index=False, version=118)
E = pd.read_csv(os.path.join(DATA, "listas_elegidas.csv"), dtype={"prov_dine": str})
E = E[E.anio != 2021]
E21 = pd.DataFrame({"anio": 2021, "prov_dine": el.codprov, "codigo_lista": "", "lista": el.agrupacion_nombre, "pct_provincia": el.pct_provincia.round(2)})
pd.concat([E, E21]).to_csv(os.path.join(DATA, "listas_elegidas.csv"), index=False)
print("Departamentos 2021:", len(g), "| FdT nacional (sin TdF):", round(100 * A.k.sum() / A.votos.sum(), 2))

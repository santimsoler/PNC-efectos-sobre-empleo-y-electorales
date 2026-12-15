# -*- coding: utf-8 -*-
"""Voto a diputados nacionales del kirchnerismo por departamento (2005, 2009, 2013, 2017).

Fuente: escrutinios provisorios de la DINE por mesa, repositorio PoliticaArgentina/data_warehouse
  https://github.com/PoliticaArgentina/data_warehouse/tree/master/electorAr/data/escrutinios_provisorios
  archivos <provincia>_dip_gral<anio>.csv (guardarlos en data/elecciones/diputados/) y
  https://github.com/PoliticaArgentina/data_warehouse/tree/master/electorAr/data/listas
  archivos listas_dip_gral<anio>.csv (en la misma carpeta).
En las legislativas cada provincia vota sus propias listas, asi que la lista kirchnerista se elige por nombre:
  1) la que dice "Victoria" o "Unidad Ciudadana"; 2) si no hay, la justicialista mas votada; 3) "de Todos".
  Excepciones a mano (aliados provinciales del kirchnerismo o frentes con otro nombre): Frente Civico por
  Santiago y Frente Renovador de la Concordia (Misiones) en todos los anios; en 2017, Chaco Merece Mas,
  Cordoba Ciudadana, Juntos Podemos Mas (Corrientes), Somos Mendoza, Frente Todos (San Juan) y Unidad Portenia.
  Tierra del Fuego queda afuera. La lista elegida en cada provincia y anio se guarda en listas_elegidas.csv.
Salida: data/votos_diputados_dpto_2005_2017.csv y .dta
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


ANIOS = [2005, 2009, 2013, 2017]
DIP = os.path.join(ELEC, "diputados")
OVR = {("22", a): "CIVICO POR SANTIAGO" for a in ANIOS}
OVR.update({("14", a): "RENOVADOR DE LA CONCORDIA" for a in ANIOS})
OVR.update({("06", 2017): "CHACO MERECE MAS", ("04", 2017): "CORDOBA CIUDADANA", ("05", 2017): "JUNTOS PODEMOS MAS",
            ("13", 2017): "SOMOS MENDOZA", ("18", 2017): "FRENTE TODOS", ("01", 2017): "UNIDAD PORTE"})
PATRONES = ["VICTORIA", "UNIDAD CIUDADANA", "JUSTICIALISTA", "DE TODOS"]


def limpiar(t):
    t = unicodedata.normalize("NFKD", str(t).strip().upper()).encode("ascii", "ignore").decode()
    return (t.replace("JUSTICIAL.", "JUSTICIALISTA").replace("FTE.", "FRENTE")
             .replace("P/LA VICT", "VICTORIA").replace("P/ VICT", "VICTORIA"))


tablas, elegidas = [], []
for anio in ANIOS:
    L = pd.read_csv(os.path.join(DIP, "listas_dip_gral%d.csv" % anio), dtype=str)
    L.columns = ["cod", "prov", "nom"]
    L["orig"] = L.nom.str.strip()
    L["nom"] = L.nom.map(limpiar)
    for f in sorted(x for x in os.listdir(DIP) if x.endswith("_dip_gral%d.csv" % anio) and not x.startswith("listas")):
        d = pd.read_csv(os.path.join(DIP, f), dtype=str)
        p = d.codprov.iloc[0]
        if p == "24":
            continue
        listas = [c for c in d.columns if c.isdigit()]
        for c in listas:
            d[c] = pd.to_numeric(d[c], errors="coerce").fillna(0)
        tot = d[listas].sum()
        nom = L[L.prov == p].set_index("cod").nom.reindex(listas).fillna("")
        orig = L[L.prov == p].set_index("cod").orig
        cod = None
        patrones = [OVR[(p, anio)]] if (p, anio) in OVR else PATRONES
        for pat in patrones:
            cand = [c for c in listas if pat in nom[c]]
            if cand:
                cod = max(cand, key=lambda c: tot[c])
                break
        elegidas.append((anio, p, cod, orig.get(cod, "") if cod else "", 100 * tot[cod] / tot.sum() if cod else np.nan))
        if cod is None:
            continue
        d["depto"] = d.depto.fillna(d.codprov + d.coddepto)
        d["positivos"] = d[listas].sum(axis=1)
        d["k"] = d[cod]
        g = d.groupby(["codprov", "coddepto"]).agg(depto=("depto", "first"), k=("k", "sum"),
                                                    positivos=("positivos", "sum")).reset_index()
        g["pk"] = g.codprov.map(PROV)
        g["dpto"] = g.apply(codigo, axis=1)
        g = g.dropna(subset=["dpto"]).groupby("dpto")[["k", "positivos"]].sum().reset_index()
        g["anio"] = anio
        tablas.append(g)

E = pd.DataFrame(elegidas, columns=["anio", "prov_dine", "codigo_lista", "lista", "pct_provincia"])
E.round(2).to_csv(os.path.join(DATA, "listas_elegidas.csv"), index=False)
print(E.pivot(index="prov_dine", columns="anio", values="lista").to_string())
V = pd.concat(tablas)
V["dpto"] = V.dpto.astype(int)
W = V.pivot(index="dpto", columns="anio", values=["k", "positivos"])
W.columns = ["%s_%d" % c for c in W.columns]
for a in ANIOS:
    W["dip_k_%d" % a] = 100 * W["k_%d" % a] / W["positivos_%d" % a]
    W = W.rename(columns={"positivos_%d" % a: "positivos_dip_%d" % a})
cols = ["dip_k_%d" % a for a in ANIOS] + ["positivos_dip_%d" % a for a in ANIOS]
T = W[cols].round(4).reset_index()
T.to_csv(os.path.join(DATA, "votos_diputados_dpto_2005_2017.csv"), index=False)
T.to_stata(os.path.join(DATA, "votos_diputados_dpto_2005_2017.dta"), write_index=False, version=118)
print("Departamentos:", len(W))

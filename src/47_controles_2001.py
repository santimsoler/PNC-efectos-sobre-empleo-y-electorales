# -*- coding: utf-8 -*-
"""Controles del censo 2001 por departamento, anteriores a la expansion de las PNC.

Fuente: data/censo_raw/ARG2001.zip (github.com/pachadotdev/redatam-microdata, release 2.0.2).
Variables por departamento (personas, sin expandir: el censo 2001 es completo):
  pob25_59, edu_sec25_59   personas de 25 a 59 anios y, entre ellas, con secundario completo o mas
  ocup18_64, ocup_agro, ocup_pub   ocupados de 18 a 64; en el sector agropecuario; asalariados publicos
  pob01, pob01_rural       poblacion total y en zonas rurales (agrupada o dispersa)
Las variables de educacion y de rama se eligen leyendo las etiquetas del propio archivo; el script imprime
cuales uso y sus etiquetas, para poder revisarlas.

Uso: desde la carpeta que contiene data/ (en Colab, /content), python 47_controles_2001.py
Salida: data/censo/controles2001_dpto.csv
"""
import os
import re
import zipfile
import numpy as np
import pandas as pd

RAIZ = os.getcwd()
z = zipfile.ZipFile(os.path.join(RAIZ, "data", "censo_raw", "ARG2001.zip"))
OUT = os.path.join(RAIZ, "data", "censo")
os.makedirs(OUT, exist_ok=True)


def etiquetas(base, var):
    f = "%s_labels_%s.csv" % (base, var)
    if f not in z.namelist():
        return {}
    t = pd.read_csv(z.open(f), sep=";", dtype=str, encoding="latin-1")
    return {int(k): str(v) for k, v in zip(t.iloc[:, 0], t.iloc[:, 1]) if str(k).lstrip("-").isdigit()}


def norm(s):
    import unicodedata
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()


def leer(f, cols):
    partes = []
    for ch in pd.read_csv(z.open(f), sep=";", usecols=cols, chunksize=3_000_000, dtype=str):
        partes.append(ch.apply(lambda c: pd.to_numeric(c, errors="coerce")).fillna(-1).astype(np.int64))
    return pd.concat(partes, ignore_index=True)


def mapa(ref, val):
    m = np.full(int(ref.max()) + 1, -1, dtype=np.int64)
    m[ref.to_numpy()] = val.to_numpy()
    return m


# ---------------------------------------------------------------- 1. elegir variables por sus etiquetas
cols_p = list(pd.read_csv(z.open("persona.csv"), sep=";", nrows=0).columns)
lab = {c: etiquetas("persona", c) for c in cols_p}
for c in cols_p:
    if lab[c] and len(lab[c]) <= 40:
        print("persona.%s: %s" % (c, "; ".join("%d=%s" % (k, v[:28]) for k, v in sorted(lab[c].items()))))

# educacion: una variable con categorias "secundario completo" (maximo nivel alcanzado)
EDU, EDU_OK = None, []
for c in cols_p:
    txt = {k: norm(v) for k, v in lab[c].items()}
    if any("secundario completo" in v or "secundaria completa" in v for v in txt.values()):
        EDU = c
        EDU_OK = [k for k, v in txt.items() if re.search(r"secundari[oa] complet", v)
                  or (re.search(r"terciari|universitari|superior", v) and "primari" not in v)]
        break
# rama de actividad: la variable con una categoria de agricultura
RAMA, RAMA_AGRO = None, []
for c in ["rama2", "rama91"] + cols_p:
    txt = {k: norm(v) for k, v in lab.get(c, {}).items()}
    agro = [k for k, v in txt.items() if re.search(r"agricult|agropecuar|ganader", v)]
    if agro:
        RAMA, RAMA_AGRO = c, agro
        break
lab_urp = {k: norm(v) for k, v in etiquetas("vivienda", "urp").items()}
URP_RURAL = [k for k, v in lab_urp.items() if "rural" in v]
print("\nEducacion: %s; categorias de secundario completo o mas: %s" % (EDU, [lab[EDU][k] for k in EDU_OK] if EDU else "-"))
print("Rama: %s; categorias agropecuarias: %s" % (RAMA, [lab[RAMA][k] for k in RAMA_AGRO] if RAMA else "-"))
print("Zona rural (urp): %s" % [etiquetas("vivienda", "urp")[k] for k in URP_RURAL])
if EDU is None or RAMA is None:
    raise SystemExit("No encontre la variable de educacion o de rama: mandame las etiquetas de arriba.")

# ---------------------------------------------------------------- 2. geografia
dp = leer("dpto.csv", ["dpto_ref_id", "dpto"])
fr = leer("frac.csv", ["frac_ref_id", "dpto_ref_id"])
ra = leer("radio.csv", ["radio_ref_id", "frac_ref_id"])
sg = leer("seg.csv", ["seg_ref_id", "radio_ref_id"])
m_dp, m_fr, m_ra, m_sg = mapa(dp.dpto_ref_id, dp.dpto), mapa(fr.frac_ref_id, fr.dpto_ref_id), \
    mapa(ra.radio_ref_id, ra.frac_ref_id), mapa(sg.seg_ref_id, sg.radio_ref_id)
vi = leer("vivienda.csv", ["vivienda_ref_id", "seg_ref_id", "urp"])
n = vi.vivienda_ref_id.max() + 1
m_vd, m_vu = np.full(n, -1, dtype=np.int64), np.full(n, -1, dtype=np.int64)
m_vd[vi.vivienda_ref_id.to_numpy()] = m_dp[m_fr[m_ra[m_sg[vi.seg_ref_id.to_numpy()]]]]
m_vu[vi.vivienda_ref_id.to_numpy()] = vi.urp.to_numpy()
del vi
ho = leer("hogar.csv", ["hogar_ref_id", "vivienda_ref_id"])
n = ho.hogar_ref_id.max() + 1
m_hd, m_hu = np.full(n, -1, dtype=np.int64), np.full(n, -1, dtype=np.int64)
m_hd[ho.hogar_ref_id.to_numpy()] = m_vd[ho.vivienda_ref_id.to_numpy()]
m_hu[ho.hogar_ref_id.to_numpy()] = m_vu[ho.vivienda_ref_id.to_numpy()]
del ho
print("geografia lista", flush=True)

# ---------------------------------------------------------------- 3. personas
acc, tot = [], 0
for ch in pd.read_csv(z.open("persona.csv"), sep=";", usecols=["hogar_ref_id", "p3", "cp7", EDU, RAMA],
                      chunksize=3_000_000, dtype=str):
    ch = ch.apply(lambda c: pd.to_numeric(c, errors="coerce")).fillna(-1).astype(np.int64)
    h = ch.hogar_ref_id.to_numpy()
    edad = ch.p3.to_numpy()
    a2559 = (edad >= 25) & (edad <= 59)
    ocup = ch.cp7.isin([1, 2, 3, 4, 5, 6]).to_numpy() & (edad >= 18) & (edad <= 64)
    D = pd.DataFrame({"dpto": m_hd[h], "pob01": 1, "pob01_rural": np.isin(m_hu[h], URP_RURAL).astype(int),
                      "pob25_59": a2559.astype(int), "edu_sec25_59": (a2559 & ch[EDU].isin(EDU_OK).to_numpy()).astype(int),
                      "ocup18_64": ocup.astype(int), "ocup_agro": (ocup & ch[RAMA].isin(RAMA_AGRO).to_numpy()).astype(int),
                      "ocup_pub": (ocup & (ch.cp7 == 1).to_numpy()).astype(int)})
    acc.append(D.groupby("dpto").sum())
    tot += len(ch)
    print("personas:", tot, flush=True)
R = pd.concat(acc).groupby(level=0).sum().reset_index()
R = R[R.dpto > 0]
print("\nControles 2001 (pais): secundario completo o mas, 25-59: %.1f%%; ocupados agropecuarios: %.1f%%; "
      "asalariados publicos: %.1f%%; poblacion rural: %.1f%%"
      % (100 * R.edu_sec25_59.sum() / R.pob25_59.sum(), 100 * R.ocup_agro.sum() / R.ocup18_64.sum(),
         100 * R.ocup_pub.sum() / R.ocup18_64.sum(), 100 * R.pob01_rural.sum() / R.pob01.sum()))
R.to_csv(os.path.join(OUT, "controles2001_dpto.csv"), index=False)
print("listo:", len(R), "departamentos ->", os.path.join(OUT, "controles2001_dpto.csv"))

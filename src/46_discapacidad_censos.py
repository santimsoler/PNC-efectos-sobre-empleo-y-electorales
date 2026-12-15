# -*- coding: utf-8 -*-
"""Discapacidad por departamento (censo 2010) y pobreza (NBI, censo 2001).

Fuente: microdatos REDATAM convertidos a CSV (github.com/pachadotdev/redatam-microdata, release 2.0.2):
  data/censo_raw/ARG2010.zip y data/censo_raw/ARG2001.zip.

Censo 2010 (cuestionario ampliado, ponderado con el factor del hogar exph), personas de 18 a 59 anios:
  disc18_59        con alguna dificultad o limitacion permanente (p14a a p14e: ver, oir, caminar o subir
                   escaleras, agarrar objetos, entender o aprender; 1 = si)
  disc_sinpen18_59 con discapacidad y sin jubilacion ni pension (p16 sin dato)
  disc_elig18_59   con discapacidad, sin jubilacion ni pension y sin empleo registrado: quienes
                   cumplian los requisitos de la PNC y todavia no la cobraban
Censo 2001 (control de pobreza): personas en hogares con necesidades basicas insatisfechas (chnbi = 2).
El censo 2001 de esta base no trae la pregunta de discapacidad (p19dis es la disciplina del titulo).

Uso: desde la carpeta que contiene data/ (en Colab, /content), python 46_discapacidad_censos.py
Salida: data/censo/discapacidad_dpto.csv, una fila por departamento (codigo INDEC; CABA por comuna).
"""
import os
import zipfile
import numpy as np
import pandas as pd

RAIZ = os.getcwd()          # correr desde la carpeta que contiene data/
RAW = os.path.join(RAIZ, "data", "censo_raw")
OUT = os.path.join(RAIZ, "data", "censo")
os.makedirs(OUT, exist_ok=True)


def leer(z, f, cols):
    partes = []
    for ch in pd.read_csv(z.open(f), sep=";", usecols=cols, chunksize=3_000_000, dtype=str):
        partes.append(ch.apply(lambda c: pd.to_numeric(c, errors="coerce")).fillna(-1).astype(np.int64))
    return pd.concat(partes, ignore_index=True)


def mapa(ref, val):
    m = np.full(int(ref.max()) + 1, -1, dtype=np.int64)
    m[ref.to_numpy()] = val.to_numpy()
    return m


def geografia(z, anio):
    """Devuelve, para cada hogar, el departamento y (en 2010) el factor de expansion."""
    dp = leer(z, "dpto.csv", ["dpto_ref_id", "dpto"])
    fr = leer(z, "frac.csv", ["frac_ref_id", "dpto_ref_id"])
    ra = leer(z, "radio.csv", ["radio_ref_id", "frac_ref_id"])
    sg = leer(z, "seg.csv", ["seg_ref_id", "radio_ref_id"])
    m_dp, m_fr, m_ra, m_sg = mapa(dp.dpto_ref_id, dp.dpto), mapa(fr.frac_ref_id, fr.dpto_ref_id), \
        mapa(ra.radio_ref_id, ra.frac_ref_id), mapa(sg.seg_ref_id, sg.radio_ref_id)
    vi = leer(z, "vivienda.csv", ["vivienda_ref_id", "seg_ref_id"])
    m_vd = np.full(vi.vivienda_ref_id.max() + 1, -1, dtype=np.int64)
    m_vd[vi.vivienda_ref_id.to_numpy()] = m_dp[m_fr[m_ra[m_sg[vi.seg_ref_id.to_numpy()]]]]
    del vi
    extra = ["exph"] if anio == 2010 else ["chnbi"]
    ho = leer(z, "hogar.csv", ["hogar_ref_id", "vivienda_ref_id"] + extra)
    hid = ho.hogar_ref_id.to_numpy()
    m_hd = np.full(hid.max() + 1, -1, dtype=np.int64)
    m_hd[hid] = m_vd[ho.vivienda_ref_id.to_numpy()]
    m_hx = np.zeros(hid.max() + 1, dtype=np.float64 if anio == 2010 else np.int64)
    m_hx[hid] = ho[extra[0]].to_numpy()
    print(anio, "geografia lista", flush=True)
    return m_hd, m_hx


# ---------------------------------------------------------------- 2010: discapacidad
z = zipfile.ZipFile(os.path.join(RAW, "ARG2010.zip"))
m_hd, m_hw = geografia(z, 2010)
cols = ["hogar_ref_id", "p03", "p14a", "p14b", "p14c", "p14d", "p14e", "p16", "p32", "p34", "p35"]
acc, n = [], 0
for ch in pd.read_csv(z.open("persona.csv"), sep=";", usecols=cols, chunksize=3_000_000, dtype=str):
    ch = ch.apply(lambda c: pd.to_numeric(c, errors="coerce")).fillna(-1).astype(np.int64)
    h = ch.hogar_ref_id.to_numpy()
    w = m_hw[h]
    a = ((ch.p03 >= 18) & (ch.p03 <= 59)).to_numpy()
    disc = ((ch[["p14a", "p14b", "p14c", "p14d", "p14e"]] == 1).any(axis=1)).to_numpy()
    pen = ch.p16.isin([1, 2, 3, 4]).to_numpy()
    ocup = ch.p32.isin([1, 2, 3, 4]).to_numpy()
    reg = ocup & ((ch.p34 == 1) | (ch.p35 == 1)).to_numpy()
    D = pd.DataFrame({"dpto": m_hd[h], "pob18_59_10": w * a, "disc18_59": w * (a & disc),
                      "disc_sinpen18_59": w * (a & disc & ~pen), "disc_elig18_59": w * (a & disc & ~pen & ~reg),
                      "pob_10": w, "disc_10": w * disc})
    acc.append(D.groupby("dpto").sum())
    n += len(ch)
    print(2010, "personas:", n, flush=True)
I10 = pd.concat(acc).groupby(level=0).sum()
print("2010: discapacidad, toda la poblacion %.1f%%; 18-59 %.1f%%; elegibles 18-59 %.1f%%"
      % (100 * I10.disc_10.sum() / I10.pob_10.sum(), 100 * I10.disc18_59.sum() / I10.pob18_59_10.sum(),
         100 * I10.disc_elig18_59.sum() / I10.pob18_59_10.sum()), flush=True)

# ---------------------------------------------------------------- 2001: pobreza (NBI)
z = zipfile.ZipFile(os.path.join(RAW, "ARG2001.zip"))
m_hd, m_nbi = geografia(z, 2001)
acc, n = [], 0
for ch in pd.read_csv(z.open("persona.csv"), sep=";", usecols=["hogar_ref_id"], chunksize=5_000_000, dtype=str):
    h = pd.to_numeric(ch.hogar_ref_id, errors="coerce").fillna(-1).astype(np.int64).to_numpy()
    nbi = m_nbi[h]
    D = pd.DataFrame({"dpto": m_hd[h], "pob01_nbi_dato": np.isin(nbi, [1, 2]).astype(int), "pob01_nbi": (nbi == 2).astype(int)})
    acc.append(D.groupby("dpto").sum())
    n += len(ch)
    print(2001, "personas:", n, flush=True)
I01 = pd.concat(acc).groupby(level=0).sum()
print("2001: personas en hogares con NBI %.1f%%" % (100 * I01.pob01_nbi.sum() / I01.pob01_nbi_dato.sum()), flush=True)

R = I10.join(I01, how="outer").fillna(0).reset_index()
R = R[R.dpto > 0]
R.to_csv(os.path.join(OUT, "discapacidad_dpto.csv"), index=False)
print("listo:", len(R), "departamentos ->", os.path.join(OUT, "discapacidad_dpto.csv"))

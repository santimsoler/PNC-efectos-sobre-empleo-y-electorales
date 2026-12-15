# -*- coding: utf-8 -*-
"""Pensionados no contributivos por grupo de edad y departamento (censos 2010 y 2022), y discapacidad en
menores (censo 2010).

Motivo: la PNC por invalidez tambien se otorga a menores. El analisis principal usa 18-59 anios (edad de
trabajar); este script cuenta a los pensionados de todas las edades para medir cuantos son menores y para
comparar pensionados y discapacidad en la poblacion de 6 anios y mas (como el estudio de INDEC 2018).

Fuente: microdatos REDATAM convertidos a CSV (github.com/pachadotdev/redatam-microdata, release 2.0.2):
  data/censo_raw/ARG2010.zip y data/censo_raw/ARG2022.zip.
Censo 2010: p03 edad, p16 tipo de pension (4 = solo no contributiva), p14a-p14e dificultad o limitacion
  permanente (1 = si); cuestionario ampliado, ponderado con exph.
Censo 2022: edad, p21 tipo de pension (4 = solo de otro tipo, incluye las no contributivas).

Uso: desde la carpeta que contiene data/ (en Colab, /content), python 49_pnc_edades_censos.py
Salida: data/censo/pnc_edades_dpto.csv, una fila por departamento.
"""
import os
import zipfile
import numpy as np
import pandas as pd

RAIZ = os.getcwd()
RAW = os.path.join(RAIZ, "data", "censo_raw")
OUT = os.path.join(RAIZ, "data", "censo")
os.makedirs(OUT, exist_ok=True)
GRUPOS = [("0_5", 0, 5), ("6_17", 6, 17), ("18_59", 18, 59), ("60_69", 60, 69), ("70m", 70, 200)]


def leer(z, f, sep, cols):
    partes = []
    for ch in pd.read_csv(z.open(f), sep=sep, usecols=cols, chunksize=3_000_000, dtype=str):
        partes.append(ch.apply(lambda c: pd.to_numeric(c, errors="coerce")).fillna(-1).astype(np.int64))
    return pd.concat(partes, ignore_index=True)


def mapa(ref, val):
    m = np.full(int(ref.max()) + 1, -1, dtype=np.int64)
    m[ref.to_numpy()] = val.to_numpy()
    return m


def geografia(z, anio, sep):
    """Departamento y factor de expansion de cada hogar."""
    dp = leer(z, "dpto.csv", sep, ["dpto_ref_id", "dpto"])
    fr = leer(z, "frac.csv", sep, ["frac_ref_id", "dpto_ref_id"])
    ra = leer(z, "radio.csv", sep, ["radio_ref_id", "frac_ref_id"])
    m_dp, m_fr, m_ra = mapa(dp.dpto_ref_id, dp.dpto), mapa(fr.frac_ref_id, fr.dpto_ref_id), mapa(ra.radio_ref_id, ra.frac_ref_id)
    if anio == 2010:
        sg = leer(z, "seg.csv", sep, ["seg_ref_id", "radio_ref_id"])
        m_sg = mapa(sg.seg_ref_id, sg.radio_ref_id)
        vi = leer(z, "vivienda.csv", sep, ["vivienda_ref_id", "seg_ref_id"])
        radio_v = m_sg[vi.seg_ref_id.to_numpy()]
    else:
        vi = leer(z, "vivienda.csv", sep, ["vivienda_ref_id", "radio_ref_id"])
        radio_v = vi.radio_ref_id.to_numpy()
    m_vd = np.full(vi.vivienda_ref_id.max() + 1, -1, dtype=np.int64)
    m_vd[vi.vivienda_ref_id.to_numpy()] = m_dp[m_fr[m_ra[radio_v]]]
    del vi
    ho = leer(z, "hogar.csv", sep, ["hogar_ref_id", "vivienda_ref_id"] + (["exph"] if anio == 2010 else []))
    hid = ho.hogar_ref_id.to_numpy()
    m_hd = np.full(hid.max() + 1, -1, dtype=np.int64)
    m_hd[hid] = m_vd[ho.vivienda_ref_id.to_numpy()]
    m_hw = np.ones(hid.max() + 1, dtype=np.float64)
    if anio == 2010:
        m_hw[hid] = ho.exph.to_numpy()
    print(anio, "geografia lista", flush=True)
    return m_hd, m_hw


def procesar(anio):
    sep = ";" if anio == 2010 else ","
    z = zipfile.ZipFile(os.path.join(RAW, "ARG%d.zip" % anio))
    m_hd, m_hw = geografia(z, anio, sep)
    if anio == 2010:
        cols = ["hogar_ref_id", "p03", "p16", "p14a", "p14b", "p14c", "p14d", "p14e"]
    else:
        cols = ["hogar_ref_id", "edad", "p21"]
    acc, n = [], 0
    for ch in pd.read_csv(z.open("persona.csv"), sep=sep, usecols=cols, chunksize=3_000_000, dtype=str):
        ch = ch.apply(lambda c: pd.to_numeric(c, errors="coerce")).fillna(-1).astype(np.int64)
        h = ch.hogar_ref_id.to_numpy()
        w = m_hw[h]
        edad = (ch.p03 if anio == 2010 else ch.edad).to_numpy()
        pnc = ((ch.p16 if anio == 2010 else ch.p21) == 4).to_numpy()
        D = {"dpto": m_hd[h]}
        for g, a, b in GRUPOS:
            en = (edad >= a) & (edad <= b)
            D["pob%s_%d" % (g, anio)] = w * en
            D["pnc%s_%d" % (g, anio)] = w * (en & pnc)
        if anio == 2010:
            disc = (ch[["p14a", "p14b", "p14c", "p14d", "p14e"]] == 1).any(axis=1).to_numpy()
            for g, a, b in GRUPOS:
                en = (edad >= a) & (edad <= b)
                D["disc%s_2010" % g] = w * (en & disc)
        acc.append(pd.DataFrame(D).groupby("dpto").sum())
        n += len(ch)
        print(anio, "personas:", n, flush=True)
    R = pd.concat(acc).groupby(level=0).sum()
    tot = sum(R["pnc%s_%d" % (g, anio)].sum() for g, _, _ in GRUPOS)
    print("\n%d: pensionados que cobran solo una PNC, por edad (%% del total y tasa en el grupo)" % anio)
    for g, _, _ in GRUPOS:
        p, q = R["pnc%s_%d" % (g, anio)].sum(), R["pob%s_%d" % (g, anio)].sum()
        print("  %-6s %9.0f  %5.1f%% del total   tasa %.2f%%" % (g, p, 100 * p / tot, 100 * p / q))
    if anio == 2010:
        for g, _, _ in GRUPOS:
            print("  discapacidad %-6s %.1f%%" % (g, 100 * R["disc%s_2010" % g].sum() / R["pob%s_2010" % g].sum()))
    return R


R = procesar(2010).join(procesar(2022), how="outer").fillna(0).reset_index()
R = R[R.dpto > 0]
R.to_csv(os.path.join(OUT, "pnc_edades_dpto.csv"), index=False)
print("\nlisto:", len(R), "departamentos ->", os.path.join(OUT, "pnc_edades_dpto.csv"))

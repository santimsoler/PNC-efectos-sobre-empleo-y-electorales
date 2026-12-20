# -*- coding: utf-8 -*-
"""Provincia completa (por defecto Corrientes): pensiones no contributivas y voto al FdT por departamento y por circuito.

Extiende el estudio de caso de Goya (src/85) a toda la provincia. Misma definicion de PNC: personas de 18 a 59 anos que
cobran solo una pension no contributiva (2010: p16 = 4; 2022: p21 = 4), sin mujeres con 7 hijos o mas y sin empleo
registrado. Es la PNC que declara el censo, que subdeclara la cifra administrativa.
- Departamentos (25): PNC 2010 y 2022 y voto FdT 2011 y 2023 (data/votos_presidente_dpto_2007_2023 del repositorio).
- Circuitos: unidades comparables y voto FdT por circuito del repositorio Analisis-electoral-a-nivel-cirucito-del-fpv
  (data/provincias/<prov>/voto_fdt_circuitos.csv y circuitos_unidades.gpkg). Los radios 2010 y 2022 se reparten entre
  circuitos por las construcciones (Overture) si estan en data/provincias/<prov>/construcciones_corrientes.csv.gz, y si no
  por superficie. Solo se usan las unidades con electores/poblacion entre 0,4 y 1,2 (domicilios del padron coherentes).
Uso: PROV=18 python src/86_provincia_circuitos_pnc_voto.py
Salidas: data/provincias/<prov>/pnc_voto_departamentos.csv y pnc_voto_circuitos.csv, figuras/<prov>_pnc_voto.png
"""
import os, zipfile
import numpy as np, pandas as pd, geopandas as gpd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROV = int(os.environ.get("PROV", 18)); NOM = {18: "Corrientes"}[PROV]
D = os.path.join(RAIZ, "data"); P = os.path.join(D, "provincias", str(PROV)); RAW = os.path.join(D, "censo_raw")
pd.set_option("display.width", 250)


def leer(z, f, sep, cols):
    out = []
    for ch in pd.read_csv(z.open(f), sep=sep, usecols=cols, chunksize=3_000_000, dtype=str):
        out.append(ch.apply(lambda c: pd.to_numeric(c, errors="coerce")).fillna(-1).astype(np.int64))
    return pd.concat(out, ignore_index=True)


def hogar_radio(z, anio, sep):
    if anio == 2010:
        dp = leer(z, "dpto.csv", sep, ["dpto_ref_id", "dpto"]); fr = leer(z, "frac.csv", sep, ["frac_ref_id", "dpto_ref_id", "idfrac"])
        ra = leer(z, "radio.csv", sep, ["radio_ref_id", "frac_ref_id", "idradio"]).merge(fr, on="frac_ref_id").merge(dp, on="dpto_ref_id")
        ra["cod"] = ra.dpto * 10000 + ra.idfrac * 100 + ra.idradio
        sg = leer(z, "seg.csv", sep, ["seg_ref_id", "radio_ref_id"]).merge(ra[["radio_ref_id", "cod"]], on="radio_ref_id")
        vi = leer(z, "vivienda.csv", sep, ["vivienda_ref_id", "seg_ref_id"]).merge(sg[["seg_ref_id", "cod"]], on="seg_ref_id")
        ho = leer(z, "hogar.csv", sep, ["hogar_ref_id", "vivienda_ref_id", "exph"])
    else:
        ra = leer(z, "radio.csv", sep, ["radio_ref_id", "redcoden"]).rename(columns={"redcoden": "cod"})
        vi = leer(z, "vivienda.csv", sep, ["vivienda_ref_id", "radio_ref_id"]).merge(ra, on="radio_ref_id")
        ho = leer(z, "hogar.csv", sep, ["hogar_ref_id", "vivienda_ref_id"]); ho["exph"] = 1
    vi = vi[vi.cod // 10_000_000 == PROV]
    return ho.merge(vi[["vivienda_ref_id", "cod"]], on="vivienda_ref_id")[["hogar_ref_id", "cod", "exph"]]


def pnc_por_radio(anio):
    sep = ";" if anio == 2010 else ","
    z = zipfile.ZipFile(os.path.join(RAW, f"ARG{anio}.zip"))
    H = hogar_radio(z, anio, sep); ids = set(H.hogar_ref_id)
    cols = (["hogar_ref_id", "p02", "p03", "p16", "p37", "p34", "p35", "p2513", "p2614", "p2715"] if anio == 2010
            else ["hogar_ref_id", "p02", "edad", "p21", "p35", "condact", "descapor"])
    X = pd.concat([c[c.hogar_ref_id.isin(ids)] for c in pd.read_csv(z.open("persona.csv"), sep=sep, usecols=cols, chunksize=3_000_000)])
    X = X.merge(H, on="hogar_ref_id")
    if anio == 2010:
        edad = X.p03; ocup = (X.p2513 == 1) | (X.p2614 == 1) | (X.p2715 == 1)
        reg = ocup & ((X.p34 == 1) | (X.p35 == 1)); solo = X.p16 == 4; madre7 = (X.p02 == 2) & X.p37.between(7, 99)
    else:
        edad = X.edad; reg = (X.condact == 1) & X.descapor.isin([1, 2]); solo = X.p21 == 4; madre7 = (X.p02 == 1) & X.p35.between(7, 99)
    a = edad.between(18, 59); w = X.exph
    return pd.DataFrame({"cod": X.cod, "pob": w, "p18_59": a * w, "pnc18_59": (a & solo & ~madre7 & ~reg) * w}).groupby("cod").sum()


def a_unidades(cnt, radios, U, casas):
    if casas is not None:
        b = gpd.sjoin(casas, radios, predicate="within").drop(columns="index_right")
        b = gpd.sjoin(b, U[["dpto", "unidad", "geometry"]], predicate="within").drop(columns="index_right")
        w = b.groupby(["cod", "dpto", "unidad"]).size().rename("n").reset_index()
    else:
        w = gpd.overlay(radios, U[["dpto", "unidad", "geometry"]], how="intersection")
        w["n"] = w.geometry.area; w = pd.DataFrame(w.drop(columns="geometry"))
    w["w"] = w.n / w.groupby("cod").n.transform("sum")
    X = w.merge(cnt, left_on="cod", right_index=True)
    X[cnt.columns] = X[cnt.columns].mul(X.w, axis=0)
    return X.groupby(["dpto", "unidad"])[list(cnt.columns)].sum()


cnt = {a: pnc_por_radio(a) for a in (2010, 2022)}
dep = pd.read_csv(os.path.join(P, "departamentos.csv"))[["dpto", "departamento"]]

# ---------------------------------------------------------------- departamentos
V = pd.read_csv(os.path.join(D, "votos_presidente_dpto_2007_2023.csv")); V = V[V.dpto // 1000 == PROV]
V = V.rename(columns=lambda c: c.replace("voto_k_", "fdt_"))   # en este repositorio la columna se llama voto_k
TD = dep.set_index("dpto")
for a in (2010, 2022):
    k = cnt[a].assign(dpto=lambda d: d.index // 10000).groupby("dpto").sum()
    TD[f"pnc_{a}"] = 100 * k.pnc18_59 / k.p18_59
TD = TD.join(V.set_index("dpto")[["fdt_2011", "fdt_2019", "fdt_2023"]])
TD["dif_pnc"] = TD.pnc_2022 - TD.pnc_2010; TD["dif_fdt_2011_2023"] = TD.fdt_2023 - TD.fdt_2011
TD.round(2).to_csv(os.path.join(P, "pnc_voto_departamentos.csv"))
print(TD.round(1).sort_values("pnc_2022").to_string())
print(f"\n{len(TD)} departamentos | correlacion PNC 2022 vs FdT 2023: {TD.pnc_2022.corr(TD.fdt_2023):.2f} | "
      f"cambio PNC 2010-2022 vs cambio FdT 2011-2023: {TD.dif_pnc.corr(TD.dif_fdt_2011_2023):.2f}")

# ---------------------------------------------------------------- circuitos
U = gpd.read_file(os.path.join(P, "circuitos_unidades.gpkg")).to_crs(22185)
U["unidad"] = U.unidad.astype(str)
f = os.path.join(P, "construcciones_corrientes.csv.gz")
casas = None
if os.path.exists(f):
    c = pd.read_csv(f); c = c[c.m2.between(20, 600)]
    casas = gpd.GeoDataFrame(c, geometry=gpd.points_from_xy(c.lon, c.lat), crs=4326).to_crs(22185)
K = {}
for a, shp, campo in [(2010, "radios2010_ctes.shp", "COD_2010"), (2022, "radios2022_ctes.shp", "LINK")]:
    r = gpd.read_file(os.path.join(P, "cartografia", shp)).to_crs(22185)
    r["cod"] = pd.to_numeric(r[campo], errors="coerce"); r = r.dissolve("cod").reset_index()[["cod", "geometry"]]
    K[a] = a_unidades(cnt[a], r, U, casas)
VC = pd.read_csv(os.path.join(P, "voto_fdt_circuitos.csv"), dtype={"unidad": str}).set_index(["dpto", "unidad"])
TC = pd.DataFrame(index=VC.index)
for a in (2010, 2022):
    TC[f"pnc_{a}"] = 100 * K[a].pnc18_59 / K[a].p18_59.replace(0, np.nan)
    TC[f"pob_{a}"] = K[a].pob
TC = TC.join(VC)
ult = "2023" if "2023" in TC else "2019"
TC["dif_pnc"] = TC.pnc_2022 - TC.pnc_2010

TC[f"dif_fdt_2011_{ult}"] = TC[ult] - TC["2011"]
TC["electores_sobre_pob_2022"] = TC.electores / TC.pob_2022
TC.round(2).to_csv(os.path.join(P, "pnc_voto_circuitos.csv"))
ok = TC[TC.electores_sobre_pob_2022.between(0.4, 1.2) & TC.pnc_2010.notna() & TC[ult].notna()]
w = ok.electores
def corr_w(x, y):
    xm, ym = np.average(x, weights=w), np.average(y, weights=w)
    return np.sum(w * (x - xm) * (y - ym)) / np.sqrt(np.sum(w * (x - xm) ** 2) * np.sum(w * (y - ym) ** 2))
b = np.polyfit(ok.dif_pnc, ok[f"dif_fdt_2011_{ult}"], 1, w=np.sqrt(w))
print(f"\ncircuitos: {len(TC)} unidades, {len(ok)} con padron coherente | metodo: {'construcciones' if casas is not None else 'superficie'}")
print(f"correlacion ponderada PNC 2022 vs FdT {ult}: {corr_w(ok.pnc_2022, ok[ult]):.2f}")
print(f"correlacion ponderada cambio PNC 2010-2022 vs cambio FdT 2011-{ult}: {corr_w(ok.dif_pnc, ok[f'dif_fdt_2011_{ult}']):.2f} | pendiente {b[0]:.2f}")

fig, ax = plt.subplots(1, 3, figsize=(16, 4.8))
ax[0].scatter(TD.pnc_2022, TD.fdt_2023, s=40, color="#2b6ca3")
for n, r in TD.iterrows():
    ax[0].annotate(r.departamento, (r.pnc_2022, r.fdt_2023), fontsize=6, xytext=(3, 2), textcoords="offset points")
ax[0].set_xlabel("PNC 18-59, 2022 (%)"); ax[0].set_ylabel("FdT/UxP 2023 (%)"); ax[0].set_title("Departamentos")
for a_, x, y, tx, ty in [(ax[1], "pnc_2022", ult, "PNC 18-59, 2022 (%)", f"FdT {ult} (%)"),
                         (ax[2], "dif_pnc", f"dif_fdt_2011_{ult}", "Cambio PNC 2010-2022 (puntos)", f"Cambio FdT 2011-{ult} (puntos)")]:
    a_.scatter(ok[x], ok[y], s=w / 150, alpha=.6, color="#2b6ca3", edgecolor="white")
    a_.set_xlabel(tx); a_.set_ylabel(ty); a_.set_title("Circuitos (tamano = electores)")
for a_ in ax:
    a_.spines[["top", "right"]].set_visible(False)
fig.suptitle(f"{NOM}: pensiones no contributivas (censo) y voto al FdT", fontsize=12)
fig.text(.01, .01, "Fuente: INDEC censos 2010 (cuestionario ampliado) y 2022; DINE escrutinios provisorios; circuitos: tartagalensis/circuitos_electorales_AR.",
         fontsize=7, color="#555")
fig.tight_layout(rect=(0, .04, 1, .95)); fig.savefig(os.path.join(RAIZ, "figuras", f"{NOM.lower()}_pnc_voto.png"), dpi=160)

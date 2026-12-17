"""Base de modelos para el dofile de Stata (data/base_modelos.dta) y panel de gobernador (data/panel_gobernador.dta).

base_modelos.dta = base_analisis.dta + variables que usa la especificación principal:
  pa_AAAA        PNC por departamento y año (src/57), 2003-2023
  g_A0_A1        crecimiento de PNC entre elecciones (pa_A1 - pa_A0)
  bart_*_pp      shock de demanda censal (Bartik, src/54)
  fp_*, fo_*, d_fp_*, d_fo_*, brecha_*   empleo registrado por nivel educativo (censos 2010 y 2022)
  log_pob        logaritmo de la población de 18-64 de 2010
  dif_sinpen     % de 18-59 con alguna dificultad y sin jubilación ni pensión (censo 2010)
Es el mismo armado que hace do/00_construir_bases.do (sección 3), para quien no vuelva a correr el dofile.
panel_gobernador.dta: una fila por departamento, provincia y elección a gobernador (consecutiva), con el voto a la
lista alineada con el FpV/FdT, el crecimiento de PNC del intervalo y el stock inicial.
"""
import numpy as np, pandas as pd
B = pd.read_stata("data/base_analisis.dta"); B["prov"] = B.dpto.astype(int) // 1000
B["log_pob"] = np.log(B.pob_2010)
PA = pd.read_csv("data/pnc_departamento_anual.csv").pivot(index="dpto", columns="anio", values="pnc")
PA.columns = [f"pa_{a}" for a in PA.columns]
B = B.merge(PA, left_on="dpto", right_index=True, how="left")
for a0, a1 in [(2003, 2007), (2007, 2011), (2011, 2015), (2015, 2019), (2019, 2023),
               (2005, 2009), (2009, 2013), (2013, 2017), (2017, 2021)]:
    B[f"g_{a0}_{a1}"] = B[f"pa_{a1}"] - B[f"pa_{a0}"]
B = B.merge(pd.read_csv("data/censo/bartik_dpto.csv")[["dpto", "bart_formal_pp", "bart_ocup_pp"]], on="dpto", how="left")
ed = pd.read_csv("data/censo/censo_educ_dpto.csv"); ed["dpto"] = np.where(ed.dpto // 1000 == 2, 2000, ed.dpto)
GR = {2010: {"baja": [1, 2, 3, 5], "media": [4, 6, 7, 9], "univ": [8]},
      2022: {"baja": [1, 2, 3, 4], "media": [5, 6, 7, 8], "univ": [9, 10, 11]}}
for k in ["baja", "media", "univ"]:
    for a in (2010, 2022):
        s = ed[(ed.anio == a) & ed.mni.isin(GR[a][k])].groupby("dpto")[["pob18_64", "ocup18_64", "formal18_64"]].sum()
        B = B.merge(pd.DataFrame({f"fp_{k}_{a}": 100 * s.formal18_64 / s.pob18_64,
                                  f"fo_{k}_{a}": 100 * s.formal18_64 / s.ocup18_64,
                                  f"n_{k}_{a}": s.pob18_64}), left_on="dpto", right_index=True, how="left")
    B[f"d_fp_{k}"] = B[f"fp_{k}_2022"] - B[f"fp_{k}_2010"]
    B[f"d_fo_{k}"] = B[f"fo_{k}_2022"] - B[f"fo_{k}_2010"]
B["brecha_fp"] = B.d_fp_baja - B.d_fp_univ
B["brecha_fo"] = B.d_fo_baja - B.d_fo_univ
B["d_men"] = B["d617"]
if "dif_sinpen" not in B:   # con alguna dificultad y sin jubilación ni pensión, 18-59 (2010); ver src/71
    D = pd.read_stata("data/discapacidad_dpto.dta"); D["dpto"] = D.dpto.astype(int)
    D["dif_sinpen"] = 100 * D.disc_sinpen18_59 / D.pob18_59_10
    B["dpto"] = B.dpto.astype(int); B = B.merge(D[["dpto", "dif_sinpen"]], on="dpto", how="left")
B.to_stata("data/base_modelos.dta", write_index=False, version=118)
print("base_modelos:", B.shape)

# ------------------------------------------------------------ panel gobernador
FPV_GOB = {(6, 2003, 2007), (6, 2007, 2011), (6, 2011, 2015), (22, 2011, 2015), (30, 2011, 2015),
           (38, 2003, 2007), (38, 2007, 2011), (38, 2011, 2015), (42, 2007, 2011), (50, 2007, 2011), (50, 2011, 2015),
           (66, 2011, 2015), (70, 2003, 2007), (70, 2007, 2011), (90, 2003, 2007), (90, 2007, 2015)}
NOM = {2: "CABA", 6: "Buenos Aires", 18: "Corrientes", 22: "Chaco", 30: "Entre Rios", 38: "Jujuy", 42: "La Pampa",
       50: "Mendoza", 58: "Neuquen", 66: "Salta", 70: "San Juan", 82: "Santa Fe", 90: "Tucuman"}
G = pd.read_csv("data/elecciones_provinciales/gobernador_alineado_dpto.csv")
PAy = pd.read_csv("data/pnc_departamento_anual.csv").pivot(index="dpto", columns="anio", values="pnc")
CT = ["nbi01", "edu01", "agro01", "pub01", "rural01", "formal_2001", "formal_2010", "disc_2010", "log_pob"]
filas = []
for p, gp in G.groupby("prov"):
    anios = sorted(gp.anio.unique())
    for a0, a1 in zip(anios[:-1], anios[1:]):
        if a1 < 2007: continue
        g0 = gp[gp.anio == a0].set_index("dpto"); g1 = gp[gp.anio == a1].set_index("dpto")
        d = g0[["gob_al"]].join(g1[["gob_al", "gob_pos"]], lsuffix="0", rsuffix="1", how="inner").reset_index()
        d["y"] = d.gob_al1 - d.gob_al0; d["base"] = d.gob_al0; d["w"] = d.gob_pos
        d["crec"] = d.dpto.map(PAy[a1] - PAy[a0]); d["stock"] = d.dpto.map(PAy[a0])
        d["prov"] = p; d["provincia"] = NOM.get(p, str(p)); d["a0"] = a0; d["a1"] = a1
        d["fpv"] = int(any(t[0] == p and t[2] == a1 for t in FPV_GOB))
        filas.append(d[["prov", "provincia", "dpto", "a0", "a1", "y", "base", "crec", "stock", "w", "fpv"]])
P = pd.concat(filas).merge(B[["dpto"] + CT], on="dpto").dropna(subset=["y", "crec", "w"])
P["grupo"] = P.prov * 10000 + P.a1
P.to_stata("data/panel_gobernador.dta", write_index=False, version=118)
P.to_csv("data/panel_gobernador.csv", index=False)
print("panel_gobernador:", P.shape, P.grupo.nunique(), "elecciones;", P.prov.nunique(), "provincias")

# Empleo total y en negro por departamento (2001, 2010, 2022), para la etapa 2 del dofile
B0 = pd.read_stata("data/base_modelos.dta"); B0["dpto"] = B0.dpto.astype(int)
for a in (2001, 2010, 2022):
    c = pd.read_stata(f"data/censo{a}_dpto_aglo.dta"); c = c[c.dpto > 0].copy(); c["dpto"] = c.dpto.astype(int)
    c.loc[c.dpto // 1000 == 2, "dpto"] = 2000
    g = c.groupby("dpto")[["pob18_64", "ocup18_64", "formal18_64"]].sum()
    g[f"ocup_{a}"] = 100 * g.ocup18_64 / g.pob18_64; g[f"informal_{a}"] = g[f"ocup_{a}"] - 100 * g.formal18_64 / g.pob18_64
    B0 = B0.drop(columns=[x for x in (f"ocup_{a}", f"informal_{a}") if x in B0]).merge(
        g[[f"ocup_{a}", f"informal_{a}"]].reset_index(), on="dpto", how="left")
for v in ("ocup", "informal"):
    B0[f"d_{v}"] = B0[f"{v}_2022"] - B0[f"{v}_2010"]; B0[f"pre_{v}"] = B0[f"{v}_2010"] - B0[f"{v}_2001"]
B0.to_stata("data/base_modelos.dta", write_index=False, version=118)

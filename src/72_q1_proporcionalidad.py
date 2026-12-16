"""Pregunta 1: ¿las pensiones crecen en proporción a quienes pueden pedirlas?

La pensión exige incapacidad Y falta de recursos. Si se otorga según la norma, las pensiones de un departamento
deberían ser proporcionales al grupo elegible, que se aproxima como dificultad × pobreza (personas con alguna
dificultad en hogares pobres, si ambas se distribuyen en forma independiente dentro del departamento):
  (1) en logaritmos, elasticidad ~1 respecto de las dificultades y respecto de la pobreza (no mucho mayor);
  (2) con el índice dif × NBI como regresor, elasticidad ~1 y sin efecto adicional de la pobreza;
  (3) interacción: un punto más de pobreza debería sumar más pensiones donde hay más personas con dificultades;
  (4) pensiones por elegible estimado (pnc / (dif × NBI)) parejas entre deciles de pobreza;
  (5) pares de departamentos de la misma provincia con pobreza y dificultades parecidas: cuántas veces las
      pensiones de uno triplican las del otro.
Dificultades: dif_sinpen (sin jubilación ni pensión, principal) y disc_2010 (todas, incluye pensionados de 2010:
para el grupo elegible es la medida conceptualmente completa, pero está contaminada). Pobreza: NBI 2001 (%).
EF de provincia, pob 2010, errores por provincia, wild bootstrap Webb.
"""
import numpy as np, pandas as pd, itertools
s61 = open("src/61_stock_crecimiento_voto.py").read().split("R = []")[0]
ns = {}; exec(s61, ns); B, ols, doble_seleccion = ns["B"], ns["ols"], ns["doble_seleccion"]
pd.set_option("display.width", 250)
D = pd.read_stata("data/discapacidad_dpto.dta"); D["dpto"] = D.dpto.astype(int)
D["dif_sinpen"] = 100 * D.disc_sinpen18_59 / D.pob18_59_10
d = B.copy(); d["dpto"] = d.dpto.astype(int); d = d.merge(D[["dpto", "dif_sinpen"]], on="dpto", how="left")
d["w"] = d.pob_2010
d = d.dropna(subset=["pnc_2022", "dif_sinpen", "nbi01", "disc_2010"]).copy()
print("n =", len(d), "| NBI 2001 min/max", d.nbi01.min().round(1), d.nbi01.max().round(1))
for c in ["pnc_2022", "pnc_2010", "dif_sinpen", "disc_2010", "nbi01"]:
    d["l_" + c] = np.log(d[c])
C01 = ["edu01", "agro01", "pub01", "rural01", "formal_2001", "log_pob"]
R = []
def reg(tag, y, xs, ctrl, nota=""):
    o = ols(d, y, xs + ctrl, fe="prov", w="w")
    r = dict(prueba=tag, resultado=y, regresor=xs[0], controles="fijos 2001" if ctrl else "sin controles", nota=nota, **o)
    R.append(r); print(f"{tag:42s} {y:12s} {xs[0]:22s} {r['controles']:13s} b={o['b']:+.3f} se={o['se']:.3f} wild={o['p_wild']:.3f}")

# (1) elasticidades
for dif in ["l_dif_sinpen", "l_disc_2010"]:
    for ctrl in ([], C01):
        reg("1 elasticidades", "l_pnc_2022", [dif, "l_nbi01"], ctrl)
        reg("1 elasticidades", "l_pnc_2022", ["l_nbi01", dif], ctrl)
# (2) índice de elegibles: log(dif) + log(NBI); efecto adicional de la pobreza
for dif in ["dif_sinpen", "disc_2010"]:
    d["l_pool_" + dif] = np.log(d[dif] * d.nbi01 / 100)
    for ctrl in ([], C01):
        reg("2 indice dif x NBI", "l_pnc_2022", ["l_pool_" + dif], ctrl)
        reg("2 pobreza adicional al indice", "l_pnc_2022", ["l_nbi01", "l_pool_" + dif], ctrl,
            "b = elasticidad a la pobreza - elasticidad al indice; bajo proporcionalidad, 0")
# (3) interacción en niveles (desvíos estándar)
for dif in ["dif_sinpen", "disc_2010"]:
    z = lambda s: (s - s.mean()) / s.std()
    d["zd"], d["zn"] = z(d[dif]), z(d.nbi01); d["zdzn_" + dif] = d.zd * d.zn
    for ctrl in ([], C01):
        reg("3 interaccion dif x NBI", "pnc_2022", ["zdzn_" + dif, "zd", "zn"], ctrl)
        reg("3 NBI con dif en la media", "pnc_2022", ["zn", "zd", "zdzn_" + dif], ctrl)
R = pd.DataFrame(R); R.to_csv("data/resultados_q1_proporcionalidad.csv", index=False)

# (4) pensiones por elegible estimado, por decil de pobreza
d["dec"] = pd.qcut(d.nbi01, 10, labels=False) + 1
T = []
for dif in ["dif_sinpen", "disc_2010"]:
    d["pool"] = d[dif] * d.nbi01 / 100
    g = d.groupby("dec").apply(lambda x: pd.Series({
        "NBI medio": np.average(x.nbi01, weights=x.w), "dificultad media": np.average(x[dif], weights=x.w),
        "PNC 2022": np.average(x.pnc_2022, weights=x.w), "elegibles estimados": np.average(x.pool, weights=x.w)}))
    g["PNC por elegible"] = g["PNC 2022"] / g["elegibles estimados"]
    g["PNC por dificultad"] = g["PNC 2022"] / g["dificultad media"]
    g["medida"] = dif; T.append(g.reset_index())
T = pd.concat(T); T.to_csv("data/q1_pnc_por_elegible_deciles.csv", index=False)
print("\n(4) por decil de NBI 2001 (promedios ponderados por población)")
print(T.round(2).to_string(index=False))

# (5) pares dentro de provincia con pobreza y dificultades parecidas
P = []
for p, g in d.groupby("prov"):
    for (i, a), (j, b) in itertools.combinations(g.iterrows(), 2):
        P.append(dict(prov=p, dnbi=abs(a.nbi01 - b.nbi01), ddif=abs(a.dif_sinpen - b.dif_sinpen),
                      ratio=max(a.pnc_2022, b.pnc_2022) / min(a.pnc_2022, b.pnc_2022),
                      rnbi=max(a.nbi01, b.nbi01) / min(a.nbi01, b.nbi01)))
P = pd.DataFrame(P)
print("\n(5) pares de departamentos de la misma provincia")
for lim_nbi, lim_dif in [(3, 1.5), (5, 2), (5, 99)]:
    s = P[(P.dnbi <= lim_nbi) & (P.ddif <= lim_dif)]
    print(f"  |dNBI|<={lim_nbi} pp y |ddif|<={lim_dif} pp: {len(s)} pares; pensiones x2 o más: {(s.ratio>=2).mean():.1%}; "
          f"x3 o más: {(s.ratio>=3).mean():.1%} ({(s.ratio>=3).sum()}); mediana {s.ratio.median():.2f}")
P.to_csv("data/q1_pares_departamentos.csv", index=False)

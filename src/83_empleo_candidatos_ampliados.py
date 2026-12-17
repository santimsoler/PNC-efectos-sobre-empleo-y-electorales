"""Empleo registrado con el conjunto de candidatos ampliado: a los de src/62 se suman el empleo total y el informal de
2010 (y de 2001 en el placebo). Son características del punto de partida, como el empleo registrado de 2010, y su
omisión confunde la caída del registrado con la del empleo total. Misma doble selección, inferencia y verificaciones."""
import numpy as np, pandas as pd
src = open("src/73_empleo_total.py").read(); src = src[:src.index("\nR = []")]
ns = {}; exec(src, ns); B, ols = ns["B"], ns["ols"]
s62 = open("src/62_empleo_controles_seleccionados.py").read().split("R = []")[0]; n2 = {}; exec(s62, n2)
seleccion, BASE0 = n2["seleccion"], n2["BASE"]
D = pd.read_stata("data/discapacidad_dpto.dta"); D["dpto"] = D.dpto.astype(int)
D["dif_sinpen"] = 100 * D.disc_sinpen18_59 / D.pob18_59_10
B["dpto"] = B.dpto.astype(int); B = B.merge(D[["dpto", "dif_sinpen"]], on="dpto", how="left")
BASE = BASE0 + ["ocup_2010", "informal_2010"]
C2001 = ["nbi01", "edu01", "agro01", "pub01", "rural01", "formal_2001", "disc_2010", "log_pob", "ocup_2001", "informal_2001"]
R = []
def corre(nombre, y, t, cand, filtro=None):
    d = B.dropna(subset=[y, t, "pob_2010"] + cand)
    if filtro is not None: d = d[filtro(d)]
    d, sel = seleccion(d.copy(), y, [t], cand, "pob_2010")
    r = ols(d, y, [t] + sel, fe="prov", w="pob_2010")
    R.append(dict(analisis=nombre, regresor=t, controles=", ".join(sel), **r))
    print(f"{nombre:52s} b={r['b']:+.3f} se={r['se']:.3f} wild={r['p_wild']:.3f} n={r['n']}  [{', '.join(sel)}]")
corre("1. Principal 2010-2022", "d_formal", "d_pnc", BASE)
corre("2. Placebo 2001-2010", "pre_formal", "d_pnc", C2001)
corre("3. Con tendencia previa como candidata", "d_formal", "d_pnc", BASE + ["pre_formal"])
corre("4. Con Bartik censal como candidato", "d_formal", "d_pnc", BASE + ["bart_formal_pp", "bart_ocup_pp"])
corre("5. Todos los pensionados no contributivos", "d_formal", "d_pnct", [c if c != "pnc_2010" else "pnct_2010" for c in BASE])
corre("6. Pensiones a menores (6-17) como exposición", "d_formal", "d_men", BASE)
corre("7. Dificultades sin pensión entre los candidatos", "d_formal", "d_pnc", [c if c != "disc_2010" else "dif_sinpen" for c in BASE])
corre("8. Candidatos originales (sin empleo total ni informal)", "d_formal", "d_pnc", BASE0)
for k in ["baja", "univ"]:
    corre(f"9. Educación {k} (sobre población)", f"d_fp_{k}", "d_pnc", BASE + [f"fp_{k}_2010"], filtro=lambda d, k=k: d[f"n_{k}_2010"] >= 200)
corre("10. Brecha baja − universitarios", "brecha_fp", "d_pnc", BASE + ["fp_baja_2010", "fp_univ_2010"], filtro=lambda d: d.n_univ_2010 >= 200)
# controles fijos de 2001 más niveles de 2010 (sin selección)
d = B.dropna(subset=["d_formal", "d_pnc"] + ["nbi01", "edu01", "agro01", "pub01", "rural01", "formal_2010", "ocup_2010", "informal_2010"])
r = ols(d, "d_formal", ["d_pnc", "nbi01", "edu01", "agro01", "pub01", "rural01", "formal_2010", "ocup_2010", "informal_2010"], fe="prov", w="pob_2010")
R.append(dict(analisis="11. Controles fijos (2001 y niveles de 2010)", regresor="d_pnc", controles="fijos", **r))
print(f"{'11. Controles fijos (2001 y niveles de 2010)':52s} b={r['b']:+.3f} se={r['se']:.3f} wild={r['p_wild']:.3f}")
pd.DataFrame(R).to_csv("data/resultados_empleo_candidatos_ampliados.csv", index=False)

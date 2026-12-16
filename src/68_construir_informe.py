"""Construye informe/PNC_empleo_y_voto.pdf desde informe/PNC_empleo_y_voto.md (pandoc + wkhtmltopdf)."""
import re, subprocess, os
css = open("src/informe.css").read()
s = open("informe/PNC_empleo_y_voto.md").read()
s = s.replace(r"$$\Delta Y_d = \alpha_p + \beta\,\Delta PNC_d + \gamma\,X_d + \varepsilon_d$$",
              "<p class='eq'>ΔY<sub>d</sub> = α<sub>p</sub> + β ΔPNC<sub>d</sub> + γ X<sub>d</sub> + ε<sub>d</sub></p>")
for a, b in [("$\\Delta Y_d$", "ΔY<sub>d</sub>"), ("$\\Delta PNC_d$", "ΔPNC<sub>d</sub>"), ("$\\alpha_p$", "α<sub>p</sub>"), ("$X_d$", "X<sub>d</sub>")]:
    s = s.replace(a, b)
open("informe/_tmp.md", "w").write(s)
subprocess.run(["pandoc", "informe/_tmp.md", "-f", "markdown-smart-implicit_figures", "-t", "html5", "--standalone",
                "--metadata", "title=Pensiones no contributivas por invalidez", "-o", "informe/_tmp.html"], check=True)
h = open("informe/_tmp.html").read()
h = re.sub(r'<header id="title-block-header">.*?</header>', "", h, flags=re.S)
h = re.sub(r"<style>.*?</style>", "", h, flags=re.S)
h = h.replace("</head>", f"<style>{css}</style></head>")
open("informe/_tmp.html", "w").write(h)
subprocess.run(["wkhtmltopdf", "--enable-local-file-access", "-q", "--page-size", "A4", "-T", "18mm", "-B", "18mm",
                "-L", "20mm", "-R", "20mm", "informe/_tmp.html", "informe/PNC_empleo_y_voto.pdf"], check=False)
for f in ("informe/_tmp.md", "informe/_tmp.html"): os.remove(f)

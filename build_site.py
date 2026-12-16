"""
Genera la página web (index.html) a partir del notebook ya ejecutado.

Uso (desde la carpeta del repositorio):
    jupyter nbconvert --to notebook --execute --inplace analisis.ipynb
    python build_site.py

No cambia ningún resultado: solo toma el texto, el código y las salidas
del notebook y los presenta con un diseño propio (menú lateral, ancho de
lectura cómodo, tablas y código con formato).
"""
import html
import re
import unicodedata
from datetime import date

import nbformat
from nbconvert.filters.markdown import markdown2html
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import PythonLexer

NOTEBOOK = "analisis.ipynb"
SALIDA = "index.html"
AUTOR = "Jair Mallma Morales"
REPO = "https://github.com/Jair1977/yolo-tusas-maiz"


def slug(texto):
    texto = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", texto.lower()).strip("-")


def render_markdown(src, toc):
    cuerpo = markdown2html(src)
    cuerpo = re.sub(r'<a class="anchor-link"[^>]*>.*?</a>', "", cuerpo, flags=re.S)

    def poner_id(m):
        nivel, contenido = m.group(1), m.group(2)
        texto = html.unescape(re.sub(r"<[^>]+>", "", contenido)).strip()
        ident = slug(texto)
        if nivel in ("2", "3"):
            toc.append((int(nivel), texto, ident))
        return f'<h{nivel} id="{ident}">{contenido}</h{nivel}>'

    return re.sub(r"<h([1-4])[^>]*>(.*?)</h\1>", poner_id, cuerpo, flags=re.S)


def render_salidas(outputs):
    partes = []
    for o in outputs:
        if o.output_type == "stream":
            partes.append(f'<pre class="out-text">{html.escape(o.text.rstrip())}</pre>')
        elif o.output_type in ("execute_result", "display_data"):
            data = o.get("data", {})
            if "image/png" in data:
                partes.append(
                    f'<figure class="out-fig"><img alt="Gráfico generado por el código anterior" '
                    f'src="data:image/png;base64,{data["image/png"]}"></figure>'
                )
            elif "text/html" in data:
                partes.append(f'<div class="out-table">{data["text/html"]}</div>')
            elif "text/plain" in data:
                partes.append(f'<pre class="out-text">{html.escape(data["text/plain"])}</pre>')
        elif o.output_type == "error":
            partes.append(f'<pre class="out-error">{html.escape(o.ename + ": " + o.evalue)}</pre>')
    return "\n".join(partes)


def main():
    nb = nbformat.read(NOTEBOOK, as_version=4)
    fmt = HtmlFormatter(style="friendly", cssclass="hl")
    toc, bloques = [], []
    titulo, intro_hecha = "", False

    for celda in nb.cells:
        if celda.cell_type == "markdown":
            src = celda.source
            if not intro_hecha and src.lstrip().startswith("# "):
                primera, _, resto = src.lstrip().partition("\n")
                titulo = primera[2:].strip()
                bloques.append(f'<section class="intro">{render_markdown(resto, toc)}</section>')
                intro_hecha = True
            else:
                bloques.append(render_markdown(src, toc))
        elif celda.cell_type == "code":
            codigo = highlight(celda.source, PythonLexer(), fmt)
            salidas = render_salidas(celda.outputs)
            bloques.append(
                '<div class="cell">'
                '<details class="code" open><summary>Código Python</summary>'
                f"{codigo}</details>"
                + (f'<div class="output">{salidas}</div>' if salidas else "")
                + "</div>"
            )

    menu = "\n".join(
        f'<a class="toc-l{n}" href="#{i}">{html.escape(t)}</a>' for n, t, i in toc
    )
    pagina = PLANTILLA.format(
        titulo=html.escape(titulo),
        autor=AUTOR,
        fecha=date(2026, 12, 16).strftime("%d/%m/%Y"),
        repo=REPO,
        menu=menu,
        contenido="\n".join(bloques),
        pygments_css=fmt.get_style_defs(".hl"),
    )
    with open(SALIDA, "w", encoding="utf-8") as f:
        f.write(pagina)
    print(f"Página escrita en {SALIDA} ({len(toc)} entradas en el menú)")


PLANTILLA = """<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo} · {autor}</title>
<meta name="description" content="Comparación de 120 modelos YOLO para medir el largo y ancho de tusas de maíz. Autor: {autor}.">
<style>
:root {{
  --bg: #f6f7f4; --paper: #ffffff; --ink: #1f2b25; --muted: #5d6b64;
  --line: #e3e8e4; --accent: #2f6f56; --accent-2: #e07a2f; --soft: #eef4f0;
  --code-bg: #f7f9f8; --radius: 12px;
}}
* {{ box-sizing: border-box; }}
html {{ scroll-behavior: smooth; scroll-padding-top: 16px; }}
body {{ margin: 0; background: var(--bg); color: var(--ink);
  font: 16px/1.65 "Segoe UI", system-ui, -apple-system, Roboto, "Helvetica Neue", Arial, sans-serif; }}
a {{ color: var(--accent); }}

/* Portada */
.hero {{ background: linear-gradient(135deg, #1f4d3c 0%, #2f6f56 60%, #4a8b6f 100%); color: #fff; }}
.hero-inner {{ max-width: 1180px; margin: 0 auto; padding: 44px 28px 38px; }}
.eyebrow {{ text-transform: uppercase; letter-spacing: .12em; font-size: 12px; opacity: .85; margin: 0 0 10px; }}
.hero h1 {{ font-size: clamp(26px, 3.4vw, 38px); line-height: 1.2; margin: 0 0 14px; max-width: 820px; font-weight: 700; }}
.meta {{ display: flex; flex-wrap: wrap; gap: 8px 22px; font-size: 14.5px; opacity: .95; }}
.meta b {{ font-weight: 600; }}
.meta a {{ color: #fff; }}

/* Estructura */
.layout {{ max-width: 1180px; margin: 0 auto; padding: 28px; display: grid;
  grid-template-columns: 240px minmax(0, 1fr); gap: 36px; align-items: start; }}
nav.toc {{ position: sticky; top: 20px; font-size: 14px; }}
nav.toc .toc-title {{ font-size: 12px; text-transform: uppercase; letter-spacing: .1em; color: var(--muted); margin: 0 0 10px; }}
nav.toc a {{ display: block; text-decoration: none; color: var(--muted); padding: 5px 10px;
  border-left: 2px solid var(--line); line-height: 1.35; }}
nav.toc a:hover {{ color: var(--accent); border-left-color: var(--accent); }}
nav.toc a.active {{ color: var(--accent); border-left-color: var(--accent); font-weight: 600; background: var(--soft); }}
nav.toc .toc-l3 {{ padding-left: 22px; font-size: 13px; }}
.toggle {{ margin-top: 16px; width: 100%; border: 1px solid var(--line); background: var(--paper);
  color: var(--ink); padding: 8px 10px; border-radius: 8px; font: inherit; font-size: 13.5px; cursor: pointer; }}
.toggle:hover {{ border-color: var(--accent); color: var(--accent); }}

main {{ background: var(--paper); border: 1px solid var(--line); border-radius: var(--radius);
  padding: 34px 44px 44px; max-width: 900px; }}
main h2 {{ font-size: 25px; margin: 48px 0 10px; padding-top: 22px; border-top: 1px solid var(--line); color: #17392c; }}
main h3 {{ font-size: 18.5px; margin: 30px 0 8px; color: #17392c; }}
main p, main li {{ max-width: 72ch; }}
main ul, main ol {{ padding-left: 22px; }}
main li {{ margin: 4px 0; }}
.intro p:first-child {{ font-size: 17.5px; color: #2b3a33; margin-top: 0; }}
blockquote {{ margin: 18px 0; padding: 12px 18px; background: var(--soft); border-left: 4px solid var(--accent); border-radius: 0 8px 8px 0; }}
hr {{ border: 0; border-top: 1px solid var(--line); margin: 34px 0 18px; }}
code {{ font-family: "Cascadia Code", Consolas, "SFMono-Regular", Menlo, monospace; font-size: .9em;
  background: var(--soft); padding: 1px 5px; border-radius: 4px; }}

/* Tarjetas de resultados */
.kpis {{ display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 12px; margin: 22px 0 8px; }}
.kpi {{ border: 1px solid var(--line); border-radius: 10px; padding: 14px 14px 12px; background: #fbfcfb; display: flex; flex-direction: column; }}
.kpi:first-child {{ background: var(--soft); border-color: #cfe0d6; }}
.kpi-label {{ font-size: 12px; color: var(--muted); text-transform: uppercase; letter-spacing: .06em; }}
.kpi-value {{ font-size: 23px; font-weight: 700; color: var(--accent); margin: 4px 0 2px; }}
.kpi-note {{ font-size: 12.5px; color: var(--muted); }}

/* Código y salidas */
.cell {{ margin: 16px 0 22px; }}
details.code {{ border: 1px solid var(--line); border-radius: 10px; background: var(--code-bg); overflow: hidden; }}
details.code summary {{ cursor: pointer; font-size: 12.5px; color: var(--muted); padding: 7px 14px;
  border-bottom: 1px solid var(--line); user-select: none; list-style: none; }}
details.code summary::before {{ content: "▾ "; }}
details.code:not([open]) summary {{ border-bottom: 0; }}
details.code:not([open]) summary::before {{ content: "▸ "; }}
.hl {{ background: transparent !important; }}
.hl pre {{ font-variant-ligatures: none; margin: 0; padding: 12px 16px; overflow-x: auto; font: 13.2px/1.55 "Cascadia Code", Consolas, Menlo, monospace; }}
.output {{ margin-top: 10px; }}
pre.out-text {{ margin: 0 0 8px; padding: 10px 14px; background: #fff; border: 1px dashed var(--line); border-radius: 8px;
  font: 13px/1.5 "Cascadia Code", Consolas, Menlo, monospace; color: #33443b; white-space: pre-wrap; }}
pre.out-error {{ color: #a12; }}
.out-fig {{ margin: 6px 0; text-align: center; }}
.out-fig img {{ max-width: 100%; height: auto; border-radius: 8px; }}
.out-table {{ overflow-x: auto; border: 1px solid var(--line); border-radius: 10px; }}
table.dataframe {{ border-collapse: collapse; width: 100%; font-size: 13.2px; font-variant-numeric: tabular-nums; }}
table.dataframe th, table.dataframe td {{ padding: 7px 10px; text-align: right; border: 0; border-bottom: 1px solid var(--line); white-space: nowrap; }}
table.dataframe thead th {{ background: #f1f5f2; color: #17392c; font-weight: 600; position: sticky; top: 0; }}
table.dataframe tbody th {{ color: var(--muted); font-weight: 500; }}
table.dataframe tbody tr:nth-child(even) {{ background: #fafcfb; }}
table.dataframe tbody tr:hover {{ background: #eef6f1; }}
main > table, main p + table {{ border-collapse: collapse; font-size: 14px; }}

footer {{ max-width: 1180px; margin: 0 auto; padding: 8px 28px 40px; color: var(--muted); font-size: 13.5px; }}

@media (max-width: 980px) {{
  .layout {{ grid-template-columns: 1fr; padding: 16px; }}
  nav.toc {{ position: static; background: var(--paper); border: 1px solid var(--line); border-radius: var(--radius); padding: 14px; }}
  main {{ padding: 22px 18px 30px; }}
  .kpis {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }}
}}
@media print {{ nav.toc, .toggle {{ display: none; }} .layout {{ display: block; }} main {{ border: 0; }} }}
{pygments_css}
</style>
</head>
<body>
<header class="hero"><div class="hero-inner">
  <p class="eyebrow">Visión artificial aplicada al cultivo de maíz</p>
  <h1>{titulo}</h1>
  <div class="meta">
    <span><b>Autor:</b> {autor}</span>
    <span><b>Fecha:</b> {fecha}</span>
    <span><b>Lenguaje:</b> Python</span>
    <span><a href="{repo}">Repositorio y código fuente ↗</a></span>
  </div>
</div></header>

<div class="layout">
  <nav class="toc" aria-label="Contenido">
    <p class="toc-title">Contenido</p>
    {menu}
    <button class="toggle" id="toggle" type="button">Ocultar código</button>
  </nav>
  <main>
{contenido}
  </main>
</div>
<footer>Trabajo individual · {autor} · Página generada desde <code>analisis.ipynb</code> con <code>build_site.py</code> y publicada con GitHub Pages.</footer>

<script>
(function () {{
  var btn = document.getElementById("toggle"), abierto = true;
  btn.addEventListener("click", function () {{
    abierto = !abierto;
    document.querySelectorAll("details.code").forEach(function (d) {{ d.open = abierto; }});
    btn.textContent = abierto ? "Ocultar código" : "Mostrar código";
  }});
  var links = Array.prototype.slice.call(document.querySelectorAll("nav.toc a"));
  var heads = links.map(function (a) {{ return document.getElementById(a.getAttribute("href").slice(1)); }});
  function marcar() {{
    var y = window.scrollY + 120, idx = 0;
    heads.forEach(function (h, i) {{ if (h && h.offsetTop <= y) idx = i; }});
    links.forEach(function (a, i) {{ a.classList.toggle("active", i === idx); }});
  }}
  window.addEventListener("scroll", marcar, {{ passive: true }}); marcar();
}})();
</script>
</body>
</html>
"""

if __name__ == "__main__":
    main()

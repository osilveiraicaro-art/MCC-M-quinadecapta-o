"""Gera as páginas publicadas pela Vercel a partir de pagina.html:
  index.html              página de vendas completa (origem padrão: orgânico)
  diagnostico/index.html  só o diagnóstico, para prospecção ativa (origem padrão: prospecção)

Uso: python3 build.py <SUPABASE_URL> <SUPABASE_PUBLISHABLE_KEY>"""
import sys, pathlib

url, key = sys.argv[1], sys.argv[2]
src = pathlib.Path("pagina.html").read_text()
src = src.replace('var SUPABASE_URL = "";', f'var SUPABASE_URL = "{url}";', 1)
src = src.replace('var SUPABASE_KEY = "";', f'var SUPABASE_KEY = "{key}";', 1)
src = src.replace('<meta name="claude:viewport-fit-sides" content="cover">\n', '')

style_end = src.index("</style>") + len("</style>")
head_part = src[:style_end]
body_part = src[style_end:]
script = body_part[body_part.index("<script>"):]


def section(html, marker):
    """Devolve a <section> que contém o marcador."""
    i = html.index(marker)
    start = html.rindex("<section", 0, i)
    end = html.index("</section>", i) + len("</section>")
    return html[start:end]


def page(head, body, extra_meta=""):
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
{extra_meta}<style>body{{margin:0}}img{{max-width:100%}}[hidden]{{display:none!important}}</style>
{head}
</head>
<body>{body}
</body>
</html>
"""


# Página de vendas
sales_meta = """<meta name="description" content="Infraestrutura de crescimento comercial com IA para clínicas médicas, odontológicas, de exames e de estética: tráfego, CRM, atendimento com IA e agentes de IA.">
<meta property="og:title" content="auge · Crescimento comercial para clínicas">
<meta property="og:description" content="Sua clínica já atrai pacientes. O problema é quantos se perdem no caminho. Calcule quanto escapa da sua operação.">
<meta name="theme-color" content="#2F43F0">
"""
pathlib.Path("index.html").write_text(page(head_part, body_part, sales_meta))

# Página só do diagnóstico (link da prospecção ativa)
defs = body_part[body_part.index('<svg width="0"'):body_part.index("</defs></svg>") + len("</defs></svg>")]
calc_sec = section(body_part, 'id="calculadora"')
quiz = section(body_part, 'id="quiz"')
quiz_box = quiz[quiz.index('<div class="quiz" id="quiz">'):quiz.rindex("</div>\n  </div>\n</section>") + len("</div>")]
diag_css = """<style>
.dhero{padding-block:clamp(48px,7vw,84px) clamp(230px,26vw,330px);text-align:center}\n.dhero .wrap{align-items:center}\n.dhero .lede{margin-inline:auto}\n.dhero .pillars-line{justify-content:center}
.dhero .wrap{display:flex;flex-direction:column;gap:18px;max-width:860px}
.dhero h1{font-size:clamp(1.9rem,4.4vw,3.1rem)}
.dquiz{margin-top:clamp(-116px,-9vw,-76px);padding-bottom:clamp(48px,7vw,80px);position:relative;z-index:2}
.dquiz .wrap{max-width:860px}
.dfoot{padding-block:26px}
.dfoot .wrap{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;align-items:center}
.dfoot a{font-weight:700;color:#FFFFFF}
</style>"""
title_base = "Descubra em 2 minutos onde a sua clínica perde pacientes"
diag_body = f"""

{defs}

<header class="top">
  <div class="wrap">
    <span class="logo"><svg aria-hidden="true"><use href="#auge-ic"/></svg><b>auge</b><em>/ comercial</em></span>
    <span class="fine">Diagnóstico gratuito · 2 minutos</span>
  </div>
</header>

<main>
<section class="dhero s-azul">
  <div class="wrap">
    <span class="eyebrow">Diagnóstico comercial da clínica</span>
    <h1><span data-personal="Descubra em 2 minutos">Descubra em 2 minutos</span> <b>onde a sua clínica perde pacientes</b></h1>
    <p class="lede muted">Responda algumas perguntas sobre a operação comercial. No final, você vê a nota da clínica, os pontos que mais pesam e agenda uma reunião pelo WhatsApp.</p>
    <div class="pillars-line"><span>Gratuito</span><span>Leva 2 minutos</span><span>Resultado na hora</span></div>
  </div>
</section>

<section class="dquiz">
  <div class="wrap">
    {quiz_box}
  </div>
</section>

{calc_sec}
</main>

<footer class="dfoot s-tinta">
  <div class="wrap">
    <span class="logo"><svg aria-hidden="true"><use href="#auge-ic"/></svg><b>auge</b><em>/ comercial</em></span>
    <a href="/">Conhecer a infraestrutura completa</a>
  </div>
</footer>

{script.replace('var PAGE_ORIGEM = "orgânico";', 'var PAGE_ORIGEM = "prospecção";', 1)}"""
diag_head = head_part.replace("<title>auge · Crescimento Comercial</title>",
                              "<title>auge · Diagnóstico Comercial</title>", 1) + "\n" + diag_css
diag_meta = '<meta name="robots" content="noindex">\n<meta name="theme-color" content="#2F43F0">\n<meta property="og:title" content="Diagnóstico comercial da clínica">\n<meta property="og:description" content="Descubra em 2 minutos onde a sua clínica perde pacientes.">\n'
pathlib.Path("diagnostico").mkdir(exist_ok=True)
pathlib.Path("diagnostico/index.html").write_text(page(diag_head, diag_body, diag_meta))
print("ok: index.html, diagnostico/index.html")

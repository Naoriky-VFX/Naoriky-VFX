# Gera os cards do perfil (assets/cards/*.png, 1280x800) e as frases animadas (assets/digitando*.svg).
# Uso (na raiz do repositório): python assets/fontes/gerar_cards.py
# Todos os cards têm o mesmo fundo do banner, a mesma moldura e a cor de cada projeto.
import html, json
from pathlib import Path
from playwright.sync_api import sync_playwright

RAIZ = Path(__file__).resolve().parents[2]
A = lambda rel: (RAIZ / rel).resolve().as_uri()

# arquivo, imagem, nome, etiqueta, cor
CARDS = [
    ("bspa", "assets/fontes/bspa-hero.png", "Metodologia BSPA", "código aberto", "#29D7FF"),
    ("selene", "assets/fontes/selene.png", "SELENE", "código aberto", "#A98BFF"),
    ("portfolio", "assets/fontes/portfolio.jpg", "Portfólio", "site no ar", "#4FA3FF"),
    ("horadrins", "assets/horadrins.jpg", "Diablo 4 Horadrins", "site no ar", "#E5484D"),
    ("geralt", "assets/bot-geralt.jpg", "Geralt", "código privado", "#F2A65A"),
    ("ubs", "assets/bot-esus.jpg", "Atendente UBS", "código privado", "#3FB68B"),
    ("financiamento", "assets/bot-financiamento.jpg", "Assistente de Financiamento", "código privado", "#5FD3B0"),
    ("tifa", "assets/bot-tifa.jpg", "Tifa", "código privado", "#F07BB4"),
    ("d4builds", "assets/d4builds.jpg", "Horadrins D4 Builds", "código privado", "#E8A33D"),
]
ETIQUETA_EN = {"código aberto": "open source", "site no ar": "live site", "código privado": "private code"}

PAGINA = """<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@600;700&family=IBM+Plex+Mono:wght@500&display=swap" rel="stylesheet">
<style>
*{box-sizing:border-box;margin:0}
html,body{width:1280px;height:800px;overflow:hidden}
body{background:radial-gradient(900px 500px at 85% -10%,#12345A 0,transparent 65%),
 radial-gradient(#173350 1.2px,transparent 1.6px) 0 0/26px 26px,#08121F;font-family:'Space Grotesk',sans-serif;color:#EAF2FA}
.topo{height:92px;display:flex;align-items:center;gap:16px;padding:0 48px}
.ponto{width:16px;height:16px;border-radius:50%;background:COR;box-shadow:0 0 18px COR}
.nome{font-size:34px;font-weight:700;letter-spacing:-.02em}
.tag{margin-left:auto;font:500 17px 'IBM Plex Mono',monospace;color:COR;border:1.5px solid COR;border-radius:999px;padding:6px 16px;background:#0B1A2Ecc}
.moldura{position:absolute;left:48px;right:48px;top:92px;bottom:40px;border-radius:22px;overflow:hidden;
 border:2px solid COR;box-shadow:0 0 0 6px #0B1A2E,0 0 60px -10px COR}
.moldura img{width:100%;height:100%;object-fit:cover;object-position:top;display:block}
</style></head><body><div class="topo"><span class="ponto"></span><span class="nome">NOME</span><span class="tag">TAG</span></div>
<div class="moldura"><img src="IMG"></div></body></html>"""


def svg_digitando(frases, cor="#29D7FF", largura=900, altura=56, tam=24, ciclo=3.2):
    """Frases que se digitam sozinhas (CSS dentro do SVG; o GitHub mostra a animação)."""
    n, total, cw = len(frases), len(frases) * ciclo, tam * 0.55
    css, corpo = [], []
    for i, f in enumerate(frases):
        w = len(f) * cw
        x0 = (largura - w) / 2
        ini, fim = i / n * 100, (i + 1) / n * 100
        dig = ini + (fim - ini) * 0.35
        css.append(f"@keyframes v{i}{{0%,{ini:.2f}%{{opacity:0}}{ini+0.01:.2f}%,{fim-0.01:.2f}%{{opacity:1}}{fim:.2f}%,100%{{opacity:0}}}}"
                   f"@keyframes w{i}{{0%,{ini:.2f}%{{width:0}}{dig:.2f}%,100%{{width:{w+4:.0f}px}}}}"
                   f"@keyframes k{i}{{0%,{ini:.2f}%{{transform:translateX(0)}}{dig:.2f}%,100%{{transform:translateX({w+4:.0f}px)}}}}"
                   f".g{i}{{animation:v{i} {total}s infinite}}.r{i}{{animation:w{i} {total}s infinite;animation-timing-function:steps({len(f)})}}.k{i}{{animation:k{i} {total}s infinite;animation-timing-function:steps({len(f)})}}")
        corpo.append(f'<g class="g{i}"><clipPath id="c{i}"><rect class="r{i}" x="{x0:.0f}" y="0" height="{altura}" width="0"/></clipPath>'
                     f'<text x="{x0:.0f}" y="{altura*0.66:.0f}" clip-path="url(#c{i})">{html.escape(f)}</text>'
                     f'<rect class="k{i} cur" x="{x0:.0f}" y="{altura*0.22:.0f}" width="3" height="{altura*0.56:.0f}"/></g>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{largura}" height="{altura}" viewBox="0 0 {largura} {altura}">'
            f'<style>text{{font:500 {tam}px Consolas,"Courier New",monospace;fill:#3FA9D9}}.cur{{fill:{cor}}}'
            f'{"".join(css)}'
            '@media (prefers-reduced-motion:reduce){*{animation:none!important}}</style>'
            + "".join(corpo) + "</svg>")


FRASES = {
    "": ["Agentes de IA que trabalham em equipe", "Bots de WhatsApp rodando 24 horas",
         "SaaS, painéis e automações do zero", "Criador da Metodologia BSPA"],
    ".en": ["AI agents that work as a team", "WhatsApp bots running 24/7",
            "SaaS, dashboards and automations from scratch", "Creator of the BSPA Methodology"],
}

if __name__ == "__main__":
    (RAIZ / "assets/cards").mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(channel="msedge")
        pg = b.new_page(viewport={"width": 1280, "height": 800})
        for arq, img, nome, tag, cor in CARDS:
            for suf, rot in (("", tag), (".en", ETIQUETA_EN[tag])):
                pagina = PAGINA.replace("COR", cor).replace("NOME", html.escape(nome)).replace("TAG", rot).replace("IMG", A(img))
                f = RAIZ / "assets/cards" / "tmp.html"
                f.write_text(pagina, encoding="utf-8")
                pg.goto(f.as_uri(), wait_until="networkidle")
                pg.screenshot(path=str(RAIZ / f"assets/cards/{arq}{suf}.jpg"), type="jpeg", quality=88)
        (RAIZ / "assets/cards/tmp.html").unlink()
        b.close()
    for suf, fr in FRASES.items():
        (RAIZ / f"assets/digitando{suf}.svg").write_text(svg_digitando(fr), encoding="utf-8")
    print("ok", len(CARDS) * 2, "cards")

"""Redesenha o logo da AFEVE em SVG vetorial (texto convertido em curvas).

Uso (na raiz do repositório):
    mkdir -p ferramentas/fontes
    curl -sSLo ferramentas/fontes/Montserrat.ttf "https://github.com/google/fonts/raw/main/ofl/montserrat/Montserrat%5Bwght%5D.ttf"
    uv run --no-project --with fonttools python ferramentas/gerar_logo.py ferramentas/fontes/Montserrat.ttf ferramentas/saida

Gera afeve-logo.svg, afeve-logo-fundo-escuro.svg e afeve-simbolo.svg na pasta de saída;
confira e copie para marca/."""
import math
import sys
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

FONT = Path(sys.argv[1])
OUT = Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)

BROWN = "#6b3f17"
AMBER = "#b57a1e"
GOLD = "#e8a80f"
TEXT = "#7a4a1c"
SUB = "#8b6a2b"

CX, CY, R = 319, 244, 128


def font_at(wght):
    f = TTFont(FONT)
    return instantiateVariableFont(f, {"wght": wght})


def text_path(font, text, x, baseline, cap_h, tracking=0.0, skip=()):
    """Return (svg path d, width) of text laid out from x, sized so caps are cap_h tall."""
    gs = font.getGlyphSet()
    cmap = font.getBestCmap()
    cap = font["OS/2"].sCapHeight
    s = cap_h / cap
    hmtx = font["hmtx"]
    d, pen_x = [], x
    for i, ch in enumerate(text):
        if ch == " ":
            pen_x += hmtx[cmap[ord(" ")]][0] * s + tracking
            continue
        g = cmap[ord(ch)]
        if i not in skip:
            sp = SVGPathPen(gs)
            gs[g].draw(TransformPen(sp, (s, 0, 0, -s, pen_x, baseline)))
            d.append(sp.getCommands())
        pen_x += hmtx[g][0] * s + tracking
    return " ".join(d), pen_x - tracking - x


def text_width(font, text, cap_h, tracking=0.0):
    return text_path(font, text, 0, 0, cap_h, tracking)[1]


def star_points(cx, cy, r_out, r_in, n=5, rot=-90):
    pts = []
    for k in range(n * 2):
        r = r_out if k % 2 == 0 else r_in
        a = math.radians(rot + k * 180 / n)
        pts.append(f"{cx + r * math.cos(a):.2f},{cy + r * math.sin(a):.2f}")
    return " ".join(pts)


def sparkle(cx, cy, r):
    k = r * 0.22
    return (f"M{cx},{cy - r} Q{cx + k},{cy - k} {cx + r},{cy} Q{cx + k},{cy + k} {cx},{cy + r} "
            f"Q{cx - k},{cy + k} {cx - r},{cy} Q{cx - k},{cy - k} {cx},{cy - r}Z")


LEFT_ADULT = ("M211,168 C222,190 238,206 262,212 C280,216 296,220 304,232 "
              "C280,236 262,250 256,272 C250,302 266,334 296,352 "
              "C302,356 307,362 310,371.7 A128,128 0 0 1 211,168Z")
CHILD = ("M276,246 C268,250 266,258 272,266 C282,280 292,288 298,292 L300,330 "
         "C300,336 304,340 310,340 L330,340 C336,340 340,336 340,330 L342,292 "
         "C348,288 358,280 368,266 C374,258 372,250 364,246 C358,243 352,248 348,256 "
         "C342,268 332,276 320,276 C308,276 298,268 292,256 C288,248 282,243 276,246Z")


def emblem():
    return f"""
  <g id="simbolo">
    <g fill="{GOLD}">
      <path d="{sparkle(226, 136, 8)}"/><path d="{sparkle(247, 104, 6)}"/>
      <path d="{sparkle(356, 86, 6)}"/><path d="{sparkle(410, 136, 8)}"/>
      <circle cx="282" cy="85" r="3"/><circle cx="391" cy="102" r="3"/>
    </g>
    <polygon points="{star_points(319, 136, 64, 25)}" fill="none" stroke="{GOLD}" stroke-width="9" stroke-linejoin="miter"/>
    <path d="{LEFT_ADULT}" fill="{BROWN}"/>
    <circle cx="246" cy="181" r="22" fill="{BROWN}"/>
    <path d="{LEFT_ADULT}" fill="{AMBER}" transform="matrix(-1 0 0 1 638 0)"/>
    <circle cx="392" cy="181" r="22" fill="{AMBER}"/>
    <path d="{CHILD}" fill="{GOLD}"/>
    <circle cx="320" cy="248" r="19" fill="{GOLD}"/>
  </g>"""


def wordmark():
    big = font_at(400)
    small = font_at(500)
    cap, track = 74, 22
    w = text_width(big, "AFEVE", cap, track)
    x0 = CX - w / 2
    base = 470
    d, _ = text_path(big, "AFEVE", x0, base, cap, track, skip={0})
    a_w = text_width(big, "A", cap)
    # "A" desenhado à mão: sem travessão, com o arco dourado por baixo
    stem = 8.4
    ax0, ax1, apex = x0, x0 + a_w, x0 + a_w / 2
    a_path = (f"M{ax0:.1f},{base} L{apex - stem * .62:.1f},{base - cap} L{apex + stem * .62:.1f},{base - cap} "
              f"L{ax1:.1f},{base} L{ax1 - stem * 1.15:.1f},{base} L{apex:.1f},{base - cap + stem * 1.9:.1f} "
              f"L{ax0 + stem * 1.15:.1f},{base}Z")
    # arco dourado: faixa curva de espessura quase constante, cortada rente ao contorno do A
    swoosh = (f"M{ax0 - 6:.1f},{base - 13} Q{apex:.1f},{base - 32} {ax1 + 6:.1f},{base - 13} "
              f"L{ax1 + 6:.1f},{base - 5} Q{apex:.1f},{base - 23} {ax0 - 6:.1f},{base - 5}Z")
    a_outline = (f"M{ax0:.1f},{base} L{apex - stem * .62:.1f},{base - cap} "
                 f"L{apex + stem * .62:.1f},{base - cap} L{ax1:.1f},{base}Z")
    rule_y = 494
    rx0, rx1 = x0 - 4, x0 + w + 4
    rule = (f'<path d="M{rx0:.1f},{rule_y} H{CX - 16} M{CX + 16},{rule_y} H{rx1:.1f}" stroke="{GOLD}" stroke-width="1.6"/>'
            f'<polygon points="{star_points(CX, rule_y, 8, 3.2)}" fill="{GOLD}"/>')
    lines = ["ASSOCIAÇÃO DE FAMÍLIAS", "DA EMEI VILA ESTRELA"]
    sub = []
    for i, line in enumerate(lines):
        sc, st = 17, 5.2
        lw = text_width(small, line, sc, st)
        sd, _ = text_path(small, line, CX - lw / 2, 534 + i * 32, sc, st)
        sub.append(sd)
    return f"""
  <g id="nome">
    <clipPath id="contorno-a"><path d="{a_outline}"/></clipPath>
    <path d="{swoosh}" fill="{GOLD}" clip-path="url(#contorno-a)"/>
    <path d="{a_path} {d}" fill="{TEXT}"/>
    {rule}
    <path d="{' '.join(sub)}" fill="{SUB}"/>
  </g>"""


def svg(view, body, bg=None):
    rect = f'<rect x="-1000" y="-1000" width="3000" height="3000" fill="{bg}"/>' if bg else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{view}">'
            f'<title>AFEVE, Associação de Famílias da EMEI Vila Estrela</title>{rect}{body}\n</svg>\n')


E, W = emblem(), wordmark()
(OUT / "afeve-logo.svg").write_text(svg("60 40 518 580", E + W))
(OUT / "afeve-logo-fundo-escuro.svg").write_text(svg("60 40 518 580", E + W, "#000000"))
(OUT / "afeve-simbolo.svg").write_text(svg("181 56 276 326", E))
print("ok")

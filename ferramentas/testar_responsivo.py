"""Mede o hero da AFEVE em vários viewports (com emulação mobile) e tira prints.
Uso (na raiz do repositório):
    uv run --no-project --with playwright python ferramentas/testar_responsivo.py index.html ferramentas/prints
"""
import json
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

PAGE = Path(sys.argv[1]).resolve().as_uri()
OUT = Path(sys.argv[2]); OUT.mkdir(parents=True, exist_ok=True)

# (nome, largura, altura útil, mobile). Alturas de celular já descontam as barras do navegador.
VIEWPORTS = [
    ("desktop-1920x1080", 1920, 970, False),
    ("desktop-1440x900", 1440, 790, False),
    ("notebook-1366x768", 1366, 657, False),
    ("notebook-1280x720", 1280, 610, False),
    ("tablet-1024x768", 1024, 768, True),
    ("tablet-768x1024", 768, 1024, True),
    ("iphone-pro-max-430x932", 430, 739, True),
    ("iphone-390x844", 390, 664, True),
    ("pixel-412x915", 412, 780, True),
    ("iphone-se-375x667", 375, 553, True),
    ("android-360x640", 360, 560, True),
    ("small-320x568", 320, 460, True),
    ("landscape-844x390", 844, 340, True),
]

JS = """() => {
  const q = s => document.querySelector(s).getBoundingClientRect();
  const f = q('.first'), a = q('.actions'), st = q('.star'), h1 = q('.hero h1');
  const d = document.documentElement;
  return {first: Math.round(f.height), vh: innerHeight, extra: Math.round(f.height - innerHeight),
          actionsBottom: Math.round(a.bottom), gapBelowActions: Math.round(f.bottom - a.bottom),
          logoW: Math.round(st.width), h1: getComputedStyle(document.querySelector('.hero h1')).fontSize,
          h1Right: Math.round(h1.right), hscroll: d.scrollWidth > innerWidth};
}"""

TOLERANCIA = 4  # px que o hero pode passar da tela (arredondamentos)
falhas = 0

with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome")
    for name, w, h, mobile in VIEWPORTS:
        ctx = b.new_context(viewport={"width": w, "height": h}, device_scale_factor=2 if mobile else 1,
                            is_mobile=mobile, has_touch=mobile)
        pg = ctx.new_page()
        pg.goto(PAGE)
        pg.wait_for_timeout(1200)
        m = pg.evaluate(JS)
        ok = m["extra"] <= TOLERANCIA and not m["hscroll"]
        falhas += not ok
        print(f"{'OK ' if ok else '!! '}{name:26} {json.dumps(m)}")
        pg.screenshot(path=str(OUT / f"{name}.png"))
        ctx.close()
    b.close()

print(f"\n{len(VIEWPORTS) - falhas}/{len(VIEWPORTS)} viewports ok")
sys.exit(1 if falhas else 0)

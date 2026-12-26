"""Colagem 3D (24/12/2026): junta as imagens reais da colagem.
- Jorge recortado da foto (polígono traçado à mão + borda branca de papel)
- prints de páginas públicas reais de vagas de Forward Deployed Engineer (sem inventar nada)
Uso: python coletar.py
"""
import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
HERE = Path(__file__).resolve().parent; OUT = HERE / "img"; OUT.mkdir(exist_ok=True)
FOTO = HERE / ".." / ".." / ".." / "identidade-visual" / "kit" / "foto-perfil-jorge" / "1-principal-fundo-original.png"
PTS = [(400, 105), (470, 78), (560, 68), (640, 92), (690, 150), (702, 230), (708, 300), (692, 352), (670, 420), (662, 482), (700, 518), (780, 560), (880, 636),
       (960, 700), (1012, 800), (1050, 950), (1066, 1080), (104, 1080), (118, 950), (150, 800), (190, 680), (262, 618), (352, 558), (430, 510), (440, 470),
       (410, 422), (386, 362), (370, 300), (364, 240), (370, 185)]
im = Image.open(FOTO).convert("RGB"); pad = 40
big = Image.new("RGB", (im.width + 2 * pad, im.height + 2 * pad), "white"); big.paste(im, (pad, pad))
m = Image.new("L", big.size, 0); ImageDraw.Draw(m).polygon([(x + pad, y + pad) for x, y in PTS], fill=255); m = m.filter(ImageFilter.GaussianBlur(1.2))
border = m.filter(ImageFilter.MaxFilter(41)).filter(ImageFilter.GaussianBlur(1.5))
out = Image.new("RGBA", big.size, (0, 0, 0, 0)); white = Image.new("RGBA", big.size, (252, 250, 244, 255))
out = Image.composite(white, out, border); person = big.convert("RGBA"); out = Image.composite(person, out, m)
out = out.crop(out.getbbox()); out.save(OUT / "jorge-recorte.png"); print("jorge", out.size)
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(viewport={"width": 1000, "height": 1400}, device_scale_factor=2)
    for nome, url, alvo in [("lever-palantir", "https://jobs.lever.co/palantir", "Forward Deployed"),
                            ("ashby-openai", "https://jobs.ashbyhq.com/openai", "Forward Deployed")]:
        try:
            pg.goto(url, timeout=45000, wait_until="networkidle"); pg.wait_for_timeout(1500)
            pg.screenshot(path=str(OUT / f"{nome}-pagina.png"))
            els = pg.get_by_text(alvo).all()[:6]; print(nome, "achou", len(els))
            for k, el in enumerate(els):
                box = el.bounding_box()
                if not box or box["width"] < 40: continue
                pg.screenshot(path=str(OUT / f"{nome}-{k}.png"), clip=dict(x=max(0, box["x"] - 30), y=max(0, box["y"] - 24), width=min(980, box["width"] + 360), height=box["height"] + 60))
        except Exception as e: print(nome, "falhou", e)
    b.close()

"""Identidade visual v3 (24/12/2026, Jorge: "vamos definir identidade visual antes de aplicar em todos").
4 direções x 3 quadros-chave (gancho, conteúdo, dado), mesmo episódio (C01 certificações), renderizados como PNG 1080x1920.
Uso: python quadros.py <pasta_saida>
"""
import os, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
HERE = Path(__file__).resolve().parent; FD = (HERE / ".." / ".." / ".." / "identidade-visual" / "fontes").resolve()
FACE = (FD / ".." / "kit" / "foto-perfil-jorge" / "1-principal-fundo-original.png").resolve().as_uri()
out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
FONTS = "".join(f"@font-face{{font-family:{n};font-weight:{w};{st}src:url('{(FD / f).as_uri()}')}}" for n, w, f, st in [
  ("M", 600, "manrope-latin-600-normal.woff", ""), ("M", 800, "manrope-latin-800-normal.woff", ""), ("Mono", 500, "ibm-plex-mono-latin-500-normal.woff", ""),
  ("Ser", 400, "../rebranding-2026-12/is-italic.woff2", "font-style:italic;"), ("Hand", 700, "caveat-latin-700-normal.woff", ""), ("Srf", 700, "source-serif-4-latin-700-normal.woff", "")])
GRAIN = "url(\"data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/></filter><rect width='100%' height='100%' filter='url(%23n)' opacity='.5'/></svg>\")"
BASE = f"""{FONTS}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:M}}
.grain{{position:absolute;inset:0;background:{GRAIN};mix-blend-mode:overlay;opacity:.35;pointer-events:none}}
.cap{{position:absolute;left:60px;right:60px;top:1180px;text-align:center;font:800 76px/1.1 M;letter-spacing:-2px}}
.cap b{{padding:0 10px;border-radius:10px}}"""
# ---------- conteúdo dos 3 quadros (igual em todas as direções) ----------
def frames(th):
    return [
      f"""<div class="k">VAGAS QUE PEDIAM ESSA PROVA</div><div class="hook">PARE DE<br>ESTUDAR PRA<br><span class="hl">ESSA PROVA</span></div>{th.get('hookx','')}<div class="cap">Tem certificação de IA que <b>saiu de linha</b></div>""",
      f"""<div class="cnt">2/3</div><div class="ttl">Degrau 2 · <i>quem constrói</i></div><div class="card"><div class="lbl">MICROSOFT</div><div class="big">AI-103</div><div class="sub">substituiu a AI-102, a que mais cresceu em vagas</div></div><div class="card c2"><div class="lbl">AWS</div><div class="big sm">ML Engineer Associate</div></div><div class="cap">a que mais <b>cresceu</b> em vagas</div>""",
      f"""<div class="ttl">Um <i>cuidado</i></div><div class="num">−86%</div><div class="bars"><div class="b1"><span>antes</span></div><div class="b2"><span>agora</span></div></div><div class="src">vagas nos EUA que pediam a AWS ML Specialty · CertDemand 2026</div><div class="cap">não estude pra prova que <b>acabou</b></div>"""]
THEMES = {
 "A-editorial-escuro": dict(nome="Editorial escuro", css="""body{background:#0B0B0C;color:#F4F1EA}
  .k{position:absolute;top:300px;left:80px;font:500 30px Mono;color:#FFC93C;letter-spacing:3px}
  .hook{position:absolute;top:380px;left:80px;right:60px;font:800 150px/.95 M;letter-spacing:-6px}.hl{color:#0B0B0C;background:#FFC93C;padding:4px 14px 0;display:inline-block;margin-top:14px}
  .line{position:absolute;left:80px;right:80px;top:1020px;height:2px;background:#333}
  .cnt{position:absolute;top:140px;right:80px;font:500 34px Mono;color:#FFC93C}.ttl{position:absolute;top:220px;left:80px;font:800 84px M;letter-spacing:-3px}.ttl i{font:400 92px Ser;color:#FFC93C}
  .card{position:absolute;left:80px;right:80px;top:420px;border-top:2px solid #FFC93C;padding-top:30px}.card.c2{top:820px;border-color:#444}
  .lbl{font:500 30px Mono;color:#9A968C;letter-spacing:3px}.big{font:800 190px/.9 M;letter-spacing:-8px;margin-top:10px}.big.sm{font-size:96px;letter-spacing:-3px}.sub{font:600 40px M;color:#9A968C;margin-top:16px}
  .num{position:absolute;top:340px;left:70px;font:800 330px/.9 M;letter-spacing:-16px;color:#FF5A4A}
  .bars{position:absolute;left:80px;right:80px;top:780px;height:300px;display:flex;align-items:flex-end;gap:40px}.bars div{flex:1;position:relative}.b1{height:100%;background:#F4F1EA}.b2{height:14%;background:#FF5A4A}
  .bars span{position:absolute;bottom:-56px;left:0;font:500 30px Mono;color:#9A968C}.src{position:absolute;top:1130px;left:80px;right:80px;font:500 24px Mono;color:#77736A}
  .cap{color:#F4F1EA;top:1420px}.cap b{background:#FFC93C;color:#0B0B0C}""", hookx='<div class="line"></div>'),
 "B-vidro-tech": dict(nome="Vidro tech (gradiente + vidro)", css="""body{background:radial-gradient(900px 900px at 15% 20%,#3B2BFF 0,transparent 60%),radial-gradient(800px 800px at 90% 70%,#00C2FF 0,transparent 55%),radial-gradient(700px 700px at 50% 110%,#FF4FD8 0,transparent 60%),#070815;color:#fff}
  .k{position:absolute;top:330px;left:0;right:0;text-align:center;font:500 30px Mono;color:#9FB4FF;letter-spacing:3px}
  .hook{position:absolute;top:400px;left:60px;right:60px;text-align:center;font:800 140px/.98 M;letter-spacing:-5px;text-shadow:0 10px 60px rgba(80,90,255,.6)}.hl{background:linear-gradient(90deg,#7CF5FF,#B79CFF);-webkit-background-clip:text;color:transparent}
  .cnt{position:absolute;top:150px;left:0;right:0;text-align:center;font:500 32px Mono;color:#9FB4FF}.ttl{position:absolute;top:220px;left:0;right:0;text-align:center;font:800 80px M;letter-spacing:-3px}.ttl i{font:400 88px Ser;color:#7CF5FF}
  .card{position:absolute;left:90px;right:90px;top:420px;padding:50px;border-radius:44px;background:rgba(255,255,255,.08);border:1.5px solid rgba(255,255,255,.22);backdrop-filter:blur(30px);box-shadow:0 30px 80px rgba(0,0,0,.4),inset 0 1px 0 rgba(255,255,255,.3)}
  .card.c2{top:900px;left:180px;right:120px;padding:34px 44px}.lbl{font:500 28px Mono;color:#9FB4FF;letter-spacing:3px}.big{font:800 170px/.95 M;letter-spacing:-7px}.big.sm{font-size:64px;letter-spacing:-2px}.sub{font:600 36px M;color:#C9D2FF;margin-top:14px}
  .num{position:absolute;top:360px;left:0;right:0;text-align:center;font:800 300px/.9 M;letter-spacing:-14px;background:linear-gradient(180deg,#FF8A8A,#FF3D6E);-webkit-background-clip:text;color:transparent}
  .bars{position:absolute;left:200px;right:200px;top:760px;height:300px;display:flex;align-items:flex-end;gap:50px}.bars div{flex:1;position:relative;border-radius:24px}.b1{height:100%;background:rgba(255,255,255,.18);border:1.5px solid rgba(255,255,255,.3)}.b2{height:14%;background:linear-gradient(180deg,#FF8A8A,#FF3D6E)}
  .bars span{position:absolute;bottom:-56px;left:0;right:0;text-align:center;font:500 28px Mono;color:#9FB4FF}.src{position:absolute;top:1130px;left:0;right:0;text-align:center;font:500 24px Mono;color:#8C96C8}
  .cap{color:#fff;top:1430px;text-shadow:0 6px 30px rgba(0,0,0,.6)}.cap b{background:rgba(124,245,255,.25);border:1.5px solid rgba(124,245,255,.6)}"""),
 "C-caderno-do-jorge": dict(nome="Caderno do Jorge (papel + marca-texto)", css="""body{background:#F6F1E6 repeating-linear-gradient(transparent 0 70px,rgba(80,120,200,.18) 70px 72px);color:#16181D}
  body:before{content:'';position:absolute;top:0;bottom:0;left:120px;width:3px;background:rgba(220,80,80,.45)}
  .k{position:absolute;top:290px;left:160px;font:700 52px Hand;color:#D0453A;transform:rotate(-3deg)}
  .hook{position:absolute;top:380px;left:160px;right:60px;font:800 132px/1.02 M;letter-spacing:-5px}.hl{background:linear-gradient(transparent 55%,#FFD84A 55%,#FFD84A 92%,transparent 92%)}
  .circ{position:absolute;top:820px;left:480px;width:460px;height:150px;border:6px solid #D0453A;border-radius:50%;transform:rotate(-4deg)}
  .cnt{position:absolute;top:150px;right:80px;font:700 56px Hand;color:#D0453A}.ttl{position:absolute;top:210px;left:160px;font:800 80px M;letter-spacing:-3px}.ttl i{font:400 90px Ser}
  .card{position:absolute;left:170px;right:90px;top:420px;padding:44px;background:#fff;box-shadow:0 20px 40px rgba(0,0,0,.12);transform:rotate(-1.5deg)}.card:before{content:'';position:absolute;top:-24px;left:40%;width:170px;height:46px;background:rgba(255,216,74,.7);transform:rotate(3deg)}
  .card.c2{top:880px;left:260px;transform:rotate(2deg);padding:30px 40px}.lbl{font:500 26px Mono;color:#888;letter-spacing:2px}.big{font:800 160px/.95 M;letter-spacing:-7px}.big.sm{font-size:60px;letter-spacing:-2px}.sub{font:700 46px Hand;color:#D0453A;margin-top:10px}
  .num{position:absolute;top:330px;left:150px;font:800 300px/.9 M;letter-spacing:-14px;color:#D0453A}
  .bars{position:absolute;left:200px;right:160px;top:770px;height:300px;display:flex;align-items:flex-end;gap:50px;border-bottom:5px solid #16181D}.bars div{flex:1;position:relative}.b1{height:100%;background:repeating-linear-gradient(45deg,#16181D 0 6px,transparent 6px 18px);border:5px solid #16181D}.b2{height:14%;background:#D0453A}
  .bars span{position:absolute;bottom:-70px;left:0;font:700 46px Hand}.src{position:absolute;top:1140px;left:160px;right:80px;font:500 24px Mono;color:#777}
  .cap{top:1420px;left:140px}.cap b{background:#FFD84A}""", hookx=''),
 "D-pop-bold": dict(nome="Pop bold (cor chapada + contorno preto)", css="""body{background:#2F5BEA;color:#14161A}
  .k{position:absolute;top:290px;left:70px;font:800 34px M;background:#14161A;color:#FFC93C;padding:10px 20px;border-radius:12px;transform:rotate(-2deg)}
  .hook{position:absolute;top:400px;left:60px;right:60px;font:800 146px/.98 M;letter-spacing:-6px;color:#fff;-webkit-text-stroke:5px #14161A;text-shadow:10px 10px 0 #14161A}.hl{color:#FFC93C}
  .stk{position:absolute;top:1000px;right:90px;width:220px;height:220px;border-radius:50%;background:#FF5A4A;border:6px solid #14161A;box-shadow:10px 10px 0 #14161A;display:flex;align-items:center;justify-content:center;font:800 54px/1 M;color:#fff;text-align:center;transform:rotate(12deg)}
  .cnt{position:absolute;top:150px;right:70px;font:800 40px M;background:#fff;border:5px solid #14161A;border-radius:14px;padding:4px 16px;box-shadow:6px 6px 0 #14161A}.ttl{position:absolute;top:240px;left:70px;font:800 84px M;letter-spacing:-3px;color:#fff;text-shadow:6px 6px 0 #14161A}.ttl i{font:400 92px Ser;color:#FFC93C}
  .card{position:absolute;left:70px;right:70px;top:430px;padding:44px;background:#FFC93C;border:6px solid #14161A;border-radius:34px;box-shadow:14px 14px 0 #14161A}
  .card.c2{top:900px;left:180px;background:#fff;padding:30px 40px}.lbl{font:800 30px M;letter-spacing:2px}.big{font:800 180px/.95 M;letter-spacing:-8px}.big.sm{font-size:62px;letter-spacing:-2px}.sub{font:600 40px M;margin-top:12px}
  .num{position:absolute;top:350px;left:60px;font:800 320px/.9 M;letter-spacing:-14px;color:#FF5A4A;-webkit-text-stroke:7px #14161A;text-shadow:14px 14px 0 #14161A}
  .bars{position:absolute;left:120px;right:120px;top:780px;height:300px;display:flex;align-items:flex-end;gap:50px}.bars div{flex:1;position:relative;border:6px solid #14161A;border-radius:18px;box-shadow:10px 10px 0 #14161A}.b1{height:100%;background:#fff}.b2{height:14%;background:#FF5A4A}
  .bars span{position:absolute;bottom:-70px;left:0;font:800 34px M;color:#fff}.src{position:absolute;top:1150px;left:70px;right:70px;font:500 24px Mono;color:#DDE5FF}
  .cap{top:1420px;color:#fff;text-shadow:5px 5px 0 #14161A}.cap b{background:#FFC93C;color:#14161A;text-shadow:none;border:5px solid #14161A}""", hookx='<div class="stk">NÃO<br>CAIA<br>NESSA</div>'),
}
with sync_playwright() as pw:
    b = pw.chromium.launch(args=["--allow-file-access-from-files"]); pg = b.new_page(viewport={"width": 1080, "height": 1920})
    for key, th in THEMES.items():
        for j, body in enumerate(frames(th)):
            html = f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{BASE}{th['css']}</style></head><body>{body}<div class='grain'></div></body></html>"
            p = out / f"_{key}-{j}.html"; p.write_text(html, encoding="utf-8")
            pg.goto(p.as_uri()); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300); pg.screenshot(path=str(out / f"{key}-{j}.png")); p.unlink()
    b.close()
print("ok")

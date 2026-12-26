"""Explainer no estilo das referências do Jorge (24/12/2026), derivado de colagem.py. Trecho de teste: abertura do EP02 (Forward Deployed Engineer) com a narração real do ElevenLabs.
A página colagem.html desenha cada quadro com render(t) (three.js: papel, luz de spot, sombras, câmera contínua).
Os efeitos sonoros (papel deslizando, batida, carimbo) são sintetizados aqui, nos tempos que a página informa.
Uso: python colagem.py <saida.mp4> [n_cenas=2]   |  ONLY=t1,t2 PREV=dir -> só prévias PNG
"""
import json, os, subprocess, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent; BASE = HERE.parent
sys.path.insert(0, str(BASE / "ferramenta-anim"))
import render as R
from cenas import VIDEOS
from playwright.sync_api import sync_playwright
FPS, SR = 30, R.SR
out = sys.argv[1]; slug = os.environ.get("SLUG", "02-fde-g3")
NC = int(sys.argv[2]) if len(sys.argv) > 2 else len(VIDEOS[slug]["scenes"]); adir = BASE / f"audio-{slug}"
sc = VIDEOS[slug]["scenes"][:NC]
pal = json.load(open(adir / "palavras.json", encoding="utf-8"))[:NC]
auds = [R.load_mono_tempo(str(adir / f"{i:02d}.wav")) for i in range(NC)]
words = [[(w, a / R.TEMPO, b / R.TEMPO) for w, a, b in ws] for ws in pal]
durs = [len(w) / SR + .25 for w in auds]; durs[-1] += 1.0
total = sum(durs); starts = list(np.cumsum([0] + durs[:-1]))
ats = []
for i, s in enumerate(sc):
    ws, j, tt = words[i], 0, []
    for k in s[2].get("at", []):
        while j < len(ws) and R.norm(ws[j][0]) != R.norm(k): j += 1
        tt.append(round(max(0.0, ws[j][1] - 0.05), 3)); j += 1
    ats.append(tt)
data = dict(starts=[float(x) for x in starts], durs=durs, total=total, words=[[list(x) for x in ws] for ws in words], at=ats)
uri = lambda p: Path(os.path.abspath(p)).as_uri()
FD = (BASE / ".." / ".." / "identidade-visual" / "fontes").resolve(); MOT = BASE / "motion"
html = (HERE / os.environ.get("PAGE", "mix.html")).read_text(encoding="utf-8").replace("__DATA__", json.dumps(data)).replace("__SPEC__", (HERE / "specs" / (slug + ".js")).read_text(encoding="utf-8") if (HERE / "specs" / (slug + ".js")).exists() else "").replace("__FD__", uri(FD)).replace("__MOT__", uri(MOT)).replace("__EXIMG__", uri(HERE / "img")).replace("__IMG__", uri(HERE / "img")).replace("__FACE__", uri(FD / ".." / "kit" / "foto-perfil-jorge" / "1-principal-fundo-original.png"))
page = HERE / "_build.html"; page.write_text(html, encoding="utf-8")
# ---- efeitos sonoros sintetizados
rs = np.random.default_rng(7)
def env(n, a, d): e = np.ones(n); ia = max(1, int(a * SR)); e[:ia] = np.linspace(0, 1, ia); e[ia:] = np.exp(-np.linspace(0, d, n - ia)); return e
def lp(x, k): return np.convolve(x, np.ones(k) / k, "same")
def s_slide():
    n = int(.42 * SR); x = lp(rs.standard_normal(n), 6) - lp(rs.standard_normal(n), 60) * .5
    e = np.sin(np.linspace(0, np.pi, n)) ** 1.5; return (x * e * .35).astype("float32")
def s_tap():
    n = int(.18 * SR); t = np.arange(n) / SR; th = np.sin(2 * np.pi * 140 * t) * np.exp(-t * 38)
    cl = lp(rs.standard_normal(n), 3) * np.exp(-t * 90); return ((th * .6 + cl * .35)).astype("float32")
def s_stamp():
    n = int(.45 * SR); t = np.arange(n) / SR; th = (np.sin(2 * np.pi * 62 * t) + .6 * np.sin(2 * np.pi * 96 * t)) * np.exp(-t * 11)
    cl = lp(rs.standard_normal(n), 2) * np.exp(-t * 60); return ((th * .9 + cl * .5)).astype("float32")
def s_flip():
    n = int(.28 * SR); x = lp(rs.standard_normal(n), 4); e = np.linspace(0, 1, n) ** 2 * np.exp(-np.linspace(0, 3, n)) * 2.2; return (x * e * .4).astype("float32")
def s_tick():
    n =int(.05 * SR); t = np.arange(n) / SR; return (lp(rs.standard_normal(n), 2) * np.exp(-t * 160) * .5 + np.sin(2 * np.pi * 1800 * t) * np.exp(-t * 120) * .25).astype("float32")
SFX = dict(slide=s_slide(), tap=s_tap(), stamp=s_stamp(), flip=s_flip(), tick=s_tick())
only = os.environ.get("ONLY")
with sync_playwright() as pw:
    GPU = os.environ.get("GPU") == "1"   # GPU=1 no PC (d3d11); sem isso roda por software (nuvem)
    b = pw.chromium.launch(args=["--enable-gpu", "--ignore-gpu-blocklist", "--use-angle=d3d11", "--allow-file-access-from-files"]) if GPU else pw.chromium.launch(executable_path="/opt/pw-browsers/chromium", args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--allow-file-access-from-files"])
    pg = b.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
    pg.on("pageerror", lambda e: print("PAGEERROR", e))
    pg.goto(uri(page)); pg.wait_for_function("window.ready === true", timeout=90000); pg.evaluate("document.fonts.ready")
    if only:
        for t in only.split(","):
            pg.evaluate(f"render({t})"); pg.screenshot(path=os.path.join(os.environ.get("PREV", "."), f"p{float(t):06.2f}.png"))
        sys.exit()
    sfx = pg.evaluate("window.SFX")
    n = int(total * SR) + SR; mix = np.zeros(n, "float32"); voice = np.zeros(n, "float32")
    for s0, w in zip(starts, auds): i0 = int(s0 * SR); voice[i0:i0 + len(w)] += w
    mus = R.load_mono(os.path.join(R.SONS, "musica.mp3")); mus = np.tile(mus, n // len(mus) + 1)[:n]
    vr = np.sqrt(np.mean(voice[voice != 0] ** 2)); mus *= 0.09 * vr / np.sqrt(np.mean(mus ** 2))
    end = int(total * SR); fade = np.ones(n, "float32"); fade[:int(.4 * SR)] = np.linspace(0, 1, int(.4 * SR)); fade[end - int(1.2 * SR):end] = np.linspace(1, 0, int(1.2 * SR)); fade[end:] = 0
    mix += mus * fade + voice
    for t, kind, g in sfx:
        s = SFX[kind] * vr / .12 * g; i0 = max(0, int(t * SR)); seg = s[:max(0, n - i0)]; mix[i0:i0 + len(seg)] += seg
    mix /= max(1.0, np.abs(mix).max() / 0.95)
    pcm = out + ".pcm"; mix[:end + int(.2 * SR)].astype("float32").tofile(pcm)
    seg = os.environ.get("SEG")   # SEG=a,b: só os quadros a..b-1, vídeo sem som em <saida>.<a>.mp4 ; AUD=1: só o áudio em <saida>.m4a
    if os.environ.get("AUD"):
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", pcm, "-c:a", "aac", "-b:a", "192k", out + ".m4a"]); os.remove(pcm); print("audio", round(total, 2)); sys.exit()
    if seg:
        a0, b0 = [int(x) for x in seg.split(",")]; nf = int(round(total * FPS)); b0 = min(b0, nf); os.remove(pcm)
        ff = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "image2pipe", "-framerate", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "15", "-pix_fmt", "yuv420p", f"{out}.{a0:05d}.mp4"], stdin=subprocess.PIPE)
        for k in range(a0, b0): pg.evaluate(f"render({k / FPS})"); ff.stdin.write(pg.screenshot(type="jpeg", quality=94))
        b.close(); ff.stdin.close(); ff.wait(); print("seg", a0, b0, "de", nf); sys.exit()
    ff = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "image2pipe", "-framerate", str(FPS), "-i", "-", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", pcm,
                           "-c:v", "libx264", "-preset", "slow", "-crf", "15", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    nf = int(round(total * FPS))
    for k in range(nf):
        pg.evaluate(f"render({k / FPS})"); ff.stdin.write(pg.screenshot(type="jpeg", quality=94))
        if k % 100 == 0: print(k, "/", nf, flush=True)
    b.close(); ff.stdin.close(); ff.wait(); os.remove(pcm)
print(out, round(total, 1), "s")

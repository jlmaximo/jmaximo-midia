// Motor "vox" em código (24/12/2026). Cada quadro é desenhado por render(t), sem nada aleatório: mesmo tempo, mesmo quadro.
// Estilos: papel (paper cutout explainer), spot (dark spotlight text), podcast (podcast clip), museu (museum poster real).
// Animação declarativa: data-a="tipo" data-k="índice do `at` da cena" (ou "in" = início da cena) data-o="atraso" data-d="duração".
const D = window.D, W = 1080, H = 1920, FD = window.FD, FACE = window.FACE;
const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const eo = x => 1 - Math.pow(1 - cl(x), 3);
const eio = x => { x = cl(x); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
const back = x => { x = cl(x); const c = 1.7; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
const rng = s => () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
const hash = (a, b = 0) => { const x = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return x - Math.floor(x); };
function torn(seed, ay = 3, ax = 1.2, n = 16) {
  const r = rng(seed), p = [];
  for (let i = 0; i <= n; i++) p.push(`${i / n * 100}% ${r() * ay}%`);
  for (let i = 1; i < n; i++) p.push(`${100 - r() * ax}% ${i / n * 100}%`);
  for (let i = n; i >= 0; i--) p.push(`${i / n * 100}% ${100 - r() * ay}%`);
  for (let i = n - 1; i > 0; i--) p.push(`${r() * ax}% ${i / n * 100}%`);
  return `polygon(${p.join(',')})`;
}
const NOISE = (f, o, a) => `url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='512' height='512'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='${f}' numOctaves='${o}' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 ${a} 0'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>")`;
const GRAIN = NOISE('.9', 3, '.55');
const FONTS = [["M", 600, "manrope-latin-600-normal.woff"], ["M", 800, "manrope-latin-800-normal.woff"], ["Mono", 500, "ibm-plex-mono-latin-500-normal.woff"],
  ["Hand", 700, "caveat-latin-700-normal.woff"], ["Srf", 400, "source-serif-4-latin-400-normal.woff"], ["Srf", 700, "source-serif-4-latin-700-normal.woff"]]
  .map(([n, w, f]) => `@font-face{font-family:${n};font-weight:${w};src:url('${FD}/${f}')}`).join('') + `@font-face{font-family:Ser;font-style:italic;src:url('${FD}/../rebranding-2026-12/is-italic.woff2')}`;
const BASE = `${FONTS}*{margin:0;padding:0;box-sizing:border-box}html,body{width:${W}px;height:${H}px;overflow:hidden;background:#000}
#stage{position:absolute;inset:0;overflow:hidden}.scene{position:absolute;inset:0;overflow:hidden}.cam{position:absolute;inset:0;transform-origin:50% 42%}
[data-a]{will-change:transform,opacity}.abs{position:absolute}.c{left:0;right:0;text-align:center}
.st{position:relative;display:inline-block}.st:after{content:'';position:absolute;left:-4%;top:50%;height:.11em;background:#E0442B;width:calc(var(--s,0)*108%);transform:rotate(-4deg);border-radius:4px}
.hl{background-repeat:no-repeat;background-size:calc(var(--h,0)*100%) 100%}
.cap{position:absolute;left:50px;right:50px;text-align:center;pointer-events:none;z-index:10}.ov{position:absolute;inset:0;z-index:5;pointer-events:none}.cap .ch{position:absolute;left:0;right:0;display:none}.cap .ch span{display:inline-block;margin:0 .14em}`;
let T = 0;
function animate(root, lt, A) {
  root.querySelectorAll('[data-a]').forEach(el => {
    const k = el.dataset.k, o = +(el.dataset.o || 0), d = +(el.dataset.d || .5);
    const t0 = (k === undefined || k === 'in' ? 0 : (A[+k] ?? 0)) + o, p = cl((lt - t0) / d), ty = el.dataset.a;
    let tr = '', op = 1;
    switch (ty) {
      case 'pop': tr = `scale(${p <= 0 ? .001 : .35 + .65 * back(p)})`; op = p > 0 ? 1 : 0; break;
      case 'up': tr = `translateY(${(1 - eo(p)) * 90}px)`; op = eo(p * 1.4); break;
      case 'drop': tr = `translateY(${-(1 - back(p)) * 700}px)`; op = p > 0 ? 1 : 0; break;
      case 'left': tr = `translateX(${-(1 - eo(p)) * 1300}px)`; break;
      case 'right': tr = `translateX(${(1 - eo(p)) * 1300}px)`; break;
      case 'stamp': tr = `scale(${2.6 - 1.6 * eo(p)})`; op = p > 0 ? cl(p * 3) : 0; break;
      case 'fade': op = eo(p); break;
      case 'wipe': el.style.clipPath = `inset(-20% ${(1 - eio(p)) * 100}% -20% 0)`; break;
      case 'lit': el.style.setProperty('--l', eo(p)); tr = `translateY(${(1 - eo(p)) * 36}px)`; break;
      case 'hl': el.style.setProperty('--h', eio(p)); break;
      case 'strike': el.style.setProperty('--s', eio(p)); break;
      case 'draw': { const pa = el.querySelector('path'), L = +(el.dataset.len || 2000); pa.style.strokeDasharray = L; pa.style.strokeDashoffset = L * (1 - eio(p)); break; }
      case 'count': { const f = +el.dataset.from, to = +el.dataset.to; el.textContent = (el.dataset.pre || '') + Math.round(f + (to - f) * eo(p)) + (el.dataset.suf || ''); break; }
      case 'grow': tr = `scaleY(${eo(p)})`; break;
    }
    const j = el.classList.contains('jit') ? Math.sin(Math.floor(T * 8) * 12.9898 + (+el.dataset.seed || 3) * 78.233) * .55 : 0;
    el.style.transform = `rotate(${(+(el.dataset.r || 0)) + j}deg) ${tr}`; el.style.opacity = op;
  });
}
// legenda palavra por palavra, em blocos de até 3 palavras (quebra em pontuação)
function buildCaps(i) {
  const ws = D.words[i], ch = []; let cur = [];
  ws.forEach((w, j) => { cur.push(j); if (cur.length >= 3 || /[.,:?!]$/.test(w[0])) { ch.push(cur); cur = []; } });
  if (cur.length) ch.push(cur);
  const el = document.createElement('div'); el.className = 'cap';
  el.innerHTML = ch.map(c => `<div class="ch">${c.map(j => `<span>${ws[j][0].replace(/[,.:]$/, '')}</span>`).join('')}</div>`).join('');
  el._ch = ch; return el;
}
function caps(i, lt) {
  const el = caps.els[i], ws = D.words[i]; caps.els.forEach(e => e.style.display = e === el ? 'block' : 'none');
  let c = -1; el._ch.forEach((g, n) => { if (lt >= ws[g[0]][1] - .08) c = n; });
  [...el.children].forEach((d, n) => {
    d.style.display = n === c ? 'block' : 'none'; if (n !== c) return;
    const g = el._ch[n], p = cl((lt - ws[g[0]][1] + .08) / .18); d.style.transform = `scale(${.86 + .14 * back(p)})`;
    [...d.children].forEach((s, m) => { const w = ws[g[m]]; s.className = lt >= w[1] - .05 ? (lt < w[2] + .05 || m === g.length - 1 ? 'on cur' : 'on') : ''; });
  });
}
const P = (cls, css, seed, inner, a = '', ay = 4, ax = 1.4, jit = true) => `<div class="pc${jit ? ' jit' : ''}" data-seed="${seed}" ${a} style="${css}"><div class="pp ${cls}" style="clip-path:${torn(seed, ay, ax)}">${inner}</div></div>`;
const A = (t, k, o = 0, d, r) => `data-a="${t}" data-k="${k}" data-o="${o}"${d ? ` data-d="${d}"` : ''}${r !== undefined ? ` data-r="${r}"` : ''}`;
const DRAW = (dpath, w, h, css, a, col = '#E0442B', sw = 12) => `<svg class="abs" ${a} data-len="2600" width="${w}" height="${h}" style="${css};overflow:visible"><path d="${dpath}" fill="none" stroke="${col}" stroke-width="${sw}" stroke-linecap="round" stroke-linejoin="round"/></svg>`;
const STYLES = {};
// ===================== PAPEL: paper cutout explainer =====================
STYLES.papel = {
  transDur: .55,
  css: `.scene{background-color:var(--bg);background-image:${NOISE('.012 .09', 2, '.06')},${NOISE('.9', 3, '.16')};background-blend-mode:multiply}
  .pc{position:absolute;filter:drop-shadow(0 14px 10px rgba(0,0,0,.30)) drop-shadow(0 2px 2px rgba(0,0,0,.30))}
  .pp{background-color:var(--c,#F4EEDF);background-image:${GRAIN};background-blend-mode:multiply;padding:26px 44px;font:800 100px/1 M;letter-spacing:-3px;color:var(--t,#1D2B4F)}
  .pc>.pp{height:100%}.navy{--c:#1D2B4F;--t:#F4EEDF}.must{--c:#E8B33A;--t:#1D2B4F}.red{--c:#D9472B;--t:#F4EEDF}.cream{--c:#F4EEDF;--t:#1D2B4F}.white{--c:#FFFDF7;--t:#1D2B4F}
  .lbl{font:500 30px Mono;letter-spacing:3px;opacity:.75}.hand{font:700 64px Hand;letter-spacing:0;color:#D9472B}
  .ink{position:absolute;border:10px solid #C8341F;color:#C8341F;font:800 74px M;letter-spacing:2px;padding:10px 30px;border-radius:14px;mix-blend-mode:multiply;-webkit-mask-image:${NOISE('.6', 2, '1.6')}}
  .hl{background-image:linear-gradient(transparent 58%,#E8B33A 58%,#E8B33A 92%,transparent 92%)}
  .cap{top:1520px}.cap .ch span{font:800 66px/1.25 M;color:#F4EEDF;background:#1D2B4F;padding:4px 16px;border-radius:6px;opacity:.35}.cap .ch span.on{opacity:1}.cap .ch span.cur{background:#E8B33A;color:#1D2B4F}`,
  bg: ['#EFE6D2', '#22305A', '#EFE6D2', '#E9C46A', '#EFE6D2', '#1A2443', '#D9472B'],
  scenes: [
    () => P('navy', 'left:50px;top:300px', 11, 'PARE DE ESTUDAR', A('left', 'in', 0, .45, -2.5), 5) +
      P('must', 'left:130px;top:470px', 12, 'PRA ESSA PROVA', A('right', 'in', .22, .45, 1.8), 5) +
      P('white', 'left:200px;top:730px;width:680px', 13, `<div class="lbl">CERTIFICADO · MICROSOFT</div><div style="font-size:180px;letter-spacing:-8px;margin-top:14px;white-space:nowrap">AI-102</div><div class="hand" style="font-size:48px;color:#666">exame de IA</div>`, A('drop', 'in', .5, .6, -5), 2, 1) +
      `<div class="ink" ${A('stamp', 1, 0, .35, -14)} style="left:300px;top:930px">SAIU DE LINHA</div>` +
      DRAW('M40 20 C 120 60, 160 140, 150 250 M150 250 L 110 205 M150 250 L 190 200', 240, 300, 'left:820px;top:520px', A('draw', 2, 0, .6), '#D9472B', 11),
    () => P('must', 'left:70px;top:330px;', 21, '<div style="font-size:560px;letter-spacing:-30px;line-height:.85;padding:0 20px">3</div>', A('pop', 1, 0, .5, -4), 3, 2) +
      P('cream', 'left:420px;top:430px', 22, '<span style="font-size:84px">certificações</span>', A('right', 1, .15, .45, 3), 6) +
      P('red', 'left:440px;top:600px', 23, 'que valem<br>a pena', A('right', 1, .3, .45, -2), 4) +
      P('navy', 'left:470px;top:920px;border:0', 24, '<span style="font-size:70px">em 30 segundos</span>', A('up', 0, 0, .45, 2), 6),
    () => P('navy', 'left:60px;top:250px', 31, '<span class="lbl" style="opacity:1;color:#E8B33A">1/3</span>&nbsp; FUNDAMENTOS', A('left', 'in', 0, .45, -1.5), 6) +
      P('white', 'left:90px;top:520px;width:900px', 32, `<div class="lbl">MICROSOFT</div><div style="font-size:200px;letter-spacing:-9px;margin-top:10px"><span class="hl" ${A('hl', 1, .35, .5)}>AI-901</span></div>`, A('right', 1, 0, .45, 1.5), 2, 1) +
      P('white', 'left:140px;top:900px;width:860px', 33, `<div class="lbl">AWS</div><div style="font-size:110px;letter-spacing:-4px;margin-top:10px">AI Practitioner</div>`, A('left', 2, 0, .45, -2), 2, 1) +
      `<div class="abs hand" ${A('fade', 2, .3, .4, -6)} style="left:640px;top:1190px">ou</div>`,
    () => P('navy', 'left:60px;top:250px', 41, '<span class="lbl" style="opacity:1;color:#E8B33A">2/3</span>&nbsp; QUEM CONSTRÓI', A('left', 'in', 0, .45, 1.5), 6) +
      P('white', 'left:110px;top:470px;width:860px', 42, `<div class="lbl">MICROSOFT</div><div style="font-size:270px;letter-spacing:-13px;line-height:.95">AI-103</div>`, A('pop', 1, 0, .5, -2), 2, 1) +
      P('cream', 'left:520px;top:930px;width:460px', 43, `<div style="font-size:120px;letter-spacing:-5px;color:#888"><span class="st" ${A('strike', 2, .15, .4)}>AI-102</span></div>`, A('drop', 2, 0, .5, 6), 3, 1.5) +
      `<div class="abs hand" ${A('fade', 2, .45, .4, -4)} style="left:140px;top:1010px;font-size:76px">substituída</div>`,
    () => P('red', 'left:60px;top:250px', 51, '<span class="lbl" style="opacity:1;color:#1D2B4F">3/3</span>&nbsp; PRODUÇÃO', A('left', 'in', 0, .45, -1.5), 6) +
      P('navy', 'left:120px;top:500px', 52, '<span style="font-size:92px">a que ninguém faz</span>', A('right', 1, 0, .45, 2), 6) +
      DRAW('M60 90 C 40 20, 900 0, 900 80 C 900 170, 80 190, 40 110 C 20 60, 200 30, 320 30', 980, 220, 'left:70px;top:470px', A('draw', 1, .35, .7), '#D9472B', 10) +
      P('white', 'left:90px;top:860px;width:900px', 53, `<div class="lbl">GOOGLE CLOUD</div><div style="font-size:104px;letter-spacing:-4px;line-height:1.02;margin-top:10px">Professional<br>ML Engineer</div>`, A('drop', 3, 0, .6, -2), 2, 1),
    () => P('cream', 'left:60px;top:250px', 61, 'UM CUIDADO', A('left', 0, 0, .45, -2), 6) +
      P('red', 'left:90px;top:440px', 62, `<div style="font-size:300px;letter-spacing:-16px;line-height:.9"><span ${A('count', 2, 0, .9)} data-from="0" data-to="-86" data-suf="%">0%</span></div>`, A('pop', 1, 0, .5, 2), 3, 1.5) +
      P('cream', 'left:200px;top:840px;width:250px;height:400px;transform-origin:bottom', 63, '', A('up', 1, .2, .45), 1, 2) +
      P('red', 'left:560px;top:1180px;width:250px;height:60px', 64, '', A('up', 2, .1, .45), 6, 2) +
      `<div class="abs hand" style="left:250px;top:1250px;color:#F4EEDF" ${A('fade', 1, .3)}>antes</div><div class="abs hand" style="left:610px;top:1250px;color:#F4EEDF" ${A('fade', 2, .3)}>agora</div>` +
      `<div class="abs c" style="top:1360px;font:500 26px Mono;color:#AEB6D0" ${A('fade', 2, .6)}>vagas que pediam a AWS ML Specialty · CertDemand 2026</div>`,
    () => P('white', 'left:250px;top:250px', 71, `<img src="${FACE}" style="width:540px;height:540px;object-fit:cover;display:block;filter:contrast(1.05) saturate(.9)">`, A('drop', 'in', 0, .6, -3), 1.5, 1.5) +
      P('navy', 'left:90px;top:900px', 72, 'Comente', A('left', 'in', .2, .45, -2), 6) +
      P('must', 'left:110px;top:1060px', 73, '<span style="font-size:118px">CERTIFICAÇÃO</span>', A('stamp', 0, 0, .4, 1.5), 5) +
      P('cream', 'left:150px;top:1250px', 74, '<span style="font-size:52px;letter-spacing:-1px">e eu te mando o roteiro com os links</span>', A('up', 1, 0, .45, -1), 6),
  ],
  trans(prev, cur, p) {
    cur.style.transform = `translateY(${(1 - p) * 2050}px) rotate(${(1 - p) * 3}deg)`; cur.style.clipPath = p < 1 ? torn(99, 1.4, 0, 30).replace(/(\d+(\.\d+)?)% (\d+(\.\d+)?)%/g, (m, x, _, y) => `${x}% ${+y > 50 ? 100 : y}%`) : 'none';
    cur.style.filter = `drop-shadow(0 -20px 30px rgba(0,0,0,${.5 * (1 - p)}))`;
    if (prev) { prev.style.transform = `translateY(${-p * 260}px) scale(${1 - .06 * p})`; prev.style.filter = `brightness(${1 - .45 * p})`; }
  },
  cam(c, lt, d) { c.style.transform = `scale(${1 + .035 * lt / d})`; },
};
// ===================== SPOT: dark spotlight text =====================
STYLES.spot = {
  transDur: .6,
  css: `.scene{background:#050505}.w{position:absolute;left:0;right:0;text-align:center;font:800 130px/1 M;letter-spacing:-5px;color:rgba(246,240,228,calc(.06 + .94*var(--l,0)));filter:blur(calc((1 - var(--l,0))*10px));text-shadow:0 0 calc(var(--l,0)*40px) rgba(255,226,170,calc(var(--l,0)*.35))}
  .g{color:rgba(240,196,92,calc(.06 + .94*var(--l,0)))}.r{color:rgba(255,96,76,calc(.06 + .94*var(--l,0)))}.ser{font:400 86px Ser;letter-spacing:-1px}.mono{font:500 34px Mono;letter-spacing:6px}
  .spot{position:absolute;inset:0;background:radial-gradient(ellipse 62% 34% at 50% 38%,rgba(255,236,200,.20),rgba(255,236,200,.05) 55%,transparent 75%)}
  .cone{position:absolute;inset:0;background:conic-gradient(from 180deg at 50% -6%,transparent 160deg,rgba(255,236,200,.07) 170deg,rgba(255,236,200,.12) 180deg,rgba(255,236,200,.07) 190deg,transparent 200deg);filter:blur(18px)}
  .vig{position:absolute;inset:0;background:radial-gradient(ellipse 80% 70% at 50% 45%,transparent 50%,rgba(0,0,0,.85))}
  #dust{position:absolute;inset:0}#grain{position:absolute;inset:-60px;background-image:${GRAIN};opacity:.16;mix-blend-mode:screen}
  .st:after{background:#FF604C}
  .cap{top:1600px}.cap .ch span{font:600 50px/1.3 M;color:#6d675d}.cap .ch span.on{color:#d8d1c4}.cap .ch span.cur{color:#F0C45C}`,
  bg: [],
  scenes: [
    () => `<div class="w" ${A('lit', 'in', 0, .4)} style="top:420px">PARE DE</div><div class="w" ${A('lit', 'in', .22, .4)} style="top:560px">ESTUDAR PRA</div><div class="w g" ${A('lit', 'in', .45, .45)} style="top:700px;font-size:160px">ESSA PROVA</div>
      <div class="w mono r" ${A('lit', 1, 0, .4)} style="top:930px">AI-102 · SAIU DE LINHA</div><div class="w ser" ${A('lit', 2, 0, .5)} style="top:1040px">e tem gente estudando</div>`,
    () => `<div class="w g" ${A('lit', 1, 0, .5)} style="top:250px;font-size:640px;letter-spacing:-30px">3</div><div class="w" ${A('lit', 1, .25, .4)} style="top:900px;font-size:100px">que valem a pena</div><div class="w ser" ${A('lit', 0, 0, .5)} style="top:1050px">em 30 segundos</div>`,
    () => `<div class="w mono g" ${A('lit', 'in', 0)} style="top:330px">1/3</div><div class="w" ${A('lit', 0, 0)} style="top:410px;font-size:90px">FUNDAMENTOS</div>
      <div class="w g" ${A('lit', 1, 0)} style="top:600px;font-size:210px;letter-spacing:-9px">AI-901</div><div class="w ser" ${A('lit', 1, .2)} style="top:820px">Microsoft</div>
      <div class="w" ${A('lit', 2, 0)} style="top:990px;font-size:110px">AI Practitioner</div><div class="w ser" ${A('lit', 2, .2)} style="top:1120px">AWS</div>`,
    () => `<div class="w mono g" ${A('lit', 'in', 0)} style="top:330px">2/3</div><div class="w" ${A('lit', 0, 0)} style="top:410px;font-size:90px">QUEM CONSTRÓI</div>
      <div class="w g" ${A('lit', 1, 0)} style="top:600px;font-size:290px;letter-spacing:-14px">AI-103</div><div class="w" ${A('lit', 2, 0)} style="top:990px;font-size:120px;color:rgba(150,144,134,calc(.06 + .94*var(--l,0)))"><span class="st" ${A('strike', 2, .3, .4)}>AI-102</span></div>`,
    () => `<div class="w mono g" ${A('lit', 0, 0)} style="top:330px">3/3</div><div class="w ser" ${A('lit', 1, 0)} style="top:430px;font-size:100px">a que ninguém faz</div>
      <div class="w g" ${A('lit', 2, 0)} style="top:620px;font-size:190px;letter-spacing:-8px">PRODUÇÃO</div><div class="w" ${A('lit', 3, 0)} style="top:900px;font-size:84px;line-height:1.05">Professional<br>ML Engineer</div><div class="w ser" ${A('lit', 3, .25)} style="top:1110px">Google</div>`,
    () => `<div class="w mono r" ${A('lit', 0, 0)} style="top:330px">UM CUIDADO</div><div class="w r" ${A('lit', 1, 0)} style="top:430px;font-size:330px;letter-spacing:-16px"><span ${A('count', 2, 0, 1)} data-from="0" data-to="-86" data-suf="%">0%</span></div>
      <div class="w ser" ${A('lit', 1, .2)} style="top:830px">das vagas que pediam</div><div class="w" ${A('lit', 1, .4)} style="top:950px;font-size:100px">AWS ML Specialty</div><div class="w mono" ${A('lit', 2, .6)} style="top:1110px;font-size:24px;letter-spacing:3px">CERTDEMAND 2026</div>`,
    () => `<div class="w" ${A('lit', 'in', 0)} style="top:520px;font-size:120px">Comente</div><div class="w g" ${A('lit', 'in', .25, .5)} style="top:670px;font-size:132px">CERTIFICAÇÃO</div><div class="w ser" ${A('lit', 1, 0)} style="top:880px">e eu te mando o roteiro</div>`,
  ],
  overlay: `<div class="cone"></div><div class="spot"></div><canvas id="dust" width="1080" height="1920"></canvas><div class="vig"></div><div id="grain"></div>`,
  frame(t) {
    const cv = document.getElementById('dust'), x = cv.getContext('2d'); x.clearRect(0, 0, W, H);
    for (let i = 0; i < 140; i++) {
      const sp = .15 + hash(i, 1) * .5, px = (hash(i, 2) * W + Math.sin(t * sp + i) * 60) % W, py = ((hash(i, 3) * H - t * 26 * sp) % H + H) % H;
      const inCone = Math.max(0, 1 - Math.abs(px - W / 2) / (120 + py * .45)), a = (.15 + .6 * hash(i, 4)) * inCone * (.6 + .4 * Math.sin(t * 3 + i));
      if (a < .02) continue; x.fillStyle = `rgba(255,236,200,${a})`; x.beginPath(); x.arc(px, py, .8 + hash(i, 5) * 2.4, 0, 6.3); x.fill();
    }
    const fl = .93 + .07 * Math.sin(t * 7.3) * Math.sin(t * 2.1); document.querySelector('.spot').style.opacity = fl;
    document.getElementById('grain').style.transform = `translate(${(hash(Math.floor(t * 24), 1) - .5) * 100}px,${(hash(Math.floor(t * 24), 2) - .5) * 100}px)`;
  },
  trans(prev, cur, p) { cur.style.opacity = cl(p * 2 - .6); cur.style.transform = `scale(${1.05 - .05 * p})`; if (prev) { prev.style.opacity = cl(1 - p * 2); prev.style.transform = `scale(${1 + .08 * p})`; } },
  cam(c, lt, d) { c.style.transform = `scale(${1 + .06 * lt / d}) translateY(${-14 * lt / d}px)`; },
};
// ===================== PODCAST: podcast clip style =====================
const ZOOMS = [[1.0, 50, 40], [1.3, 50, 42], [1.08, 42, 45], [1.35, 52, 40], [1.1, 58, 45], [1.3, 48, 42], [1.0, 50, 42]];
const CARD = (inner, css, a, cls = '') => `<div class="card ${cls}" ${a} style="${css}">${inner}</div>`;
STYLES.podcast = {
  transDur: .001,
  css: `.scene{background:#111}.photo{position:absolute;left:0;top:0;width:100%;height:1150px;object-fit:cover;filter:contrast(1.08) saturate(.85) brightness(.82);transform-origin:var(--fx) var(--fy)}
  .shade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.5) 0,transparent 14%,transparent 40%,rgba(10,10,12,.9) 56%,#0a0a0c 62%)}.scene{background:#0a0a0c}
  .card{position:absolute;left:70px;right:70px;padding:30px 40px;border-radius:30px;background:rgba(14,14,18,.72);border:1.5px solid rgba(255,255,255,.18);backdrop-filter:blur(18px);color:#fff;font:800 84px/1 M;letter-spacing:-3px;box-shadow:0 20px 60px rgba(0,0,0,.5)}
  .card .l{font:500 26px Mono;letter-spacing:4px;color:#FFD23F;margin-bottom:12px}.card.y{background:#FFD23F;color:#0d0d0d;border:0}.card.y .l{color:#0d0d0d}
  .st:after{background:#FF4D4D}
  #top{position:absolute;top:70px;left:60px;right:60px;display:flex;justify-content:space-between;align-items:center;font:600 28px M;color:#fff}
  #top .pill{background:rgba(0,0,0,.55);border:1px solid rgba(255,255,255,.2);padding:10px 22px;border-radius:40px}#top .pill b{display:inline-block;width:14px;height:14px;border-radius:50%;background:#FF3B3B;margin-right:10px}
  #prog{position:absolute;top:0;left:0;height:8px;background:#FFD23F}#wave{position:absolute;left:240px;right:240px;top:1680px;height:90px;display:flex;align-items:center;gap:7px}#wave i{flex:1;background:#FFD23F;border-radius:6px;opacity:.9}
  .cap{top:1420px}.cap .ch span{font:800 100px/1.15 M;letter-spacing:-3px;text-transform:uppercase;color:#fff;text-shadow:0 6px 0 #000,0 0 30px rgba(0,0,0,.6)}.cap .ch span.cur{color:#FFD23F;transform:scale(1.08)}`,
  scenes: [
    () => CARD('<div class="l">ATENÇÃO</div>PARE DE ESTUDAR PRA ESSA PROVA', 'top:780px;font-size:96px', A('pop', 'in', 0, .35), 'y') + CARD('<div class="l">MICROSOFT</div><span class="st" data-a="strike" data-k="1" data-o=".2" data-d=".35">AI-102</span> · saiu de linha', 'top:1090px;font-size:64px', A('pop', 1, 0, .35)),
    () => CARD('<div class="l">EM 30 SEGUNDOS</div>3 certificações que valem a pena', 'top:780px', A('pop', 1, 0, .35)),
    () => CARD('<div class="l">1/3 · FUNDAMENTOS</div>AI-901 <span style="font:600 44px M;opacity:.7">Microsoft</span>', 'top:780px', A('pop', 1, 0, .35)) + CARD('AI Practitioner <span style="font:600 44px M;opacity:.7">AWS</span>', 'top:1090px;font-size:70px', A('pop', 2, 0, .35)),
    () => CARD('<div class="l">2/3 · QUEM CONSTRÓI</div><span style="font-size:170px;letter-spacing:-8px">AI-103</span>', 'top:780px', A('pop', 1, 0, .35), 'y') + CARD('substituiu a <span class="st" data-a="strike" data-k="2" data-o=".2" data-d=".35">AI-102</span>', 'top:1090px;font-size:60px', A('pop', 2, 0, .35)),
    () => CARD('<div class="l">3/3 · A QUE NINGUÉM FAZ</div>PRODUÇÃO', 'top:780px;font-size:120px', A('pop', 1, 0, .35)) + CARD('<div class="l">GOOGLE CLOUD</div>Professional ML Engineer', 'top:1090px;font-size:70px', A('pop', 3, 0, .35)),
    () => CARD('<div class="l">AWS ML SPECIALTY · VAGAS</div><span style="font-size:200px;letter-spacing:-10px;color:#FF5A4A" data-a="count" data-k="2" data-d="1" data-from="0" data-to="-86" data-suf="%">0%</span><div style="font:500 22px Mono;opacity:.6;margin-top:10px">CertDemand 2026</div>', 'top:780px', A('pop', 1, 0, .35)),
    () => CARD('<div class="l">COMENTE</div>CERTIFICAÇÃO', 'top:780px;font-size:110px', A('pop', 'in', 0, .35), 'y') + CARD('e eu te mando o roteiro com os links', 'top:1090px;font-size:56px;letter-spacing:-1px', A('pop', 1, 0, .35)),
  ],
  pre: i => `<img class="photo" src="${FACE}" style="--fx:${ZOOMS[i][1]}%;--fy:${ZOOMS[i][2]}%"><div class="shade"></div>`,
  overlay: `<div id="prog"></div><div id="top"><span class="pill"><b></b>PODCAST · MAXIMO.IA</span><span class="pill">Certificações de IA</span></div><div id="wave">${'<i></i>'.repeat(34)}</div>`,
  frame(t, i, lt) {
    document.getElementById('prog').style.width = (t / D.total * 100) + '%';
    const ws = D.words[i], sp = ws.some(w => lt >= w[1] && lt <= w[2] + .04);
    document.querySelectorAll('#wave i').forEach((b, k) => { const e = sp ? .25 + .75 * Math.abs(Math.sin(t * (9 + k % 5) + k * 1.7)) * (.5 + .5 * hash(k, Math.floor(t * 12))) : .08; b.style.height = (10 + e * 80) + 'px'; });
  },
  trans(prev, cur) { cur.style.opacity = 1; },
  cam(c, lt, d, i) {
    const z = ZOOMS[i][0], A0 = D.at[i]; let punch = 0; A0.forEach(a => { const q = lt - a; if (q > 0 && q < .5) punch = Math.max(punch, Math.sin(q / .5 * Math.PI) * .035); });
    const settle = (1 - eo(lt / .3)) * .07;
    c.querySelector('.photo').style.transform = `scale(${z + .05 * lt / d + punch + settle})`;
  },
};
// ===================== MUSEU: museum poster real =====================
STYLES.museu = {
  transDur: 1.0, allVisible: true,
  css: `#world{position:absolute;top:0;left:0;height:${H}px;transform-origin:0 0}
  .scene{width:${W}px;background:linear-gradient(180deg,#d8d0c2,#cfc6b6 60%,#bfb5a3);background-image:${NOISE('.7', 3, '.12')},${NOISE('.015', 2, '.08')},linear-gradient(180deg,#d8d0c2,#cfc6b6 60%,#bfb5a3);overflow:visible}
  .light{position:absolute;left:-160px;right:-160px;top:-200px;height:1700px;background:radial-gradient(ellipse 45% 50% at 50% 42%,rgba(255,244,220,.55),rgba(255,240,210,.18) 55%,transparent 75%)}
  .floor{position:absolute;left:0;right:0;top:1760px;bottom:0;background:linear-gradient(180deg,#3a2c22,#5a4332 30%,#4a372a)}.base{position:absolute;left:0;right:0;top:1730px;height:34px;background:linear-gradient(#efe9df,#cfc7ba)}
  .frame{position:absolute;left:150px;top:230px;width:780px;height:1030px;background:#151311;padding:24px;box-shadow:0 50px 70px rgba(40,28,15,.45),0 14px 22px rgba(40,28,15,.35),inset 0 0 0 3px #2b2724}
  .mat{position:absolute;inset:24px;background:#F7F4EE;padding:38px;box-shadow:inset 0 2px 8px rgba(0,0,0,.25)}
  .poster{position:relative;width:100%;height:100%;overflow:hidden;font:800 100px/1 M;letter-spacing:-4px}
  .frame:after{content:'';position:absolute;inset:24px;background:linear-gradient(118deg,transparent 35%,rgba(255,255,255,.16) 44%,rgba(255,255,255,.04) 50%,transparent 58%);pointer-events:none}
  .plac{position:absolute;left:150px;top:1340px;width:430px;background:#FBF9F4;padding:24px 28px;box-shadow:0 8px 14px rgba(40,28,15,.25);font:400 24px/1.35 Srf;color:#2b2722}.plac b{font:700 30px Srf;display:block;margin-bottom:6px}.plac i{display:block;margin-top:8px;color:#6b645a}
  .pm{font:500 22px Mono;letter-spacing:4px}
  .st:after{background:#E0442B}
  .cap{top:1580px}.cap .ch span{font:400 62px/1.2 Ser;color:#6b645a}.cap .ch span.on{color:#2b2722}.cap .ch span.cur{color:#B8321F}`,
  scenes: [
    () => `<div class="poster" style="background:#E0442B;color:#151311"><div class="abs" ${A('up', 'in', 0)} style="left:40px;top:50px;font-size:190px;letter-spacing:-10px">PARE.</div>
      <div class="abs" ${A('up', 'in', .25)} style="left:44px;top:260px;font:800 66px/1.05 M;color:#F7F4EE">de estudar<br>pra essa prova</div>
      <div class="abs" ${A('pop', 'in', .5)} style="left:150px;top:470px;width:380px;height:380px;border-radius:50%;background:#151311;color:#F7F4EE;display:flex;align-items:center;justify-content:center;font-size:96px">AI-102</div>
      <div class="abs" ${A('stamp', 1, 0, .35, -18)} style="left:-60px;top:610px;width:820px;background:#F7F4EE;color:#E0442B;text-align:center;font-size:56px;padding:14px 0;letter-spacing:4px">SAIU DE LINHA</div></div>`,
    () => `<div class="poster" style="background:#F2ECE0;color:#151311"><div class="abs" ${A('pop', 1, 0, .6)} style="left:60px;top:-40px;font-size:760px;letter-spacing:-40px;color:#E0442B">3</div>
      <div class="abs" ${A('pop', 1, .2)} style="left:400px;top:120px;width:200px;height:200px;border-radius:50%;background:#2340A8"></div>
      <div class="abs" ${A('up', 1, .3)} style="left:40px;top:700px;font-size:76px;line-height:1">que valem<br>a pena</div><div class="abs pm" ${A('fade', 0, 0)} style="left:44px;top:40px">EM 30 SEGUNDOS</div></div>`,
    () => `<div class="poster" style="background:#2340A8;color:#F7F4EE"><div class="abs pm" ${A('fade', 'in', 0)} style="left:40px;top:40px;color:#F2C230">1/3</div><div class="abs" ${A('up', 0, 0)} style="left:40px;top:90px;font-size:70px">FUNDAMENTOS</div>
      <div class="abs" ${A('wipe', 1, 0, .5)} style="left:40px;top:300px;font-size:160px;letter-spacing:-8px;color:#F2C230">AI-901</div><div class="abs pm" ${A('fade', 1, .3)} style="left:44px;top:480px">MICROSOFT</div>
      <div class="abs" ${A('wipe', 2, 0, .5)} style="left:40px;top:600px;font-size:72px;letter-spacing:-3px">AI Practitioner</div><div class="abs pm" ${A('fade', 2, .3)} style="left:44px;top:690px">AWS</div>
      <div class="abs" ${A('grow', 'in', .2, .8)} style="right:40px;top:300px;width:16px;height:460px;background:#F2C230;transform-origin:top"></div></div>`,
    () => `<div class="poster" style="background:#F2C230;color:#151311"><div class="abs pm" ${A('fade', 'in', 0)} style="left:40px;top:40px">2/3</div><div class="abs" ${A('up', 0, 0)} style="left:40px;top:90px;font-size:66px">QUEM CONSTRÓI</div>
      <div class="abs" ${A('pop', 1, 0, .5)} style="left:30px;top:280px;font-size:200px;letter-spacing:-11px">AI-103</div>
      <div class="abs" ${A('up', 2, 0)} style="left:40px;top:560px;font-size:90px;color:#7a6520"><span class="st" ${A('strike', 2, .25, .4)}>AI-102</span></div>
      <div class="abs" ${A('pop', 'in', .3)} style="right:-120px;bottom:-120px;width:420px;height:420px;border-radius:50%;background:#151311"></div></div>`,
    () => `<div class="poster" style="background:#151311;color:#F7F4EE"><div class="abs pm" ${A('fade', 0, 0)} style="left:40px;top:40px;color:#E0442B">3/3</div><div class="abs" ${A('up', 1, 0)} style="left:40px;top:100px;font:400 74px Ser">a que ninguém faz</div>
      <div class="abs" ${A('wipe', 2, 0, .5)} style="left:36px;top:300px;font-size:100px;letter-spacing:-5px;color:#E0442B">PRODUÇÃO</div>
      <div class="abs" ${A('up', 3, 0)} style="left:40px;top:540px;font-size:66px;line-height:1.05">Professional<br>ML Engineer</div><div class="abs pm" ${A('fade', 3, .3)} style="left:44px;top:700px">GOOGLE CLOUD</div></div>`,
    () => `<div class="poster" style="background:#F2ECE0;color:#151311"><div class="abs pm" ${A('fade', 0, 0)} style="left:40px;top:40px;color:#E0442B">UM CUIDADO</div>
      <div class="abs" ${A('pop', 1, 0)} style="left:30px;top:110px;font-size:210px;letter-spacing:-12px;color:#E0442B"><span ${A('count', 2, 0, 1)} data-from="0" data-to="-86" data-suf="%">0%</span></div>
      <div class="abs" ${A('grow', 1, .3, .6)} style="left:60px;top:420px;width:200px;height:340px;background:#151311;transform-origin:bottom"></div><div class="abs" ${A('grow', 2, .3, .6)} style="left:330px;top:712px;width:200px;height:48px;background:#E0442B;transform-origin:bottom"></div>
      <div class="abs pm" ${A('fade', 1, .5)} style="left:40px;top:785px;font-size:18px;letter-spacing:2px">VAGAS · AWS ML SPECIALTY</div></div>`,
    () => `<div class="poster" style="background:#E0442B;color:#151311"><div class="abs" ${A('fade', 'in', 0, .6)} style="left:0;top:0;width:100%;height:470px;background:url(${FACE}) center/cover;filter:grayscale(1) contrast(1.2);mix-blend-mode:multiply"></div>
      <div class="abs" ${A('up', 'in', .3)} style="left:40px;top:510px;font-size:84px">COMENTE</div><div class="abs" ${A('up', 'in', .5)} style="left:38px;top:600px;font-size:76px;letter-spacing:-4px;color:#F7F4EE">CERTIFICAÇÃO</div>
      <div class="abs" ${A('fade', 1, 0)} style="left:42px;top:720px;font:400 40px/1.15 Ser">e eu te mando o roteiro</div></div>`,
  ],
  plac: [['Nº 0 — Pare.', 'AI-102, Microsoft, até 2026.', 'Certificação de IA que saiu de linha.'], ['Nº 1 — Três', 'Seleção de certificações, 2027.', 'As que valem a pena agora.'],
    ['Nº 2 — Fundamentos', 'AI-901, Microsoft · AI Practitioner, AWS.', 'Primeiro degrau, sem código.'], ['Nº 3 — Quem constrói', 'AI-103, Microsoft.', 'Substituiu a AI-102.'],
    ['Nº 4 — Produção', 'Professional ML Engineer, Google Cloud.', 'A que ninguém faz.'], ['Nº 5 — Um cuidado', 'AWS ML Specialty, vagas: −86%.', 'Fonte: CertDemand, 2026.'], ['Nº 6 — Comente', 'CERTIFICAÇÃO.', 'O roteiro com os links vai pra você.']],
  wrap: (i, inner) => `<div class="light"></div><div class="base"></div><div class="floor"></div><div class="frame"><div class="mat">${inner}</div></div><div class="plac" ${A('fade', 'in', .6, .6)}><b>${STYLES.museu.plac[i][0]}</b>${STYLES.museu.plac[i][1]}<i>${STYLES.museu.plac[i][2]}</i></div>`,
  frame(t, i, lt) {
    const td = this.transDur; let x = i * W;
    if (i > 0 && lt < td) x = (i - 1 + eio(lt / td)) * W;
    const z = 1.04 + .05 * cl((lt - td) / (D.durs[i] - td)) - (i > 0 && lt < td ? .03 * Math.sin(lt / td * Math.PI) : 0);
    const cx = x + W / 2, cy = 745;
    document.getElementById('world').style.transform = `translate(${W / 2 - cx * z}px,${cy - cy * z}px) scale(${z})`;
  },
};
// ===================== montagem =====================
const S = STYLES[window.VSTYLE];
document.head.insertAdjacentHTML('beforeend', `<style>${BASE}${S.css}</style>`);
const stage = document.createElement('div'); stage.id = 'stage'; document.body.appendChild(stage);
let host = stage; if (S.allVisible) { host = document.createElement('div'); host.id = 'world'; host.style.width = (W * D.starts.length) + 'px'; stage.appendChild(host); }
const scenes = S.scenes.map((f, i) => {
  const s = document.createElement('div'); s.className = 'scene'; if (S.bg && S.bg[i]) s.style.setProperty('--bg', S.bg[i]);
  if (S.allVisible) s.style.left = (i * W) + 'px';
  const inner = S.wrap ? S.wrap(i, f()) : f(); s.innerHTML = `<div class="cam">${S.pre ? S.pre(i) : ''}${inner}</div>`; host.appendChild(s); return s;
});
if (S.overlay) stage.insertAdjacentHTML('beforeend', `<div class="ov">${S.overlay}</div>`);
caps.els = D.words.map((_, i) => { const e = buildCaps(i); stage.appendChild(e); return e; });
window.render = function (t) {
  T = t; let i = 0; while (i < D.starts.length - 1 && t >= D.starts[i + 1]) i++;
  const lt = t - D.starts[i];
  if (S.allVisible) scenes.forEach((s, j) => { animate(s, t - D.starts[j], D.at[j]); S.cam && S.cam(s.firstChild, t - D.starts[j], D.durs[j], j); });
  else {
    scenes.forEach(s => { s.style.display = 'none'; s.style.zIndex = 1; });
    const cur = scenes[i]; cur.style.display = 'block'; cur.style.zIndex = 2;
    let prev = null, p = 1;
    if (i > 0 && lt < S.transDur) { prev = scenes[i - 1]; prev.style.display = 'block'; const plt = t - D.starts[i - 1]; animate(prev, plt, D.at[i - 1]); S.cam(prev.firstChild, plt, D.durs[i - 1], i - 1); p = eio(lt / S.transDur); }
    [cur].concat(prev ? [prev] : []).forEach(s => { s.style.transform = ''; s.style.opacity = 1; s.style.filter = ''; s.style.clipPath = 'none'; });
    S.trans(prev, cur, p, i);
    animate(cur, lt, D.at[i]); S.cam(cur.firstChild, lt, D.durs[i], i);
  }
  S.frame && S.frame.call(S, t, i, lt); caps(i, lt);
};
document.fonts.ready.then(() => { const imgs = [...document.images]; return Promise.all(imgs.map(im => im.complete ? 1 : new Promise(r => { im.onload = im.onerror = r; }))); }).then(() => { render(0); window.ready = true; });

// c01 certificações para engenheiro de IA (PC 24/12)
var SRC_CD = 'Fonte: CertDemand H1 2026 · EUA';
window.SPEC = {tabs: ['GANCHO', 'AS VAGAS', 'A NUVEM', 'OS DEGRAUS', 'CUIDADO'], scenes: [
 {type: 'people', i: 0, tab: 0, kick: 'ANTES DE ESTUDAR · CENA ILUSTRATIVA', title: 'Meses estudando<br>pra <span class="or">qual prova?</span>', desk: {x: 0},
  box: {label: 'PROVA', x: 0, shakeAt: 'saiu', tag: {t: 'saiu de linha', at: 'linha.'}},
  figs: [{x: -2.75, ry: .45, pose: 'type', hair: 'curly', skin: '#8D5524', shirt: 0x3f5f4a, det: 'capuz'}, {x: 3.0, ry: -.45, pose: 'scratch', hair: 'long', skin: '#F1C9A5', shirt: 0xE8E2D6, det: 'gola', bub: 'qual escolho?', bubAt: 'escolhe'}], bot: {x: 1.7}},
 {type: 'chart', i: 1, tab: 1, hook: 'Vagas que pedem<br><i>certificação</i> de IA', bars: [{v: '+450%', k: 'EM 6 MESES', n: 30, or: true, at: '450%'}], src: SRC_CD},
 {type: 'card', i: 2, tab: 2, kick: 'ANTES DE ESCOLHER A PROVA', title: 'Olhe as<br><span class="or">vagas</span>', cardHead: 'A VAGA QUE VOCÊ QUER', cardTitle: 'Qual nuvem ela pede?',
  chips: [{t: 'Azure', at: 'Azure,'}, {t: 'Google Cloud', at: 'Google'}, {t: 'AWS', at: 'AWS.'}]},
 {type: 'card', i: 3, tab: 3, kick: 'DEGRAU 1', title: 'Os<br><span class="or">fundamentos</span>', cardHead: 'FUNDAMENTOS', cardTitle: 'Escolha uma',
  chips: [{t: 'AI-901 · Microsoft', at: 'AI-901'}, {t: 'AI Practitioner · AWS', at: 'Practitioner'}]},
 {type: 'paper', i: 4, tab: 3, label: 'DEGRAU 2', head: 'quem constrói', rows: [
  {t: 'AI-103 · Microsoft', sub: 'SUBSTITUIU A AI-102', mark: '2', at: 'AI-103'}, {t: 'A que mais cresceu em vagas', mark: '+', or: true, at: 'cresceu'},
  {t: 'ou ML Engineer Associate', sub: 'AWS', mark: '=', at: 'Machine'}], src: SRC_CD},
 {type: 'stairs', i: 5, tab: 3, kick: 'DEGRAU 3', title: 'Modelos em<br><span class="or">produção</span>',
  stepsUp: [{t: 'Fundamentos', small: 'DEGRAU 1', at: 'Degrau'}, {t: 'Quem constrói', small: 'DEGRAU 2', at: '3:'}, {t: 'Professional ML Engineer', small: 'DEGRAU 3 · GOOGLE', at: 'Professional'}]},
 {type: 'paper', i: 6, tab: 4, label: 'CUIDADO', head: 'saiu de linha', rows: [
  {t: 'ML Specialty · AWS', sub: 'APOSENTADA', mark: 'x', at: 'Specialty'}, {t: 'Vagas que pediam: −86%', mark: '→', or: true, at: '86%'},
  {t: 'Não estude pra prova que acabou', mark: '!', at: 'estude'}], src: SRC_CD},
 {type: 'cta', i: 7, tab: 4, word: 'CERTIFICAÇÃO', gift: 'O roadmap com os links oficiais', giftAt: 'roadmap'}]};

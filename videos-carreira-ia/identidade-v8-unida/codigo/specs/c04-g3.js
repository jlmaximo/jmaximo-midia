// c04 governança de IA (PC 24/12)
var SRC_IAPP = 'Fonte: página oficial da IAPP';
window.SPEC = {tabs: ['GANCHO', 'O BÁSICO', 'A AIGP', 'O PREÇO', 'PRA QUEM'], scenes: [
 {type: 'people', i: 0, tab: 0, kick: 'A MAIS CARA DO ROADMAP', title: 'Não ensina<br><span class="or">tecnologia</span>', titleAdd: {html: 'É sobre risco.', at: 'risco,'}, desk: {x: 0},
  box: {label: 'RISCO', x: 0, shakeAt: 'risco,', tag: {t: 'quase US$ 800', at: '800'}},
  figs: [{x: -2.75, ry: .45, pose: 'cross', hair: 'long', skin: '#C68A5E', shirt: 0x2b2b2b, det: 'gola', bub: 'tecnologia?', bubAt: 'tecnologia.'}], bot: {x: 2.4}, src: SRC_IAPP},
 {type: 'card', i: 1, tab: 1, kick: 'DEGRAU 1', title: 'O básico<br><span class="or">de IA</span>', cardHead: 'FUNDAMENTOS', cardTitle: 'Escolha uma',
  chips: [{t: 'Generative AI Leader · Google', at: 'Generative'}, {t: 'AI Practitioner · AWS', at: 'Practitioner'}]},
 {type: 'paper', i: 2, tab: 2, label: 'DEGRAU 2', head: 'AIGP, da IAPP', rows: [
  {t: 'Associação de privacidade', sub: 'INTERNACIONAL', mark: '1', at: 'associação'}, {t: 'Governar o uso de IA', sub: 'NUMA EMPRESA', mark: '→', or: true, at: 'governar'}], src: SRC_IAPP},
 {type: 'chart', i: 3, tab: 3, hook: 'Quanto custa<br>a <i>AIGP</i>', bars: [{v: 'US$ 649', k: 'ASSOCIADO', n: 16, at: '649'}, {v: 'US$ 799', k: 'NÃO ASSOCIADO', n: 20, or: true, at: '799'}],
  notes: [{t: 'vale 2 anos', small: 'CERTIFICADO', at: 'dois', x: 0, y: 3.6}], src: SRC_IAPP},
 {type: 'people', i: 4, tab: 4, kick: 'QUEM MAIS APROVEITA', title: 'Cuida de LGPD?<br><span class="or">Próximo passo</span>',
  figs: [{x: -2.25, s: .85, ry: .25, pose: 'cross', hair: 'bun', skin: '#5A3A22', shirt: 0x2b2b2b, det: 'cracha', bub: 'jurídico', bubAt: 'jurídico,'},
         {x: -.75, s: .85, ry: .1, pose: 'talk', hair: 'cap', skin: '#F1C9A5', shirt: 0x6d7b8a, det: 'bolso', bub: 'compliance', bubAt: 'compliance,'},
         {x: .75, s: .85, ry: -.1, pose: 'think', hair: 'long', skin: '#C68A5E', shirt: 0x3f5f4a, det: 'gola', bub: 'privacidade', bubAt: 'privacidade'},
         {x: 2.25, s: .85, ry: -.25, pose: 'point', hair: 'curly', skin: '#8D5524', shirt: 0xE8E2D6, det: 'ziper', bub: 'auditoria', bubAt: 'auditoria.', cheerAt: 'natural.'}], bot: {x: 0, z: 2.3, cheerAt: 'natural.'}},
 {type: 'cta', i: 5, tab: 4, word: 'CERTIFICAÇÃO', gift: 'O roadmap com os links oficiais', giftAt: 'roadmap'}]};

// c03 certificação de IA sem programar (PC 24/12)
var SRC_G = 'Fonte: página oficial do Google Cloud';
window.SPEC = {tabs: ['GANCHO', 'O PRIMEIRO', 'A NUVEM', 'A PROVA REAL', 'O MAPA'], scenes: [
 {type: 'people', i: 0, tab: 0, kick: 'SE VOCÊ NÃO PROGRAMA', title: 'Certificação de IA<br><span class="or">não é pra você?</span>',
  figs: [{x: -1.4, ry: .3, pose: 'scratch', hair: 'long', skin: '#5A3A22', shirt: 0xE8E2D6, det: 'gola,barra', bub: 'não programo', bubAt: 'programa'},
         {x: 1.4, ry: -.3, pose: 'shrug', hair: 'cap', skin: '#E0AC7E', shirt: 0x3f5f4a, det: 'listra', bub: '?', bubAt: 'você?'}], bot: {x: 2.9}},
 {type: 'card', i: 0, from: 'Tem', tab: 0, kick: 'TEM UMA', title: 'Sem nenhuma<br><span class="or">linha de código</span>', cardHead: 'CERTIFICAÇÃO DE IA', cardTitle: 'Pra quem não programa',
  chips: [{t: 'US$ 99', at: '99', or: true}, {t: '0 linhas de código', at: 'código.'}], src: SRC_G},
 {type: 'paper', i: 1, tab: 1, label: 'DEGRAU 1', head: 'Generative AI Leader · Google', rows: [
  {t: 'Prova de 90 minutos', mark: '1', at: 'noventa'}, {t: 'Preparação oficial gratuita', mark: 'ok', or: true, at: 'gratuita.'}], src: SRC_G},
 {type: 'card', i: 2, tab: 2, kick: 'OUTRA NUVEM?', title: 'As<br><span class="or">equivalentes</span>', cardHead: 'MESMO DEGRAU', cardTitle: 'Se a empresa usa outra nuvem',
  chips: [{t: 'AI Practitioner · AWS', at: 'Practitioner'}, {t: 'AI-901 · Microsoft', at: 'AI-901'}]},
 {type: 'people', i: 3, tab: 2, kick: 'DEGRAU 2 · CENA ILUSTRATIVA', title: 'Escolha a nuvem<br><span class="or">pelo mercado</span>', desk: {x: 0},
  box: {label: 'VAGAS', x: 0, tag: {t: 'qual nuvem pedem?', at: 'pedem:'}},
  figs: [{x: -2.75, ry: .45, pose: 'point', hair: 'bun', skin: '#8D5524', shirt: 0xD97757, det: 'cracha', bub: 'Azure?', bubAt: 'Azure,'},
         {x: 3.0, ry: -.45, pose: 'think', hair: 'hat', hairCol: 0xE8E2D6, skin: '#F1C9A5', shirt: 0x2b2b2b, det: 'ziper', bub: 'Google Cloud? AWS?', bubAt: 'Google'}], bot: {x: 1.7}},
 {type: 'stairs', i: 4, tab: 3, kick: 'DEGRAU 3', title: 'Aplique num<br><span class="or">processo real</span>', titleAdd: {html: 'Sem uso vira enfeite.', at: 'Certificado'},
  stepsUp: [{t: 'Fundamentos', small: 'DEGRAU 1', at: 'Degrau'}, {t: 'A nuvem certa', small: 'DEGRAU 2', at: '3:'}, {t: 'Antes e depois', small: 'DEGRAU 3', at: 'mostre'}]},
 {type: 'cta', i: 5, tab: 4, word: 'CERTIFICAÇÃO', gift: 'O roadmap com os links oficiais', giftAt: 'roadmap'}]};

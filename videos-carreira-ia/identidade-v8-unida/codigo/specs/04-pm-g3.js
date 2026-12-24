// EP04 gerente de produto de IA (PC 24/12).
var SRC_PM = 'Fonte: AI Product Manager Hiring Report 2026 · 2.448 vagas · 53 países';
window.SPEC = {tabs: ['GANCHO', 'O CARGO', 'O TESTE', 'O SALÁRIO', 'O RECADO'], scenes: [
 {type: 'people', i: 0, tab: 0, kick: 'SE VOCÊ NÃO PROGRAMA', title: 'Ficou de fora<br><span class="or">da IA?</span>',
  figs: [{x: -1.4, ry: .3, pose: 'scratch', hair: 'long', shirt: 0xE8E2D6, det: 'gola,barra', skin: '#8D5524', bub: 'não programo', bubAt: 'programa'},
         {x: 1.4, ry: -.3, pose: 'shrug', hair: 'cap', shirt: 0x3f5f4a, det: 'listra', skin: '#F1C9A5', bub: '?', bubAt: 'fora'}], bot: {x: 2.9}},
 {type: 'chart', i: 0, from: 'Em', tab: 0, hook: 'Sem linguagem<br>de <i>programação</i>', bars: [{v: '16%', k: 'CITAM', n: 6, at: 'Em'}, {v: '84%', k: 'NÃO CITAM', n: 30, or: true, at: '84%', side: true}], src: SRC_PM},
 {type: 'card', i: 1, tab: 1, kick: 'O CARGO', title: 'Quem decide<br>a <span class="or">IA do produto</span>', cardHead: 'GERENTE DE PRODUTO DE IA', cardDate: 'O QUE DECIDE', cardTitle: 'Gerente de produto de IA',
  lines: [{t: 'O que a IA deve fazer', at: 'fazer,'}, {t: 'Pra quem', at: 'quem,'}, {t: 'Quando está boa pra lançar', at: 'lançar.'}]},
 {type: 'paper', i: 2, tab: 1, label: 'NÃO É VAGA FÁCIL', head: '+2 mil vagas analisadas', rows: [
  {t: 'Básico de produto', sub: 'O QUE MAIS APARECE', mark: '1', at: 'básico'}, {t: '76% das vagas', mark: '→', or: true, big: true, at: '76%'}], src: SRC_PM},
 {type: 'people', i: 3, tab: 2, kick: 'A HABILIDADE NOVA · CENA ILUSTRATIVA', title: 'Avaliar<br><span class="or">a IA</span>', desk: {x: 0},
  box: {label: 'IA', x: 0, tag: {t: 'resposta certa?', at: 'certa'}, greenAt: 'cliente.', tag2: 'testada'},
  figs: [{x: -2.75, ry: .45, pose: 'type', hair: 'hat', hairCol: 0xE8E2D6, shirt: 0x2b2b2b, det: 'ziper', skin: '#E0AC7E', cheerAt: 'cliente.'}], bot: {x: 2.4}},
 {type: 'chart', i: 4, tab: 2, hook: 'Avaliar IA é<br><i>obrigatório</i>', bars: [{v: '34%', k: 'DESEJÁVEL', n: 9, at: 'desejável,'}, {v: '66%', k: 'OBRIGATÓRIO', n: 18, or: true, at: '66%', side: true}], src: SRC_PM},
 {type: 'card', i: 5, tab: 3, kick: 'QUANTO PAGA', title: 'A vaga<br><span class="or">típica</span>', cardHead: 'MEDIANA ANUNCIADA', cardDate: 'VAGAS DO MUNDO TODO', cardTitle: 'Gerente de produto de IA',
  chips: [{t: 'US$ 193 mil por ano', at: '193', or: true}, {t: '~5 anos de experiência', at: '5'}], src: SRC_PM},
 {type: 'paper', i: 6, tab: 4, label: 'CUIDADO', head: 'leia assim:', rows: [
  {t: 'Levantamento independente', mark: '1', at: 'independente,'}, {t: 'Vagas do mundo todo', sub: 'A MAIORIA FORA DO BRASIL', mark: '2', at: 'mundo'},
  {t: 'Direção, não regra', mark: '→', or: true, at: 'direção,'}]},
 {type: 'cta', i: 7, tab: 4, word: 'CARREIRA', gift: 'O mapa do que estudar pra esse cargo', giftAt: 'mapa'}]};

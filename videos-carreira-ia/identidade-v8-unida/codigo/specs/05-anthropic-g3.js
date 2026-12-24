// EP05 vagas da empresa que faz o Claude (PC 24/12). Sem destacar a área comercial.
var SRC_AN = 'Fonte: quadro oficial de vagas da Anthropic · consultado em 24/12/2026';
window.SPEC = {tabs: ['GANCHO', 'AS VAGAS', 'OS CARGOS', 'SEGURANÇA', 'O RECADO'], scenes: [
 {type: 'people', i: 0, tab: 0, kick: 'NUMA EMPRESA DE IA', title: 'Só trabalha<br><span class="or">cientista?</span>',
  figs: [{x: -2.4, ry: .35, pose: 'think', hair: 'curly', shirt: 0xE8E2D6, det: 'gola', skin: '#5A3A22', bub: 'só cientista?', bubAt: 'cientista?'},
         {x: 0, pose: 'cross', hair: 'bun', shirt: 0x3f5f4a, det: 'cracha', skin: '#F1C9A5'},
         {x: 2.4, ry: -.35, pose: 'shrug', hair: 'cap', shirt: 0x2b2b2b, det: 'capuz', skin: '#C68A5E'}], bot: {x: 1.2, z: 2.2, cheerAt: 'Claude.'}},
 {type: 'chart', i: 1, tab: 1, hook: 'Na empresa<br>que faz o <i>Claude</i>', bars: [{v: '736', k: 'VAGAS ABERTAS', n: 34, at: '736'}, {v: '1 em 10', k: 'PESQUISA EM IA', n: 4, or: true, at: 'pesquisar', side: true}], src: SRC_AN},
 {type: 'card', i: 2, tab: 1, kick: 'O RESTO', title: 'Fora da<br><span class="or">pesquisa</span>', cardHead: 'VAGAS POR ÁREA', cardDate: '', cardTitle: 'Áreas que não são de pesquisa',
  chips: [{t: 'IA aplicada', at: 'aplicada,'}, {t: 'Produto', at: 'produto,'}, {t: 'Finanças', at: 'finanças,'}, {t: 'Segurança', at: 'segurança'}, {t: 'Jurídico', at: 'jurídico.'}], src: SRC_AN},
 {type: 'people', i: 3, tab: 2, kick: 'UM CARGO QUE APARECE MUITO · CENA ILUSTRATIVA', title: 'Applied AI<br><span class="or">Architect</span>', desk: {x: 0},
  box: {label: 'Claude', x: 0, tag: {t: 'como usar aqui?', at: 'colocar'}},
  figs: [{x: -2.75, ry: .45, pose: 'talk', hair: 'long', shirt: 0xD97757, det: 'cracha', skin: '#8D5524', bub: 'desenha o plano', bubAt: 'desenha', bubHi: true},
         {x: 2.8, ry: -.45, pose: 'think', hair: 'cap', shirt: 0x6d7b8a, det: 'bolso', skin: '#E0AC7E', bub: 'cliente', bubAt: 'cliente'}], bot: {x: 1.7}},
 {type: 'stairs', i: 4, tab: 2, kick: 'OUTRO CARGO', title: 'Cuida do<br><span class="or">depois</span>',
  stepsUp: [{t: 'Implantou', small: 'COMEÇO', at: 'Outro'}, {t: 'Acompanha', small: 'MEIO', at: 'acompanha'}, {t: 'Uso de verdade', small: 'DIA A DIA', at: 'verdade'}]},
 {type: 'paper', i: 5, tab: 3, label: 'SEGURANÇA DO USO', head: 'um time só pra isso', rows: [
  {t: 'O que pode', mark: 'ok', at: 'pode,'}, {t: 'O que não pode', mark: 'x', at: 'pode#1'}, {t: 'Investiga abuso', mark: '→', or: true, at: 'investiga'}]},
 {type: 'card', i: 6, tab: 4, kick: 'A MÁ NOTÍCIA', title: 'E no<br><span class="or">Brasil?</span>', cardHead: 'LOCAL DAS VAGAS', cardDate: '', cardTitle: 'Vagas no Brasil hoje',
  chips: [{t: 'nenhuma', at: 'nenhuma', or: true}], src: SRC_AN},
 {type: 'paper', i: 6, from: 'Mas', tab: 4, label: 'O RECADO VALE PRA CÁ', head: 'a IA abre vaga pra quem sabe', rows: [
  {t: 'Explicar', mark: '1', at: 'explicar,'}, {t: 'Implantar', mark: '2', at: 'implantar'}, {t: 'Cuidar', mark: '3', at: 'cuidar,'}, {t: 'Não só programar', mark: '+', or: true, at: 'programa.'}]},
 {type: 'cta', i: 7, tab: 4, word: 'CARREIRA', gift: 'O mapa do que estudar pra cada caminho', giftAt: 'mapa'}]};

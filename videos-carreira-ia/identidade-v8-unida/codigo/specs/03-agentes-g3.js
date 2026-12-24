// EP03 engenheiro de agentes (PC 24/12). Fontes: ver SRC no topo; trocar se a nuvem anotar outra no LEIA.
var SRC_AG = 'Fonte: Lightcast · EUA · vagas que citam IA agêntica · 2025', SRC_BR = 'Fonte: PwC, Barômetro de Empregos de IA 2026 · Brasil';
window.SPEC = {tabs: ['GANCHO', 'O CARGO', 'O TRABALHO', 'O PERFIL', 'O RECADO'], scenes: [
 {type: 'stairs', i: 0, tab: 0, kick: 'O MERCADO SUBIU UM DEGRAU', title: 'Prompt já não<br>é <span class="or">diferencial</span>',
  stepsUp: [{t: 'Usar o chat', small: 'ONTEM', at: 'Você'}, {t: 'Escrever prompt', small: 'HOJE', at: 'prompt.'}, {t: '?', small: 'A PRÓXIMA', at: 'pulou'}]},
 {type: 'chart', i: 1, tab: 0, hook: 'Vagas que já<br>pedem <i>isso</i>', bars: [{v: '86 mil', k: 'VAGAS EM 1 ANO', n: 40, or: true, at: '86'}], src: SRC_AG},
 {type: 'card', i: 1, from: 'construir', tab: 1, kick: 'A HABILIDADE', title: 'Construir<br><span class="or">agentes de IA</span>', cardHead: 'O CARGO', cardDate: 'EM INGLÊS: AI AGENT ENGINEER', cardTitle: 'Engenheiro de agentes',
  lines: [{t: 'Faz a IA trabalhar sozinha', at: 'engenheiro'}]},
 {type: 'paper', i: 2, tab: 2, label: 'A DIFERENÇA', head: 'chatbot × agente', rows: [
  {t: 'Chatbot responde', sub: 'E PARA AÍ', mark: '1', at: 'chatbot'},
  {t: 'Agente recebe uma meta', mark: '2', or: true, at: 'meta,'},
  {t: 'Divide em etapas', mark: '→', at: 'divide'},
  {t: 'Usa os sistemas', sub: 'DA EMPRESA', mark: '→', at: 'usa'},
  {t: 'Entrega o resultado', mark: 'ok', or: true, at: 'entrega'}]},
 {type: 'people', i: 3, tab: 2, kick: 'A PARTE DIFÍCIL · CENA ILUSTRATIVA', title: 'Decidir onde<br>ele <span class="or">para</span>', desk: {x: 0},
  box: {label: 'AGENTE', x: 0, shakeAt: 'trabalhar.', tag: {t: 'pare aqui', at: 'para.'}},
  figs: [{x: -2.75, ry: .45, pose: 'think', hair: 'bun', shirt: 0x3f5f4a, det: 'cracha', skin: '#C68A5E'}], bot: {x: 2.4}},
 {type: 'people', i: 4, tab: 2, kick: 'O QUE O ENGENHEIRO DEFINE', desk: {x: 0},
  steps: [{t: 'O que ele faz sozinho', at: 'sozinho,'}, {t: 'Onde pede aprovação', at: 'aprovação'}, {t: 'Como achar o erro', at: 'errou.'}],
  box: {label: 'AGENTE', x: 0, greenAt: 'pessoa,', tag2: 'aprovado'},
  figs: [{x: -2.75, ry: .45, pose: 'point', hair: 'bun', shirt: 0x3f5f4a, det: 'cracha', skin: '#C68A5E', bub: 'eu aprovo', bubAt: 'aprovação', cheerAt: 'pessoa,'},
         {x: 3.0, ry: -.45, pose: 'think', hair: 'curly', skin: '#5A3A22', shirt: 0x2b2b2b, det: 'ziper', bub: 'errou?', bubAt: 'errou.', bubHi: true}], bot: {x: 1.7}},
 {type: 'card', i: 5, tab: 3, kick: 'O PERFIL', title: 'De onde<br><span class="or">essa pessoa vem</span>', cardHead: 'QUEM CHEGA LÁ', cardDate: '', cardTitle: 'Engenheiro de agentes',
  lines: [{t: 'Vem de engenharia de software', at: 'software'}, {t: 'ou de dados', at: 'dados.'}], chips: [{t: 'paga acima da média das vagas de IA', at: 'acima', or: true}], src: 'Fonte: Lightcast, ago/2026 · mediana anunciada · EUA'},
 {type: 'chart', i: 6, tab: 4, hook: '<i>Cuidado</i><br>com o número', bars: [{v: '86 mil', k: 'VAGAS EM 1 ANO', n: 40, at: 'Cuidado'}],
  notes: [{t: 'É dado de fora', small: 'ATENÇÃO', at: 'fora.', x: 1.9, y: 2.2}], src: SRC_AG},
 {type: 'chart', i: 6, from: 'Mas', tab: 4, hook: 'No Brasil: vagas<br>que pedem <i>IA</i>', bars: [{v: '1,1%', k: '1 ANO ANTES', n: 5, at: 'fatia'}, {v: '3,6%', k: 'HOJE', n: 16, or: true, at: 'triplicou', side: true}], src: SRC_BR},
 {type: 'cta', i: 7, tab: 4, word: 'CARREIRA', gift: 'O mapa do que estudar pra esse cargo', giftAt: 'mapa'}]};

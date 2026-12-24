window.SPEC = {tabs: ['GANCHO', 'O TRABALHO', 'AS VAGAS', 'A DIFERENÇA', 'O PROJETO'], scenes: [
 {type: 'people', i: 0, tab: 0, kick: 'CENA ILUSTRATIVA', title: 'Já programa e<br>quer ir pra IA?', titleAdd: {html: '<br>Pare de treinar do zero.', at: 'para'}, desk: {x: .5}, box: {label: 'MODELO|DO ZERO', x: .5, shakeAt: 'para', tag: {t: 'não é por aqui', at: 'zero.'}},
  figs: [{x: -2.2, z: .5, ry: .7, pose: 'type', skin: '#8D5524', shirt: 0x6d7b8a, hair: 'curly', det: 'capuz,bolso', bub: 'treinando…', bubAt: 0}], bot: {x: 2.6, wave: true}},
 {type: 'paper', i: 1, tab: 1, label: 'O TRABALHO DE VERDADE', head: 'é outro:', rows: [
  {t: 'Modelo pronto', sub: 'VOCÊ NÃO TREINA, VOCÊ USA', mark: '1', at: 'pronto'}, {t: 'Dados da empresa', sub: 'DOCUMENTOS, SISTEMAS, REGRAS', mark: '+', at: 'dados'}, {t: 'IA que funciona', sub: 'NO CASO REAL, NÃO NO EXEMPLO', mark: '=', or: true, at: 'empresa.'}]},
 {type: 'people', i: 2, tab: 2, kick: 'O QUE AS VAGAS PEDEM', steps: [{t: 'Usar modelos prontos', at: 'usar'}, {t: 'IA que consulta documentos', at: 'consultar'}, {t: 'Encadear etapas num fluxo', at: 'encadear'}],
  figs: [{x: -2.3, pose: 'cross', hair: 'long', shirt: 0x3f5f4a, det: 'gola,barra', ry: .4}, {x: 0, z: .2, pose: 'talk', hair: 'bun', shirt: 0xD97757, det: 'cracha', happy: true}, {x: 2.3, pose: 'think', hair: 'hat', hairCol: 0xE8E2D6, shirt: 0x2b2b2b, det: 'ziper', ry: -.4}], bot: {x: 1.15, z: 2.3}},
 {type: 'paper', i: 3, tab: 3, label: 'A DIFERENÇA', head: 'o que separa os dois?', rows: [
  {t: 'Demonstração', sub: 'FUNCIONA NO EXEMPLO ESCOLHIDO', mark: 'x', at: 'demonstracao'}, {t: 'Produto', sub: 'FUNCIONA COM A PERGUNTA DE QUALQUER UM', mark: 'ok', at: 'produto'}, {t: 'Medir se a IA acertou', mark: '→', or: true, at: 'medir'}], foot: {t: 'é isso que as vagas cobram', at: 'acertou.'}},
 {type: 'card', i: 4, tab: 4, kick: 'SEU PROJETO', title: 'Mostre onde<br>ele <span class="or">erra</span>', cardHead: 'PROJETO DE PORTFÓLIO', cardDate: 'EXEMPLO', cardTitle: 'Assistente sobre documentos públicos',
  chips: [{t: 'onde acerta', at: 'mostre'}, {t: 'onde erra', or: true, at: 'erra.'}], lines: [{t: 'Mostra, na prática, o que você sabe fazer', at: 'pratica'}]},
 {type: 'cta', i: 5, tab: 4, word: 'CARREIRA', gift: 'O mapa do que estudar em cada etapa'}]};

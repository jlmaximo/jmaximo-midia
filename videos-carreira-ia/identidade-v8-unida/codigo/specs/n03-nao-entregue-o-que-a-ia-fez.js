window.SPEC = {tabs: ['GANCHO', 'POR QUÊ', 'EM TRÊS', 'RESULTADO', 'A LISTA'], scenes: [
 {type: 'people', i: 0, tab: 0, kick: 'CENA ILUSTRATIVA', title: 'Pediu tudo pra IA,<br>colou e entregou', titleAdd: {html: 'É assim que se queima.', at: 'queima'}, desk: {x: .5}, box: {label: 'IA', x: .5, shakeAt: 'cola', tag: {t: 'copiar e colar', at: 'cola'}},
  figs: [{x: -2.2, z: .5, ry: .7, pose: 'type', hair: 'cap', shirt: 0x6d7b8a, det: 'gola', skin: '#E0AC7E'}], bot: {x: 2.6, wave: true}},
 {type: 'paper', i: 1, tab: 1, label: 'POR QUÊ', head: 'o erro sai com o seu nome', rows: [{t: 'Erro da IA', sub: 'ASSINADO POR VOCÊ', mark: 'x', at: 'erro'}, {t: 'O jeito certo divide em três', mark: '3', or: true, at: 'divide'}]},
 {type: 'people', i: 2, tab: 2, kick: 'DIVIDA O TRABALHO', steps: [{t: 'A IA faz o rascunho', at: 'Um:'}, {t: 'Você confere', at: 'Dois:', ai: 3}, {t: 'Você decide', at: 'Tres:', ai: 4}], desk: {x: 0}, box: {label: 'IA', x: 0},
  figs: [{x: -2.5, z: .3, ry: .5, pose: 'point', hair: 'cap', shirt: 0x6d7b8a, det: 'gola', skin: '#E0AC7E', happy: true}, {x: 2.5, z: .2, pose: 'think', hair: 'curly', shirt: 0x3f5f4a, det: 'bolso', ry: -.5, skin: '#8D5524'}], bot: {x: 1.3, z: 2.3}},
 {type: 'paper', i: 5, tab: 3, label: 'O RESULTADO', head: 'não pule o passo dois', rows: [{t: 'Faz os três passos', sub: 'ENTREGA MAIS RÁPIDO, SEM PASSAR VERGONHA', mark: 'ok', or: true, at: 'entrega'}, {t: 'Pula o passo dois', sub: 'DESCOBRE DO PIOR JEITO', mark: 'x', at: 'pula'}]},
 {type: 'cta', i: 6, tab: 4, word: 'CARREIRA', gift: 'A lista do que conferir sempre', giftAt: 'lista'}]};

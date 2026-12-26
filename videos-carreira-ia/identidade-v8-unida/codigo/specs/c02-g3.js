// c02 FDE: roadmap de certificações (PC 24/12)
window.SPEC = {tabs: ['GANCHO', 'O CAMINHO', 'A NUVEM', 'OS DEGRAUS', 'O MAPA'], scenes: [
 {type: 'people', i: 0, tab: 0, kick: 'FORWARD DEPLOYED ENGINEER', title: 'Qual é a<br><span class="or">certificação?</span>', titleAdd: {html: 'Ela não existe.', at: 'existe.'}, desk: {x: 0},
  box: {label: 'FDE', x: 0, shakeAt: 'Para:', tag: {t: 'não existe', at: 'existe.'}},
  figs: [{x: -2.75, ry: .45, pose: 'think', hair: 'bun', skin: '#C68A5E', shirt: 0x2b2b2b, det: 'ziper', bub: 'qual prova?', bubAt: 'certificação?'}], bot: {x: 2.4}},
 {type: 'paper', i: 1, tab: 1, label: 'MAS EXISTE UM CAMINHO', head: 'começa pela nuvem', rows: [
  {t: 'Existe um caminho', mark: '→', at: 'caminho,'}, {t: 'A nuvem que mais aparece', sub: 'NAS VAGAS QUE VOCÊ QUER', mark: '1', or: true, at: 'nuvem'}]},
 {type: 'card', i: 2, tab: 2, kick: 'OLHE AS VAGAS', title: 'Qual<br><span class="or">nuvem?</span>', cardHead: 'A VAGA QUE VOCÊ QUER', cardTitle: 'Qual nuvem ela pede?',
  chips: [{t: 'Azure', at: 'Azure,'}, {t: 'Google Cloud', at: 'Google'}, {t: 'AWS', at: 'AWS.'}]},
 {type: 'paper', i: 3, tab: 3, label: 'DEGRAU 1', head: 'arquitetura de nuvem', rows: [
  {t: 'Solutions Architect Associate', sub: 'AWS', mark: '1', at: 'Solutions'}, {t: 'ou a equivalente da sua nuvem', mark: '=', or: true, at: 'equivalente'}]},
 {type: 'card', i: 4, tab: 3, kick: 'DEGRAU 2', title: 'IA<br><span class="or">aplicada</span>', cardHead: 'CERTIFICAÇÕES', cardTitle: 'Escolha uma',
  chips: [{t: 'AI-103 · Microsoft', at: 'AI-103'}, {t: 'ML Engineer Associate · AWS', at: 'Machine'}]},
 {type: 'stairs', i: 5, tab: 3, kick: 'DEGRAU 3', title: 'O que nenhuma<br><span class="or">prova dá</span>',
  stepsUp: [{t: 'Nuvem', small: 'DEGRAU 1', at: 'Degrau'}, {t: 'IA aplicada', small: 'DEGRAU 2', at: '3,'}, {t: 'Caso real com cliente', small: 'DEGRAU 3', at: 'caso'}]},
 {type: 'cta', i: 6, tab: 4, word: 'CERTIFICAÇÃO', gift: 'O roadmap com os links oficiais', giftAt: 'roadmap'}]};

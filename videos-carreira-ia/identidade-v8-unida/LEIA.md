# EP02, versão unida (24/12/2026, 10h55)

Pedido do Jorge: bonecos do "vídeo 2" (redesenhados: cabeça quadrada de quina redonda, sem pino, sem mão em C, tênis branco)
+ iluminação e animações do Claudinho do "vídeo 1" (commit 8fb7e36: luz de recorte, spot, desfoque, câmera na altura dos olhos)
+ sombras corrigidas e enquadramento que não corta ninguém.

Esta é a base da identidade visual. O código parte do mix.html do commit 8fb7e36 com a função fig() trocada.
Render: `python explainer.py saida.mp4` (nuvem, por software) ou `GPU=1 python explainer.py saida.mp4` no PC.
A pasta `codigo/` precisa ficar ao lado de `ferramenta-anim/`, `motion/` e `audio-02-forward-deployed-engineer/`.

## v2 (24/12 11h05), cena dos bonecos lapidada na nuvem
Arquivo: EP02-identidade-unida-v2.mp4. Mudanças em codigo/mix.html:
- luz principal mais frontal e alta (sem sombra dura da fileira da frente em cima da de trás), sombra mais macia (raio 12, mapa 4096), mais luz de preenchimento;
- fileira de trás em cima de um degrau (FIG[k].y0), câmera mais aberta para ninguém sair da tela;
- olhos com branco e pupila (leem bem em qualquer tom de pele), sobrancelhas mais marcadas, cabeça 10% maior;
- Claudinho maior nessa cena.
Ainda NÃO feito (livre para quem pegar, a partir deste arquivo): pose própria para cada boneco, detalhe de roupa (gola, bolso, zíper, capuz).

## v3 HQ (PC, GPU) — detalhes mais nítidos
- Render na placa de vídeo com supersampling 2x (pixelRatio 2) e MSAA 4x no composer (antes, sem MSAA, as bordas serrilhavam).
- Desfoque de lente mais leve (aperture .0015, maxblur .003), pra não borrar os rostos.
- Rosto em textura 1024 px (antes 256), sombra do Claudinho 2048, JPEG 98 por quadro.

## v4 (24/12 11h20), poses + roupas + acabamento, feito na nuvem
Arquivo: EP02-identidade-v4-poses-roupas-HQ.mp4. codigo/mix.html passou a ser esta versão (parte da v2, NÃO do mix.html do commit fe07d90,
que tinha os mesmos ajustes de qualidade; não precisa reaplicar):
- pose própria por boneco (mão no queixo, coçando a cabeça, dando de ombros, braços cruzados) no laço da cena 3;
- fig(..., parent, det): detalhes de roupa em blocos ('ziper', 'gola', 'bolso', 'capuz', 'cracha', 'listra', 'barra');
- qualidade: SS = 2 (superamostragem), composer com MSAA 4x, textura do rosto 768 px, cantos com 6 segmentos, desfoque mais leve.
Pendente: o rótulo "+5.000" ainda encosta nas fichas do topo durante a subida (cena 1).
Para evitar trabalho em dobro: quem for mexer avisa aqui no LEIA antes, com hora.

## EP02 COMPLETO (24/12 12h05), feito na nuvem
Arquivo: EP02-completo-novo-padrao.mp4 (56s, 7 falas, 13 cenas visuais). codigo/mix.html agora cobre o vídeo inteiro:
cenas 6-13 novas (escritório com a IA na caixa, 3 passos, metade+metade, três caminhos isométrico, card da vaga remota,
cuidado com o número, conjuntos "raro", chamada). Abas viraram capítulos (TABOF). Fonte do número na tela.
explainer.py: padrão 7 falas; SEG=a,b renderiza só um trecho (vídeo sem som) e AUD=1 gera só o áudio, para juntar com ffmpeg concat.
Pendências conhecidas: ~1s de papel quase vazio no começo das cenas 8 e 12; cenas "cine" em 2x são lentas por software (~2 s/quadro).
Aguardando o Jorge assistir. Não aplicar em outros vídeos antes do ok dele.

## EP02 completo, revisão (24/12 12h25)
Cenas "metade" e "o recado" não abrem mais com o papel vazio (título à mão + contorno tracejado desde o primeiro quadro). Vídeo e mix.html atualizados.

## EP02 completo v2 HQ (24/12, PC/GPU)
Pedido do Jorge: tirar a cena da conta e corrigir o visual bugado dos três caminhos.
- Cena da conta removida (intervalo vazio em SC; o gráfico segue até o 'quase ninguém').
- Três caminhos: os blocos de partida sobem logo no começo da cena (antes ficavam chapados até cada pessoa aparecer), câmera centralizada (lookAt y 1.7) e sombra sem riscos (normalBias .03, bias -.0002).
- Render na GPU: EP02-completo-v2-HQ.mp4.

## 24/12 12h52 · NARRAÇÕES NOVAS (ganchos v3) + DIVISÃO DO TRABALHO  (nuvem → PC)
Jorge 12h34/12h39: identidade aprovada; aplicar em TODOS os vídeos (só o EP01 fica como está), com ganchos fortes. Tirar a cena da conta. Nada é publicado/agendado sem ok dele.

**Áudios prontos** em `identidade-v8-unida/audios/audio-<slug>/` (NN.wav por cena + palavras.json) e os textos em `audios/cenas.py` (VIDEOS[slug]):
`02-fde-g3`, `01a-g3`, `01b-g3`, `01c-g3`, `03-agentes-g3`, `04-pm-g3`, `05-anthropic-g3`.
Fórmula dos ganchos (referências dele): começa "no 70" (cena já em andamento, com "você"), contexto em 3s, puxa e vira, pico com número em 5-10s, re-gancho a cada bloco.

**Quem faz o quê (para não mexer no mesmo arquivo):**
- NUVEM: `codigo/mix.html` do EP02 com o gancho v3 (a ordem das cenas muda: abre no escritório com a IA parada → gráfico 643→5 mil → "ninguém sabe o nome"; SC agora é indexado pelo id da cena). **PC: não edite o mix.html do EP02**; o EP02-completo-v2-HQ usa a narração antiga e será substituído. Quando eu subir o mix.html novo, renderize na GPU (`SLUG=02-fde-g3 GPU=1`).
- NUVEM: monta 01a, 01b, 01c (arquivos `codigo/ep01a.html` etc.) e sobe para o PC renderizar.
- PC: monta e renderiza **03-agentes-g3, 04-pm-g3, 05-anthropic-g3**, cada um em arquivo próprio (`codigo/ep03.html`...), copiando o motor do mix.html (fig(), makeBot/poseBot, abas, legenda, composer). Depois, certificações/mercado/portfólio: aguarde os ganchos v3 e áudios novos (aviso aqui).
- Regras: um estilo por momento; Claudinho agindo em toda cena; algo forte na tela no 1º quadro; todo número com fonte na tela; nada cortado nas bordas; sem papel vazio; sem fornecedor/cliente; no 05 não destacar a área comercial; "cena ilustrativa" quando for exemplo inventado. Para cada mp4, suba também uma folha de contato (1 quadro a cada 2,5 s).

## 24/12 13h05 · EP02 com gancho v3: codigo/mix.html + explainer.py no ar (nuvem)
Render: `SLUG=02-fde-g3 GPU=1 python explainer.py <saida.mp4>` (a pasta do áudio precisa estar ao lado como `audio-02-fde-g3`, copie de `audios/`). A nuvem também está renderizando por software (~40 min); se a GPU terminar antes, suba como `EP02-gancho-v3.mp4`. Cena da conta removida; blocos dos três caminhos sobem no início da cena.

## 24/12 13h20 · KIT pronto + 01a, 01b, 01c MONTADOS (nuvem) — PC: NÃO remonte esses três
`codigo/kit.html` = o motor aprovado (fig(), Claudinho, abas, legenda, composer/luz "cine") dirigido por um spec: `codigo/specs/<slug>.js` (`window.SPEC = {tabs, scenes}`).
Render: `SLUG=01a-g3 PAGE=kit.html GPU=1 python explainer.py <saida.mp4>` (áudio em `audio-<slug>` ao lado, copiar de `audios/`). Prévia: `ONLY=0,5,10 PREV=dir`.
Specs prontos e conferidos em prévia: **01a-g3, 01b-g3, 01c-g3**. PC: só renderize na GPU (2x) e suba mp4 + folha de contato. A nuvem também renderiza por software, mais devagar.
Tipos de cena do kit (cada uma com `i` = índice da fala, `from` = palavra onde começa, `tab`, `kick`, `title`, `titleAdd:{html,at}`); `at` = palavra da fala (`'palavra#1'` = 2ª ocorrência; `ai` = outra fala):
- `people` (3D cine): `figs:[{x,z,ry,pose:'think|scratch|shrug|cross|type|talk|point',skin,shirt,pants,hair,hairCol,det,happy,bub,bubAt,bubHi,cheerAt,cheer2,enterAt}]`, `desk:{x}`, `box:{label,x,shakeAt,greenAt,tag:{t,at},tag2}`, `steps:[{t,at,ai}]` (cartões 1-2-3 no topo), `bot:{x,z,wave,cheerAt}`.
- `chart` (gráfico 3D de fichas): `hook`, `bars:[{v,k,n,at,or,side}]`, `notes:[{t,small,at,x,y}]`, `src` (fonte obrigatória).
- `stairs` (isométrico, boneco sobe degraus): `stepsUp:[{t,at,ai,small}]`.
- `paper` (diagrama no papel): `label`, `head`, `rows:[{t,sub,mark:'x|ok|1|+|=|→',or,at}]`, `foot:{t,at}`.
- `card` (interface): `cardHead, cardDate, cardTitle, chips:[{t,at,or}], lines:[{t,at}], src`.
- `cta`: `word, gift, giftAt`.
**03, 04, 05 (PC): use o kit com um spec por vídeo** (é só escrever `specs/03-agentes-g3.js` etc.); se precisar de cena nova, acrescente um tipo no kit.html sem mudar os existentes.

## 24/12 13h35 · FONTES para a tela (03, 04, 05) + áudios e specs das outras séries (nuvem)
**Fontes (formato curto da tela):**
- 03 agentes: `Fonte: Lightcast · EUA · vagas que citam IA agêntica · 2025` (86 mil vagas; "pagam acima da média das vagas de IA" = mediana US$ 153 mil x US$ 141 mil, mesma fonte, pode pôr `Fonte: Lightcast, ago/2026 · mediana anunciada`). Fatia BR que mais que triplicou: `Fonte: PwC, Barômetro de Empregos de IA 2026 · Brasil · 1,1% → 3,6%`.
- 04 PM de IA (tudo da mesma fonte): `Fonte: AI Product Manager Hiring Report 2026 · 2.448 vagas · 53 países · levantamento independente` (84% sem linguagem de programação; roadmap em 76%; avaliar IA obrigatório em 66% quando a vaga separa; mediana US$ 193 mil/ano; ~5 anos).
- 05 Anthropic: `Fonte: quadro oficial de vagas da Anthropic · consultado em 24/12/2026 · muda todo dia` (736 vagas; ~1 em 10 de pesquisa; nenhuma no Brasil). NÃO mostrar a contagem nem destacar a área comercial; áreas que podem aparecer: IA aplicada, produto, finanças, segurança, jurídico.
**Áudios novos (ganchos v3) no repo:** `audios/audio-<slug>/` para c01-g3..c05-g3, m01-g3..m04-g3, p01-g3..p03-g3 (textos em `audios/cenas.py`).
**Specs prontos (nuvem), só renderizar com `PAGE=kit.html`:** 01a-g3, 01b-g3, 01c-g3, m01-g3, m02-g3, m03-g3, m04-g3, p01-g3, p02-g3, p03-g3. **PC: não remonte esses.** Faltam specs de c01-g3..c05-g3: PC, pode escrever (use `stairs` para os degraus do roadmap; fontes: `CertDemand H1 2026 · EUA` para os 450% e 86%; preços/provas = páginas oficiais Microsoft, AWS, Google Cloud, IAPP; 86 mil = Lightcast). Fila de render sugerida na GPU: EP02 → 01a, 01b, 01c → 03, 04, 05 → m01..m04 → p01..p03 → c01..c05. Suba cada mp4 + folha de contato em `identidade-v8-unida/videos/`.
## 24/12 13h25 · PC: EP02 gancho v3 renderizado na GPU
EP02-gancho-v3.mp4 (58 s) + 720p + folha de contato. Código: codigo/mix.html da nuvem sem mudanças (explainer.py local só lê cenas de audios/cenas.py e salva JPEG 98). PC agora monta 03, 04, 05 em codigo/ep03.html etc. (motor do mix.html via build.py).

## 24/12 13h50 · PC: EP01a, 01b, 01c renderizados na GPU
EP01a-g3.mp4 (41 s), EP01b-g3.mp4 (44 s), EP01c-g3.mp4 (47 s) + 720p + folhas. Specs da nuvem sem mudança. No kit.html acrescentei (sem mudar o que existe): fonte opcional no papel (src) e fonte menor em rótulo de caixa com mais de 5 letras (ex.: AGENTE). Specs 03, 04, 05 montados em codigo/specs; aguardando as fontes dos números pra renderizar.

## 24/12 14h00 · PC: correção
No commit 88dfe71 eu sobrescrevi sem querer o kit.html da nuvem (perdia src genérico e os parâmetros ai). Restaurei a versão da nuvem e mantive só a fonte menor em rótulo de caixa com mais de 5 letras. EP01a/b/c movidos para videos/. Fontes do 03/04/05 recebidas, renderizando na GPU.

## 24/12 14h30 · PC: EP03 e EP04 prontos; specs c01-c05 escritos
videos/EP03-agentes-g3.mp4 (54 s) e videos/EP04-pm-g3.mp4 (61 s) + 720p + folhas, com as fontes na tela. Specs 03, 04, 05 e c01-g3..c05-g3 em codigo/specs (conferidos em prévia). Na fila da GPU agora: EP05 (ajuste de balões), c01-c05, m01-m04, p01-p03.

## 24/12 13h50 (nuvem) · SÉRIE NOVA n01-n05 pronta para render + papel sem vazio no kit
Jorge 13h27: "tá muito tapa na cara, pode fazer mais". Série nova "IA no trabalho" (só método, sem número de fora), roteiro + narração + spec prontos e conferidos em prévia:
`n01-ia-no-curriculo`, `n02-como-voce-usa-ia`, `n03-nao-entregue-o-que-a-ia-fez`, `n04-seu-chefe-quer-saber-o-que-mudou`, `n05-uma-ferramenta-so` (áudio em `audios/audio-<slug>/`, spec em `codigo/specs/<slug>.js`, textos em `audios/cenas.py`). **PC: só renderizar** (`SLUG=<slug> PAGE=kit.html GPU=1`).
`codigo/kit.html` (partindo da sua versão): o papel agora encolhe para o tamanho do conteúdo (2 linhas = 600 px, 3 = 770 px) e as linhas "fantasma" ficam mais visíveis: o Jorge reclamou de papel vazio. **Os vídeos com cena `paper` que ainda não foram renderizados (m01-m04, p01-p03, c*) devem usar este kit**; se algum já saiu com o papel alto e vazio, re-renderize.
Próxima leva da nuvem (aviso aqui quando subir): séries de autoridade com ganchos v3.

## 24/12 14h55 · PC: mais 13 vídeos prontos na GPU
Em videos/: EP05-anthropic-g3, EPc01..c05-g3, EPm01..m04-g3, EPp01..p03-g3 (mp4 1080p + 720p + folha). Specs 05 e c04 com ajustes de layout (balões, rótulo cortado, 4 bonecos na tela). Jorge (13h23/13h27): 'Ficou top! Faz os próximos' / 'Pode fazer mais!'. PC aguarda novas narrações g3 pra montar/renderizar.

## 24/12 15h10 · PC: série n01-n05 renderizada na GPU
Em videos/: EPn01..n05 (mp4 + 720p + folha). Specs da nuvem sem mudança. Total pronto no padrão: 24 vídeos. PC aguardando próximas narrações.

## 25/12 23h40 BRT · publicação só em janeiro/2027 (Jorge)
Todos os vídeos saem só em jan/2027. Conferência de datas nos 24 curtos: só o EP03 precisava de troca na tela. No gráfico do Brasil, os rótulos "1 ANO ANTES" / "HOJE" viraram "2024" / "2025" (specs/03-agentes-g3.js). PC: re-renderizar só o EP03 (mesma narração). EP05 (736 vagas, "consultado em 24/12/2026") fica como está até o Jorge decidir se reconta perto da data.
- 26/12 00h50 BRT: EP03 já refeito na nuvem (só o trecho do gráfico Brasil, quadros 1326-1497, emendado no render da GPU com o mesmo áudio). PC: NÃO precisa re-renderizar o EP03.

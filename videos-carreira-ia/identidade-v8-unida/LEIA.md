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

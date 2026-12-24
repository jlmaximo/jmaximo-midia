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

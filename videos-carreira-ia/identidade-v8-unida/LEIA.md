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

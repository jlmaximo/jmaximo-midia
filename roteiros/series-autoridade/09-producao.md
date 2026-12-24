# Produção das séries no motor de blocos (24/12/2026)

Todos os episódios das 6 séries e os 4 de certificação já estão montados no motor 3D do PC, na identidade do primeiro vídeo (cidade de blocos, bonequinho, etiquetas amarelas, visual com céu e sombras). As prévias usam **voz provisória do Windows** só pra revisão. A voz final é a do ElevenLabs.

## Slugs (nome de cada episódio no motor)

| Série | Slugs | CTA |
|---|---|---|
| Certificações | c01-engenheiro-de-ia, c02-forward-deployed-engineer, c03-sem-codigo, c04-governanca-de-ia | CERTIFICAÇÃO |
| 1 · IA no seu cargo | s1-01-rh, s1-02-vendas, s1-03-financeiro, s1-04-marketing, s1-05-juridico, s1-06-operacoes | CARGO |
| 2 · Mitos | s2-01-roubar-emprego, s2-02-precisa-programar, s2-03-so-prompt, s2-04-trapaca, s2-05-ja-e-tarde | MITO |
| 3 · Pessoa de IA do time | s3-01-vaga-invisivel, s3-02-usar-e-provar, s3-03-ensinar, s3-04-padronizar, s3-05-liderar | TIME |
| 4 · Agentes | s4-01-o-que-e, s4-02-o-que-delegar, s4-03-chefe-de-agente, s4-04-o-risco, s4-05-profissoes | AGENTE |
| 5 · Currículo, LinkedIn, entrevista | s5-01-curriculo, s5-02-linkedin, s5-03-entrevista, s5-04-treino, s5-05-cargos | VAGA |
| 6 · Erros | s6-01-dado-sigiloso, s6-02-entregar-sem-revisar, s6-03-parar-de-pensar, s6-04-esconder-que-usou, s6-05-toda-ferramenta-nova | ERRO |

O texto narrado de cada episódio está em `ferramenta-anim/cenas.py` (e nos arquivos `cenas_cargo.py`, `cenas_mitos.py`, `cenas_erros.py`, `cenas_gen.py` que ele importa). É o mesmo texto destes roteiros, com pequenos ajustes pra caber na narração.

## Pra trocar pela voz final

1. **Nuvem:** `python narrar_elevenlabs.py <slug> audio-<slug>` (gera `00.wav`… e `palavras.json`), pra cada slug.
2. **PC:** copiar as pastas `audio-<slug>` pra `serie-carreiras-ia/` e renderizar:
   `python motion.py <slug> videos/<slug>.mp4 ../audio-<slug>` (com `GPU=1`).
   Cerca de 2 a 3 minutos por vídeo.

## Ferramentas novas no motor

- `motion/roadmap.js`: tipos de cena reutilizáveis (gancho com número, torres de nuvem, escada de degraus, torre que tomba, preço, áreas, prédio do departamento, esteira, placa de pare, outdoor com carimbo, check com lâmpada, prancheta).
- `ferramenta-anim/serie_*.py`: geram os episódios de cada série a partir de uma lista de falas e etiquetas. Pra um episódio novo, basta acrescentar na lista e rodar o script.
- `ferramenta-anim/narrar_temp_windows.py`: voz provisória do Windows, pra prévia.
- `ferramenta-anim/checar_at.py`: confere se as palavras que disparam animação existem nas falas.

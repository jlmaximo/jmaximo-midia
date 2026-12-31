---
name: publicar-nas-redes
description: Agenda e publica vídeos curtos e posts no Instagram, YouTube, TikTok e LinkedIn pelas APIs oficiais, sem ferramenta paga, com checagem do post e aprovação humana antes de sair. Use quando alguém pedir para agendar, publicar ou puxar métricas de posts.
---

# Publicar nas redes (agente publicador)

Agente que substitui um agendador pago (tipo Metricool). Roda de graça no GitHub Actions:
a cada 15 minutos publica o que já está na hora e todo dia puxa as métricas.

> Estado: código pronto e testado em simulação. **Nenhum post real saiu ainda.**
> Atualize esta linha depois do primeiro post real em cada rede.

## Regra principal

Nada é publicado sem aprovação humana. O post só sai com `"aprovado": true`, e quem coloca
esse valor é o dono da conta, nunca o agente sozinho. Ao preparar um post, deixe `false`,
mostre o post para a pessoa e só mude depois do "pode".

## Como pedir um post

1. Hospede o vídeo num link público direto (ex.: raw do GitHub).
2. Crie `agente-publicador/fila/AAAA-MM-DD-HHMM-<slug>.json`:

```json
{
  "aprovado": false,
  "horario": "2027-01-05T18:00",
  "midia": "https://.../video.mp4",
  "redes": {
    "instagram": {"legenda": "..."},
    "youtube": {"titulo": "... #shorts", "descricao": "...", "tags": ["..."]},
    "tiktok": {"legenda": "..."},
    "linkedin": {"texto": "...", "link": "https://..."}
  }
}
```

   `horario` é no fuso de São Paulo. Só inclua as redes onde o post vai sair.
   Para outra conta na mesma rede, adicione `"conta": "outra"` (segredos com sufixo `_OUTRA`).
3. Confira com `python publicar.py --simular --agora <horario>` antes de pedir a aprovação.
   O agente barra sozinho o que as redes recusam:
   - legenda do Instagram acima de 2.000 caracteres (o limite real é 2.200);
   - `<` ou `>` no título ou na descrição do YouTube;
   - título do YouTube faltando ou acima de 100 caracteres;
   - legenda do TikTok acima de 2.200, texto do LinkedIn acima de 3.000.
4. Mostre o post para a pessoa. Com o ok dela, mude para `"aprovado": true` e faça o push.

## O que cada rede permite (APIs oficiais, conferido em 31/12/2026)

| Rede | Como sai | Observação |
|---|---|---|
| Instagram | Direto pela Graph API: Reel, imagem, carrossel | 100 posts por dia. Conta profissional ligada a uma Página. Token de 60 dias. |
| YouTube | Direto pela YouTube Data API, público | Desde 02/11/2026 projeto sem auditoria não fica mais preso em privado. O app OAuth precisa estar "Em produção", senão o token expira em 7 dias. |
| LinkedIn | Direto pela API Posts (Share on LinkedIn) | Token de 60 dias. |
| TikTok | Pela API oficial do Buffer (grátis: 3 conexões, fila de 10 por conexão) | O TikTok não aprova app de uso pessoal. Sem auditoria tudo sai privado e a conta precisa estar privada. O agente só manda pro Buffer o que sai em até 48h. |

## Depois de publicar

- `estado/publicados.json` guarda o id de cada post por rede. Se uma rede falhar, o agente
  tenta até 3 vezes e o erro fica registrado ali.
- `metricas/AAAA-MM-DD.json` traz views, alcance, curtidas, salvamentos e tempo assistido.
  Ao analisar, separe sempre o que foi impulsionado (pago) do orgânico.

## Configuração

Os passos para gerar as chaves de cada rede estão no `README.md`. As chaves ficam só nos
Secrets do GitHub Actions, nunca no código nem na fila.

## Cuidados

- Repositório público deixa a fila visível antes de sair. Para conta anônima ou conteúdo
  sigiloso, use um repositório privado por conta (cron de 30 min, para caber nos 2.000 min grátis).
- Não automatize postagem por navegador (robô clicando no site): vai contra as regras das redes
  e pode derrubar a conta.

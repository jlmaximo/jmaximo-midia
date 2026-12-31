# Agente publicador do maximo.ia

Substituto gratuito do Metricool: agenda, publica e puxa números de Instagram, YouTube, TikTok e LinkedIn
usando só as APIs oficiais das redes e o GitHub Actions (grátis).

## Como funciona

1. Cada post é um arquivo em `fila/` (veja o exemplo). Ele diz o horário, o link do vídeo e o texto de cada rede.
2. O post só sai se tiver `"aprovado": true`. Quem aprova é o Jorge.
3. A cada 15 minutos o GitHub roda `publicar.py`, que publica o que já passou do horário e anota em `estado/publicados.json`.
4. Todo dia às 7h roda `metricas.py`, que salva os números em `metricas/AAAA-MM-DD.json`.
5. Antes de publicar, o agente confere os erros que já derrubaram posts no Metricool
   (legenda de IG acima de 2.000 caracteres, `<` ou `>` no YouTube, título faltando).

## O que cada rede deixa fazer de graça

| Rede | O que o agente faz | Limite |
|---|---|---|
| Instagram | Publica Reel, imagem e carrossel de verdade | 100 posts por dia pela API |
| YouTube | Publica o Short, público e no horário, direto pela nossa API | 100 vídeos por dia. Desde 02/11/2026 o Google não trava mais em privado os projetos sem auditoria. |
| TikTok | Publica o vídeo, público e no horário | O TikTok não aprova app de uso pessoal, então passa pela API oficial do Buffer (plano grátis: 3 canais, fila de 10 por canal, sem limite por mês). O agente só manda pro Buffer o que sai nas próximas 48h, então a fila nunca enche com até 3 posts por dia. |
| LinkedIn | Publica texto (com link) no seu perfil | Grátis pelo produto "Share on LinkedIn". Continua valendo a revisão de conflito com a Salesforce. |

## Configuração (uma vez por rede)

As chaves vão em **Settings → Secrets and variables → Actions** do repositório, nunca no código.

### Instagram (`IG_TOKEN`, `IG_USER_ID`)
1. A conta @jmaximo_ia precisa ser profissional (criador ou empresa) e ligada a uma Página do Facebook.
2. Em developers.facebook.com crie um app do tipo "Empresa" e adicione o produto Instagram.
3. Como você é dono do app e da conta, não precisa de análise da Meta (modo desenvolvimento basta).
4. Gere um token com `instagram_basic`, `instagram_content_publish`, `instagram_manage_insights`, `pages_show_list`
   e troque pelo token de longa duração (60 dias). Renovar a cada ~50 dias.

### YouTube (`YT_CLIENT_ID`, `YT_CLIENT_SECRET`, `YT_REFRESH_TOKEN`)
1. Em console.cloud.google.com crie um projeto e ative "YouTube Data API v3" e "YouTube Analytics API".
2. Tela de consentimento OAuth: tipo externo e status **Em produção** (em modo Teste o refresh token expira em 7 dias e o automático quebra). Sem verificação do Google aparece um aviso de "app não verificado" só na hora de autorizar; é normal para uso próprio.
3. Crie credencial OAuth "App para computador" e gere o refresh token com os escopos
   `youtube.upload`, `youtube.readonly`, `yt-analytics.readonly`.
4. Não precisa de auditoria: desde 02/11/2026 o vídeo sai público (YouTube API revision history).

### TikTok (`TT_CLIENT_KEY`, `TT_CLIENT_SECRET`, `TT_REFRESH_TOKEN`)
1. Em developers.tiktok.com crie um app, adicione "Content Posting API" (escopo `video.upload`) e "Login Kit"
   com `video.list` para as métricas.
2. Autorize a sua própria conta e guarde o refresh token (vale 365 dias).

### Buffer, ponte só do TikTok (`BUFFER_API_KEY`, `BUFFER_ORG_ID`, `BUFFER_CANAL_TIKTOK`)
1. Crie conta grátis em buffer.com e conecte o TikTok.
2. Em publish.buffer.com/settings/api crie uma API key com `posts:write`, `assets:write` e `assets:read`.
3. Os ids da organização e dos canais saem de `account { organizations { id } }` e `channels(input:{organizationId})`.

### LinkedIn (`LI_TOKEN`, `LI_PERSON_ID`)
1. Em linkedin.com/developers crie um app e adicione "Share on LinkedIn" e "Sign In with LinkedIn using OpenID Connect".
2. Gere o token com `w_member_social openid profile` (vale 60 dias). O `LI_PERSON_ID` é o campo `sub` de `/v2/userinfo`.

## Rodar na mão

```bash
pip install requests
python publicar.py --simular                 # mostra o que faria
python publicar.py --agora 2027-01-05T18:10  # testa como se fosse esse horário
python metricas.py
```

Rede sem chave configurada fica em simulação: nada é enviado para ela.

## Mais de um canal

- O jeito recomendado é **um repositório por canal**, cada um com os próprios segredos.
  Em repositório privado o GitHub dá 2.000 minutos grátis por mês: troque o cron para `*/30 * * * *`.
- Também dá pra rodar várias contas no mesmo repositório: ponha `"conta": "outra"` no post e crie
  os segredos com sufixo (`IG_TOKEN_OUTRA`, `BUFFER_API_KEY_OUTRA`...).

#!/usr/bin/env python3
"""Agente publicador do maximo.ia (substituto gratuito do Metricool).

Lê os posts da pasta fila/ (um .json por post), e publica nas redes os que:
  - estão com "aprovado": true (só o Jorge aprova),
  - já passaram do horário marcado (fuso de São Paulo),
  - ainda não saíram naquela rede (controle em estado/publicados.json).

Redes:
  instagram  -> Reels / imagem / carrossel pela API oficial (Graph API). Publica de verdade.
  youtube    -> Shorts. Até a auditoria do Google sair (grátis), vai pelo Buffer e sai público.
                Com YT_AUDITADO=1 passa a ir direto pela nossa API (YouTube Data API).
  tiktok     -> O TikTok não aprova app de uso pessoal, então vai pela API oficial do Buffer
                (plano grátis), agendado no horário certo e publicado sozinho. Sem Buffer
                configurado, cai no modo rascunho na caixa de entrada do app.
  linkedin   -> Post com texto (e link) no perfil pessoal pela API "Share on LinkedIn".

Sem as credenciais de uma rede, aquela rede fica em modo simulação (só registra o que faria).
Uso:  python publicar.py            # publica o que estiver na hora
      python publicar.py --simular  # mostra o que faria, sem chamar nenhuma rede
"""
import argparse
import datetime as dt
import json
import os
import pathlib
import sys
import time
from zoneinfo import ZoneInfo

import requests

AQUI = pathlib.Path(__file__).resolve().parent
FILA = AQUI / "fila"
ESTADO = AQUI / "estado" / "publicados.json"
FUSO = ZoneInfo("America/Sao_Paulo")
# Login do Instagram pelo Facebook usa graph.facebook.com; "Instagram Login" usa graph.instagram.com
GRAPH = os.environ.get("IG_GRAPH", "https://graph.facebook.com/v21.0")

# Limites conhecidos (os mesmos de ferramentas/validar_post.py)
LIMITES = {
    "instagram": 2000,      # IG aceita 2.200; usamos 2.000 de folga
    "youtube_titulo": 100,
    "youtube_descricao": 5000,
    "tiktok_titulo": 2200,
    "linkedin": 3000,
}


def log(*a):
    print(dt.datetime.now(FUSO).strftime("%d/%m %H:%M:%S"), *a, flush=True)


def carregar_estado():
    if ESTADO.exists():
        return json.loads(ESTADO.read_text(encoding="utf-8"))
    return {}


def salvar_estado(estado):
    ESTADO.parent.mkdir(parents=True, exist_ok=True)
    ESTADO.write_text(json.dumps(estado, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def validar(post):
    """Erros que fariam a rede recusar o post (aprendidos com o Metricool)."""
    erros = []
    redes = post.get("redes", {})
    ig = redes.get("instagram")
    if ig and len(ig.get("legenda", "")) > LIMITES["instagram"]:
        erros.append(f"instagram: legenda com {len(ig['legenda'])} caracteres (máx {LIMITES['instagram']})")
    yt = redes.get("youtube")
    if yt:
        if not yt.get("titulo"):
            erros.append("youtube: falta titulo")
        elif len(yt["titulo"]) > LIMITES["youtube_titulo"]:
            erros.append("youtube: titulo passa de 100 caracteres")
        texto = yt.get("titulo", "") + yt.get("descricao", "")
        if "<" in texto or ">" in texto:
            erros.append("youtube: tem < ou > (o YouTube recusa; use →)")
    tt = redes.get("tiktok")
    if tt and len(tt.get("legenda", "")) > LIMITES["tiktok_titulo"]:
        erros.append("tiktok: legenda passa de 2.200 caracteres")
    li = redes.get("linkedin")
    if li and len(li.get("texto", "")) > LIMITES["linkedin"]:
        erros.append("linkedin: texto passa de 3.000 caracteres")
    if not post.get("midia") and set(redes) - {"linkedin"}:
        erros.append("falta midia (URL pública do vídeo ou lista de imagens)")
    return erros


# ---------------------------------------------------------------- Instagram
def instagram(post, cfg):
    token, conta = cfg["IG_TOKEN"], cfg["IG_USER_ID"]
    dados = post["redes"]["instagram"]
    midia = post["midia"]
    legenda = dados.get("legenda", "")

    def criar(params):
        r = requests.post(f"{GRAPH}/{conta}/media", data={**params, "access_token": token}, timeout=60)
        r.raise_for_status()
        return r.json()["id"]

    def esperar(container):
        for _ in range(60):  # até ~10 min processando o vídeo
            r = requests.get(f"{GRAPH}/{container}", params={"fields": "status_code,status", "access_token": token}, timeout=30)
            r.raise_for_status()
            st = r.json()
            if st.get("status_code") == "FINISHED":
                return
            if st.get("status_code") in ("ERROR", "EXPIRED"):
                raise RuntimeError(f"instagram recusou a mídia: {st}")
            time.sleep(10)
        raise TimeoutError("instagram demorou demais processando o vídeo")

    if isinstance(midia, list):  # carrossel de imagens/vídeos
        filhos = []
        for url in midia:
            chave = "video_url" if url.lower().endswith(".mp4") else "image_url"
            extra = {"media_type": "VIDEO"} if chave == "video_url" else {}
            c = criar({chave: url, "is_carousel_item": "true", **extra})
            esperar(c)
            filhos.append(c)
        container = criar({"media_type": "CAROUSEL", "children": ",".join(filhos), "caption": legenda})
    elif midia.lower().endswith(".mp4"):
        params = {"media_type": "REELS", "video_url": midia, "caption": legenda, "share_to_feed": "true"}
        if dados.get("capa_url"):
            params["cover_url"] = dados["capa_url"]
        container = criar(params)
    else:
        container = criar({"image_url": midia, "caption": legenda})

    esperar(container)
    r = requests.post(f"{GRAPH}/{conta}/media_publish", data={"creation_id": container, "access_token": token}, timeout=60)
    r.raise_for_status()
    return {"id": r.json()["id"]}


# ---------------------------------------------------------------- YouTube
def google_token(cfg):
    r = requests.post("https://oauth2.googleapis.com/token", data={
        "client_id": cfg["YT_CLIENT_ID"],
        "client_secret": cfg["YT_CLIENT_SECRET"],
        "refresh_token": cfg["YT_REFRESH_TOKEN"],
        "grant_type": "refresh_token",
    }, timeout=30)
    r.raise_for_status()
    return r.json()["access_token"]


def baixar(url):
    r = requests.get(url, timeout=300)
    r.raise_for_status()
    return r.content


def youtube(post, cfg):
    dados = post["redes"]["youtube"]
    video = baixar(post["midia"])
    token = google_token(cfg)
    meta = {
        "snippet": {
            "title": dados["titulo"],
            "description": dados.get("descricao", ""),
            "tags": dados.get("tags", []),
            "categoryId": dados.get("categoria", "27"),  # 27 = Educação
            "defaultLanguage": "pt-BR",
        },
        "status": {
            # Projeto sem auditoria: o YouTube força privado de qualquer jeito.
            "privacyStatus": cfg.get("YT_PRIVACIDADE", "public"),
            "selfDeclaredMadeForKids": False,
            "containsSyntheticMedia": bool(dados.get("conteudo_sintetico", True)),  # voz clonada
        },
    }
    ini = requests.post(
        "https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status",
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json; charset=UTF-8",
                 "X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(len(video))},
        data=json.dumps(meta), timeout=60)
    ini.raise_for_status()
    up = requests.put(ini.headers["Location"], data=video, headers={"Content-Type": "video/mp4"}, timeout=600)
    up.raise_for_status()
    res = up.json()
    return {"id": res["id"], "privacidade": res.get("status", {}).get("privacyStatus")}


# ---------------------------------------------------------------- TikTok
def tiktok_token(cfg):
    r = requests.post("https://open.tiktokapis.com/v2/oauth/token/", data={
        "client_key": cfg["TT_CLIENT_KEY"],
        "client_secret": cfg["TT_CLIENT_SECRET"],
        "grant_type": "refresh_token",
        "refresh_token": cfg["TT_REFRESH_TOKEN"],
    }, headers={"Content-Type": "application/x-www-form-urlencoded"}, timeout=30)
    r.raise_for_status()
    j = r.json()
    if "access_token" not in j:
        raise RuntimeError(f"tiktok token: {j}")
    # O TikTok troca o refresh token de tempos em tempos; avisamos para atualizar o segredo.
    if j.get("refresh_token") and j["refresh_token"] != cfg["TT_REFRESH_TOKEN"]:
        log("tiktok: refresh token novo emitido; atualize o segredo TT_REFRESH_TOKEN (ver README)")
    return j["access_token"]


def tiktok(post, cfg):
    video = baixar(post["midia"])
    token = tiktok_token(cfg)
    h = {"Authorization": f"Bearer {token}", "Content-Type": "application/json; charset=UTF-8"}
    tam = len(video)
    ini = requests.post("https://open.tiktokapis.com/v2/post/publish/inbox/video/init/", headers=h, json={
        "source_info": {"source": "FILE_UPLOAD", "video_size": tam, "chunk_size": tam, "total_chunk_count": 1},
    }, timeout=60)
    ini.raise_for_status()
    d = ini.json()["data"]
    up = requests.put(d["upload_url"], data=video, headers={
        "Content-Type": "video/mp4", "Content-Range": f"bytes 0-{tam - 1}/{tam}"}, timeout=600)
    up.raise_for_status()
    # A legenda não vai pela API de rascunho: fica no estado para o Jorge colar no app.
    return {"publish_id": d["publish_id"], "rascunho": True,
            "legenda_para_colar": post["redes"]["tiktok"].get("legenda", "")}


# ---------------------------------------------------------------- LinkedIn
def linkedin(post, cfg):
    dados = post["redes"]["linkedin"]
    corpo = {
        "author": f"urn:li:person:{cfg['LI_PERSON_ID']}",
        "commentary": dados["texto"],
        "visibility": "PUBLIC",
        "distribution": {"feedDistribution": "MAIN_FEED", "targetEntities": [], "thirdPartyDistributionChannels": []},
        "lifecycleState": "PUBLISHED",
        "isReshareDisabledByAuthor": False,
    }
    if dados.get("link"):
        corpo["content"] = {"article": {"source": dados["link"], "title": dados.get("titulo_link", dados["link"])}}
    r = requests.post("https://api.linkedin.com/rest/posts", json=corpo, headers={
        "Authorization": f"Bearer {cfg['LI_TOKEN']}", "LinkedIn-Version": cfg.get("LI_VERSAO", "202511"),
        "X-Restli-Protocol-Version": "2.0.0", "Content-Type": "application/json"}, timeout=60)
    r.raise_for_status()
    return {"id": r.headers.get("x-restli-id")}


# ---------------------------------------------------------------- Ponte Buffer (TikTok e YouTube)
# O TikTok não aprova app de uso pessoal e o YouTube trava em privado até a auditoria.
# Enquanto isso, essas redes passam pela API oficial do Buffer (plano grátis: 3 canais,
# fila de 10 posts por canal, sem limite por mês). O agente só manda para o Buffer o que
# vai sair nas próximas BUFFER_JANELA_H horas, para a fila nunca passar de 10.
BUFFER_API = "https://api.buffer.com"
BUFFER_UP = "https://uploads.buffer.com/uploads/url"


def via_buffer(rede, cfg):
    if rede == "youtube" and cfg.get("YT_AUDITADO") == "1":
        return False  # auditoria aprovada: YouTube direto pela nossa API
    return bool(cfg.get("BUFFER_API_KEY") and cfg.get(f"BUFFER_CANAL_{rede.upper()}"))


def buffer_gql(cfg, query, variables=None):
    r = requests.post(BUFFER_API, json={"query": query, "variables": variables or {}},
                      headers={"Authorization": f"Bearer {cfg['BUFFER_API_KEY']}"}, timeout=60)
    r.raise_for_status()
    j = r.json()
    if j.get("errors"):
        raise RuntimeError(f"buffer: {j['errors']}")
    return j["data"]


def buffer_video(post, cfg):
    """Sobe o vídeo no Buffer a partir do link público e devolve o id do asset (reaproveita entre redes)."""
    if post.get("_buffer_asset"):
        return post["_buffer_asset"]
    nome = post["midia"].rsplit("/", 1)[-1] or "video.mp4"
    r = requests.post(BUFFER_UP, json={"url": post["midia"], "metadata": {
        "filename": nome, "organizationId": cfg["BUFFER_ORG_ID"]}},
        headers={"Authorization": f"Bearer {cfg['BUFFER_API_KEY']}", "Prefer": "wait=60"}, timeout=120)
    r.raise_for_status()
    asset = r.json()
    espera = 5
    while asset.get("status") == "processing":
        time.sleep(espera)
        espera = min(espera * 2, 60)
        d = buffer_gql(cfg, "query($ids:[String!]!){assets(input:{ids:$ids}){edges{node{id status}}}}",
                       {"ids": [asset["id"]]})
        asset = d["assets"]["edges"][0]["node"]
    if asset.get("status") != "ready":
        raise RuntimeError(f"buffer não aceitou o vídeo: {asset}")
    post["_buffer_asset"] = asset["id"]
    return asset["id"]


def buffer(rede, post, cfg):
    dados = post["redes"][rede]
    asset = buffer_video(post, cfg)
    entrada = {
        "channelId": cfg[f"BUFFER_CANAL_{rede.upper()}"],
        "schedulingType": "automatic",
        "mode": "customScheduled",
        "dueAt": horario(post).astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z"),
        "assets": [{"video": {"id": asset}}],
    }
    if rede == "youtube":
        entrada["text"] = dados.get("descricao", "")
        entrada["metadata"] = {"youtube": {
            "title": dados["titulo"], "categoryId": dados.get("categoria", "27"),
            "type": "short", "privacy": "public", "madeForKids": False,
            "isAiGenerated": bool(dados.get("conteudo_sintetico", True))}}
    else:
        entrada["text"] = dados.get("legenda", "")
    q = """mutation($input: CreatePostInput!){ createPost(input:$input){
             ... on PostActionSuccess { post { id dueAt } }
             ... on MutationError { message } } }"""
    res = buffer_gql(cfg, q, {"input": entrada})["createPost"]
    if "post" not in res:
        raise RuntimeError(f"buffer recusou: {res.get('message')}")
    return {"via": "buffer", "buffer_post": res["post"]["id"], "sai_em": res["post"]["dueAt"]}


REDES = {
    "instagram": (instagram, ["IG_TOKEN", "IG_USER_ID"]),
    "youtube": (youtube, ["YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN"]),
    "tiktok": (tiktok, ["TT_CLIENT_KEY", "TT_CLIENT_SECRET", "TT_REFRESH_TOKEN"]),
    "linkedin": (linkedin, ["LI_TOKEN", "LI_PERSON_ID"]),
}


def config_da_conta(base, conta):
    """Mais de uma conta por rede: "conta": "outra" no post usa os segredos com
    sufixo _OUTRA (ex.: IG_TOKEN_OUTRA). Sem "conta", usa os segredos normais."""
    if not conta:
        return base
    suf = "_" + conta.upper()
    return {**base, **{k[: -len(suf)]: v for k, v in base.items() if k.endswith(suf)}}


def horario(post):
    h = dt.datetime.fromisoformat(post["horario"])
    return h if h.tzinfo else h.replace(tzinfo=FUSO)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--simular", action="store_true", help="não chama nenhuma rede")
    ap.add_argument("--agora", help="finge que agora é este horário (teste), ex 2027-01-05T18:00")
    args = ap.parse_args()

    agora = dt.datetime.fromisoformat(args.agora).replace(tzinfo=FUSO) if args.agora else dt.datetime.now(FUSO)
    base = dict(os.environ)
    estado = carregar_estado()
    falhas = 0

    for arq in sorted(FILA.glob("*.json")):
        post = json.loads(arq.read_text(encoding="utf-8"))
        nome = arq.stem
        if not post.get("aprovado"):
            continue
        cfg = config_da_conta(base, post.get("conta"))
        erros = validar(post)
        if erros:
            log(f"[{nome}] NÃO publicado, corrigir:", "; ".join(erros))
            falhas += 1
            continue
        feito = estado.setdefault(nome, {})
        for rede in post.get("redes", {}):
            if rede in feito and feito[rede].get("ok"):
                continue
            func, chaves = REDES[rede]
            if via_buffer(rede, cfg):
                janela = float(cfg.get("BUFFER_JANELA_H", "48"))
                if (horario(post) - agora).total_seconds() > janela * 3600:
                    continue  # ainda longe; não ocupa a fila do Buffer
                func, chaves = (lambda p, c, r=rede: buffer(r, p, c)), ["BUFFER_API_KEY", "BUFFER_ORG_ID"]
            elif horario(post) > agora:
                continue
            if args.simular or not all(cfg.get(k) for k in chaves):
                log(f"[{nome}] {rede}: SIMULADO (sem credencial ou --simular)")
                continue
            tentativas = feito.get(rede, {}).get("tentativas", 0)
            if tentativas >= 3:
                continue  # não fica martelando a rede; aparece no relatório
            try:
                res = func(post, cfg)
                feito[rede] = {"ok": True, "quando": dt.datetime.now(FUSO).isoformat(timespec="minutes"), **res}
                log(f"[{nome}] {rede}: OK {res}")
            except Exception as e:  # noqa: BLE001
                msg = str(e)
                if isinstance(e, requests.HTTPError) and e.response is not None:
                    msg += " | " + e.response.text[:500]
                feito[rede] = {"ok": False, "tentativas": tentativas + 1, "erro": msg}
                log(f"[{nome}] {rede}: ERRO {msg}")
                falhas += 1
            salvar_estado(estado)

    salvar_estado(estado)
    sys.exit(1 if falhas else 0)


if __name__ == "__main__":
    main()

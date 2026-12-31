#!/usr/bin/env python3
"""Puxa os números dos posts (o painel de análise que o Metricool dava), de graça.

Gera metricas/AAAA-MM-DD.json com, por rede, os posts mais recentes e seus números:
  instagram -> views (plays), alcance, curtidas, comentários, salvamentos, compartilhamentos
  youtube   -> views, curtidas, comentários (+ tempo médio assistido pela YouTube Analytics API)
  tiktok    -> views, curtidas, comentários, compartilhamentos (scope video.list)
Rede sem credencial é pulada.
"""
import datetime as dt
import json
import os
import pathlib

import requests

from publicar import FUSO, GRAPH, google_token, tiktok_token, log

AQUI = pathlib.Path(__file__).resolve().parent


def instagram(cfg):
    tok, conta = cfg["IG_TOKEN"], cfg["IG_USER_ID"]
    r = requests.get(f"{GRAPH}/{conta}/media", params={
        "fields": "id,caption,media_type,media_product_type,timestamp,permalink,like_count,comments_count",
        "limit": 30, "access_token": tok}, timeout=60)
    r.raise_for_status()
    saida = []
    for m in r.json().get("data", []):
        metr = "views,reach,saved,shares,total_interactions"
        try:
            i = requests.get(f"{GRAPH}/{m['id']}/insights", params={"metric": metr, "access_token": tok}, timeout=60)
            i.raise_for_status()
            m["insights"] = {x["name"]: x["values"][0]["value"] for x in i.json().get("data", [])}
        except requests.HTTPError as e:
            m["insights_erro"] = e.response.text[:200]
        m["caption"] = (m.get("caption") or "")[:80]
        saida.append(m)
    return saida


def youtube(cfg):
    tok = google_token(cfg)
    h = {"Authorization": f"Bearer {tok}"}
    canal = requests.get("https://www.googleapis.com/youtube/v3/channels",
                         params={"part": "contentDetails,statistics", "mine": "true"}, headers=h, timeout=60).json()
    up = canal["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
    itens = requests.get("https://www.googleapis.com/youtube/v3/playlistItems",
                         params={"part": "contentDetails", "playlistId": up, "maxResults": 30}, headers=h, timeout=60).json()
    ids = ",".join(i["contentDetails"]["videoId"] for i in itens.get("items", []))
    vids = requests.get("https://www.googleapis.com/youtube/v3/videos",
                        params={"part": "snippet,statistics,status", "id": ids}, headers=h, timeout=60).json()
    saida = [{"id": v["id"], "titulo": v["snippet"]["title"], "publicado": v["snippet"]["publishedAt"],
              "privacidade": v["status"]["privacyStatus"], **v["statistics"]} for v in vids.get("items", [])]
    # Tempo médio assistido por vídeo (últimos 28 dias)
    hoje = dt.date.today()
    try:
        a = requests.get("https://youtubeanalytics.googleapis.com/v2/reports", headers=h, params={
            "ids": "channel==MINE", "startDate": str(hoje - dt.timedelta(days=28)), "endDate": str(hoje),
            "metrics": "views,averageViewDuration,averageViewPercentage", "dimensions": "video",
            "sort": "-views", "maxResults": 30}, timeout=60)
        a.raise_for_status()
        ret = {row[0]: {"seg_medios": row[2], "pct_assistido": row[3]} for row in a.json().get("rows", [])}
        for v in saida:
            v.update(ret.get(v["id"], {}))
    except requests.HTTPError as e:
        log("youtube analytics:", e.response.text[:200])
    return {"canal": canal["items"][0]["statistics"], "videos": saida}


def tiktok(cfg):
    tok = tiktok_token(cfg)
    r = requests.post("https://open.tiktokapis.com/v2/video/list/",
                      params={"fields": "id,title,create_time,share_url,view_count,like_count,comment_count,share_count"},
                      headers={"Authorization": f"Bearer {tok}", "Content-Type": "application/json"},
                      json={"max_count": 20}, timeout=60)
    r.raise_for_status()
    return r.json().get("data", {}).get("videos", [])


def main():
    cfg = dict(os.environ)
    out = {"gerado": dt.datetime.now(FUSO).isoformat(timespec="minutes")}
    for nome, func, chaves in [("instagram", instagram, ["IG_TOKEN", "IG_USER_ID"]),
                               ("youtube", youtube, ["YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN"]),
                               ("tiktok", tiktok, ["TT_CLIENT_KEY", "TT_CLIENT_SECRET", "TT_REFRESH_TOKEN"])]:
        if not all(cfg.get(k) for k in chaves):
            log(f"{nome}: sem credencial, pulando")
            continue
        try:
            out[nome] = func(cfg)
            log(f"{nome}: ok")
        except Exception as e:  # noqa: BLE001
            out[nome + "_erro"] = str(e)[:300]
            log(f"{nome}: ERRO {e}")
    pasta = AQUI / "metricas"
    pasta.mkdir(exist_ok=True)
    arq = pasta / f"{dt.date.today()}.json"
    arq.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    log("salvo em", arq)


if __name__ == "__main__":
    main()

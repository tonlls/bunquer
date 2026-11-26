"""Descarrega tots els episodis d'El Búnquer de l'API de 3Cat i els desa a episodes.json."""
import json
import re
import urllib.request

API = "https://api.3cat.cat/audios?_format=json&programaradio_id=1909&items_pagina=100&ordre=-data_publicacio&pagina={}"
MP3_BASE = "https://audios.3catvideos.cat/multimedia/"


def as_list(x):
    if x is None:
        return []
    return x if isinstance(x, list) else [x]


def season_of(y, m):
    # Temporades de setembre a juliol; la 1a comença el setembre de 2020
    start = y if m >= 8 else y - 1
    return start - 2019


def main():
    out, page = [], 1
    while True:
        with urllib.request.urlopen(API.format(page), timeout=30) as r:
            data = json.load(r)["resposta"]
        for it in as_list(data["items"]["item"]):
            audios = as_list(it.get("audios", {}).get("audio"))
            if not audios:
                continue
            d, mth, y = re.match(r"(\d+)/(\d+)/(\d+)", it["data_publicacio"]).groups()
            imgs = as_list((it.get("imatges") or {}).get("imatge"))
            out.append({
                "id": it["id"],
                "t": it.get("titol") or it.get("permatitle"),
                "d": f"{y}-{mth}-{d}",
                "s": season_of(int(y), int(mth)),
                "dur": it.get("durada", ""),
                "desc": it.get("entradeta") or "",
                "mp3": MP3_BASE + audios[0]["text"],
                "img": imgs[0]["text"] if imgs else "",
            })
        pag = data["paginacio"]
        if page >= pag["total_pagines"]:
            break
        page += 1
    with open("episodes.json", "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, separators=(",", ":"))
    print(len(out), "episodis;", out[-1]["d"], "->", out[0]["d"])


if __name__ == "__main__":
    main()

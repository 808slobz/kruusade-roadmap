"""Resolve YouTube search queries to real video/playlist IDs (no API key) and verify them via oEmbed.
Usage (module): from yt_lookup import search; search("freeCodeCamp javascript full course", channel_hint="freeCodeCamp")
"""
import re, json, requests

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36",
      "Accept-Language": "en-US,en;q=0.9"}


def _initial_data(html):
    m = re.search(r"var ytInitialData = (\{.*?\});</script>", html, re.S)
    return json.loads(m.group(1)) if m else {}


def _walk(o, key):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == key: yield v
            yield from _walk(v, key)
    elif isinstance(o, list):
        for v in o: yield from _walk(v, key)


def _txt(x):
    if not x: return ""
    if "simpleText" in x: return x["simpleText"]
    return "".join(r.get("text", "") for r in x.get("runs", []))


def search(query, playlists=False, limit=8):
    sp = "EgIQAw%3D%3D" if playlists else "EgIQAQ%3D%3D"  # filter: playlist / video
    html = requests.get("https://www.youtube.com/results", params={"search_query": query, "sp": sp},
                        headers=UA, timeout=20, cookies={"CONSENT": "YES+1"}).text
    data = _initial_data(html)
    out = []
    if playlists:
        for lv in _walk(data, "lockupViewModel"):
            cid = lv.get("contentId")
            if not cid or not cid.startswith("PL"): continue
            meta = lv.get("metadata", {}).get("lockupMetadataViewModel", {})
            title = meta.get("title", {}).get("content", "")
            rows = list(_walk(meta, "content"))
            out.append({"playlistId": cid, "title": title, "meta": [r for r in rows if isinstance(r, str)][:4]})
        for pr in _walk(data, "playlistRenderer"):
            out.append({"playlistId": pr["playlistId"], "title": _txt(pr.get("title")),
                        "channel": _txt(pr.get("shortBylineText")), "videoCount": pr.get("videoCount")})
    else:
        for vr in _walk(data, "videoRenderer"):
            out.append({"videoId": vr["videoId"], "title": _txt(vr.get("title")),
                        "channel": _txt(vr.get("ownerText")), "length": _txt(vr.get("lengthText")),
                        "views": _txt(vr.get("viewCountText")), "published": _txt(vr.get("publishedTimeText"))})
    seen, res = set(), []
    for o in out:
        k = o.get("videoId") or o.get("playlistId")
        if k in seen: continue
        seen.add(k); res.append(o)
    return res[:limit]


def oembed(video_id=None, playlist_id=None):
    url = f"https://www.youtube.com/watch?v={video_id}" if video_id else f"https://www.youtube.com/playlist?list={playlist_id}"
    r = requests.get("https://www.youtube.com/oembed", params={"url": url, "format": "json"}, headers=UA, timeout=15)
    return (r.status_code, r.json() if r.status_code == 200 else None)


if __name__ == "__main__":
    import sys
    for r in search(" ".join(sys.argv[1:]) or "freecodecamp javascript full course"): print(r)

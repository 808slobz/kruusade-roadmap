"""Weekly link check for the content we own and commit: library.json, web-design-fill, replacements.
(roadmap.sh-derived data is git-ignored, so the full audit runs locally: research/library/audit_resources.py.)
Exit code 1 if any link is dead, so the GitHub Action shows red. Writes link-report.md.
"""
import json, os, sys, re
from concurrent.futures import ThreadPoolExecutor
import requests

HERE = os.path.dirname(os.path.abspath(__file__))
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0 Safari/537.36"}


def urls():
    out = {}
    lib = json.load(open(os.path.join(HERE, "library.json"), encoding="utf8"))
    for i in lib["items"]: out[i["url"]] = "library: " + i["title"]
    p = os.path.join(HERE, "web-design-fill", "fill.json")
    if os.path.exists(p):
        for n in json.load(open(p, encoding="utf8"))["nodes"].values():
            for r in n["resources"]: out[r["url"]] = "web-design: " + n["label"]
    p = os.path.join(HERE, "replacements", "replacements.json")
    if os.path.exists(p):
        for it in json.load(open(p, encoding="utf8"))["items"]:
            if it.get("replacement"): out[it["replacement"]["url"]] = "replacement for " + it["oldUrl"][:60]
    return out


def check(u):
    m = re.search(r"(?:v=|youtu\.be/)([\w-]{11})", u)
    try:
        if m:
            r = requests.get("https://www.youtube.com/oembed", params={"url": f"https://www.youtube.com/watch?v={m.group(1)}", "format": "json"}, headers=UA, timeout=20)
            return u, ("ok" if r.status_code in (200, 401) else "dead" if r.status_code in (400, 404) else f"http-{r.status_code}")
        r = requests.get(u, headers=UA, timeout=25, allow_redirects=True, stream=True); r.close()
        s = r.status_code
        return u, "ok" if s < 400 else "blocked" if s in (401, 403, 429, 503) else "dead" if s in (404, 410) else f"http-{s}"
    except requests.RequestException as e:
        return u, "unreachable"


if __name__ == "__main__":
    U = urls()
    with ThreadPoolExecutor(16) as ex: res = dict(ex.map(check, U))
    bad = {u: s for u, s in res.items() if s not in ("ok", "blocked")}
    lines = [f"# Link check\n\n{len(res)} links, {len(bad)} problems.\n"] + [f"- `{s}` {u} ({U[u]})\n" for u, s in sorted(bad.items())]
    open(os.path.join(HERE, "link-report.md"), "w", encoding="utf8").write("".join(lines))
    print("".join(lines))
    sys.exit(1 if any(s == "dead" for s in bad.values()) else 0)

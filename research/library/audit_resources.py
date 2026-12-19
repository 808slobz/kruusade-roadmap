"""Audit every roadmap.sh resource in ../data/*.json for cost, link health and in-app viewability.

Output: resource-audit.json  { url: {...} }  (keyed by URL so the app can join it onto topics[].resources[])
Run:    python audit_resources.py           (re-runnable; reuses cached results unless --fresh)
Personal-use data, see ../PHASE-1-REPORT.md section 3.
"""
import json, glob, re, sys, time, datetime, urllib.parse as up
from concurrent.futures import ThreadPoolExecutor, as_completed
import requests

HERE = __file__.rsplit("\\", 1)[0] if "\\" in __file__ else "."
OUT = f"{HERE}/resource-audit.json"
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36",
      "Accept-Language": "en-US,en;q=0.9"}

# Cost classification by domain. "paid" = needs payment to use; "freemium" = useful free tier/audit but upsells;
# "paywall-risk" = articles may be member-only (Medium family).
PAID = ["udemy.com", "frontendmasters.com", "educative.io", "pluralsight.com", "linkedin.com/learning", "egghead.io",
        "oreilly.com", "amazon.", "manning.com", "zerotomastery.io", "datacamp.com", "boot.dev", "skillshare.com",
        "masterclass.com", "packtpub.com", "leanpub.com", "nostarch.com", "joshwcomeau.com/courses", "courses.joshwcomeau",
        "refactoringui.com", "testingjavascript.com", "epicreact.dev", "totaltypescript.com/workshops", "cognitiveclass"]
FREEMIUM = ["coursera.org", "codecademy.com", "scrimba.com", "interaction-design.org", "edx.org", "brilliant.org",
            "w3schools.com/spaces", "kaggle.com/learn", "chatgpt.com", "gemini.google.com", "claude.ai"]
PAYWALL_RISK = ["medium.com", "towardsdatascience.com", "betterprogramming.pub", "levelup.gitconnected.com",
                "uxdesign.cc", "javascript.plainenglish.io", "blog.bitsrc.io", "uxplanet.org"]

YT_RE = re.compile(r"(?:youtube\.com/(?:watch\?.*?v=|embed/|shorts/|live/)|youtu\.be/)([A-Za-z0-9_-]{11})")
YT_LIST_RE = re.compile(r"[?&]list=([A-Za-z0-9_-]+)")


FREE_PATH = ["/blog", "/article", "/tutorial", "/literature", "/resources/", "/docs", "/learn/", "/what-is",
             "/topics/", "/faq", "/library/view"]  # free reading pages on otherwise paid/freemium sites
TOOLS_FREE_TIER = ["chatgpt.com", "gemini.google.com", "claude.ai", "learn.chatgpt.com"]


def cost_of(url):
    low = url.lower().replace("aws.amazon.com", "aws-amzn")  # AWS docs are free; amazon.com = books
    path = up.urlparse(low).path
    if any(d in low for d in TOOLS_FREE_TIER): return "free-tier-tool"
    if "oreilly.com/library/view" in low: return "paid"
    if any(d in low for d in PAID + FREEMIUM) and any(p in path for p in FREE_PATH): return "free"
    if any(d in low for d in PAID): return "paid"
    if any(d in low for d in FREEMIUM): return "freemium"
    if any(d in low for d in PAYWALL_RISK): return "paywall-risk"
    return "free"


def frameable(headers):
    """Can this page sit in an <iframe> inside the app? (If not, the app opens it in a Tauri webview window instead.)"""
    xfo = headers.get("X-Frame-Options", "").lower()
    csp = headers.get("Content-Security-Policy", "").lower()
    if xfo in ("deny", "sameorigin"): return False
    m = re.search(r"frame-ancestors([^;]*)", csp)
    if m and "*" not in m.group(1): return False
    return True


def check_youtube(url):
    vid = YT_RE.search(url); lst = YT_LIST_RE.search(url)
    rec = {"kind": "youtube", "cost": "free"}
    if vid: rec["videoId"] = vid.group(1)
    if lst: rec["playlistId"] = lst.group(1)
    target = f"https://www.youtube.com/watch?v={rec['videoId']}" if vid else url
    r = requests.get("https://www.youtube.com/oembed", params={"url": target, "format": "json"}, headers=UA, timeout=15)
    if r.status_code == 200:
        j = r.json()
        rec.update(status="ok", ytTitle=j.get("title"), channel=j.get("author_name"),
                   thumbnail=(f"https://i.ytimg.com/vi/{rec['videoId']}/hqdefault.jpg" if vid else j.get("thumbnail_url")),
                   embeddable=True)
    elif r.status_code == 401:   # exists but owner disabled embedding
        rec.update(status="ok", embeddable=False)
    elif r.status_code in (400, 404):
        rec.update(status="dead", embeddable=False)
    else:
        rec.update(status=f"http-{r.status_code}", embeddable=None)
    if vid:
        rec["embedUrl"] = f"https://www.youtube-nocookie.com/embed/{rec['videoId']}"
    elif lst:
        rec["embedUrl"] = f"https://www.youtube-nocookie.com/embed/videoseries?list={rec['playlistId']}"
    return rec


def check_web(url):
    rec = {"kind": "web", "cost": cost_of(url)}
    try:
        r = requests.get(url, headers=UA, timeout=20, allow_redirects=True, stream=True)
        body = b""
        for chunk in r.iter_content(65536):
            body += chunk
            if len(body) > 400_000: break
        r.close()
        rec["finalUrl"] = r.url if r.url != url else None
        rec["httpStatus"] = r.status_code
        if r.status_code < 400:
            rec["status"] = "ok"
            txt = body.decode("utf8", "ignore").lower()
            if rec["cost"] == "paywall-risk" and ("member-only story" in txt or "member-only" in txt):
                rec["cost"] = "paywalled"
            if "page not found" in txt[:20000] and "<title>" in txt and "not found" in txt.split("<title>")[1][:120]:
                rec["status"] = "soft-404"
        elif r.status_code in (401, 403, 429, 503):
            rec["status"] = "blocked-bot"     # anti-bot wall: likely fine in a real browser, not verified
        elif r.status_code in (404, 410):
            rec["status"] = "dead"
        else:
            rec["status"] = f"http-{r.status_code}"
        rec["frameable"] = frameable(r.headers)
    except requests.exceptions.SSLError:
        rec["status"] = "ssl-error"
    except requests.exceptions.RequestException as e:
        rec["status"] = "unreachable"; rec["error"] = type(e).__name__
    return rec


def check(url):
    for attempt in range(2):
        try:
            rec = check_youtube(url) if ("youtube.com" in url or "youtu.be" in url) else check_web(url)
            if rec.get("status") not in ("unreachable",) or attempt: break
        except Exception as e:
            rec = {"status": "error", "error": repr(e)[:200]}
        time.sleep(2)
    rec["checked"] = datetime.date.today().isoformat()
    return url, rec


def main():
    urls = {}
    for f in glob.glob(f"{HERE}/../data/*.json"):
        if "_stats" in f: continue
        d = json.load(open(f, encoding="utf8"))
        for t in d["topics"]:
            for r in t["resources"]:
                urls.setdefault(r["url"], set()).add(d["slug"])
    cache = {}
    if "--fresh" not in sys.argv:
        try: cache = json.load(open(OUT, encoding="utf8"))
        except FileNotFoundError: pass
    for u, v in cache.items():  # cost rules may have changed since the last run; recompute (keep detected paywalls)
        if v.get("kind") == "web" and v.get("cost") != "paywalled": v["cost"] = cost_of(u)
    todo = [u for u in urls if u not in cache or cache[u].get("status") in ("error", "unreachable")]
    print(f"{len(urls)} unique urls, {len(todo)} to check")
    done = 0
    with ThreadPoolExecutor(24) as ex:
        for fut in as_completed([ex.submit(check, u) for u in todo]):
            u, rec = fut.result(); rec["tracks"] = sorted(urls[u]); cache[u] = rec; done += 1
            if done % 200 == 0:
                json.dump(cache, open(OUT, "w", encoding="utf8"), indent=1); print(done)
    json.dump(cache, open(OUT, "w", encoding="utf8"), indent=1, ensure_ascii=False)
    from collections import Counter
    print("status", Counter(v["status"] for v in cache.values()))
    print("cost", Counter(v.get("cost") for v in cache.values()))
    print("yt embeddable", Counter(v.get("embeddable") for v in cache.values() if v.get("kind") == "youtube"))
    print("web frameable", Counter(v.get("frameable") for v in cache.values() if v.get("kind") == "web"))


if __name__ == "__main__":
    main()

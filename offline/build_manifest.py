"""Build offline/manifest.json: public URL -> local file mapping for mirrored sources.

Run:  python C:/Users/FaZeF/kruusade-roadmap/offline/build_manifest.py
Re-run after offline/update.sh. Only reads sources/, writes manifest.json, toc/, coverage-report.json.
Needs tools/theodinproject (sparse shallow clone of TheOdinProject/theodinproject, db/fixtures only) for Odin URL slugs.
"""
import json, os, re, subprocess, datetime
from urllib.parse import urlsplit, unquote, quote

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "sources")
AUDIT = os.path.join(ROOT, "..", "research", "library", "resource-audit.json")

pages = {}      # url -> relative path (from offline/)
approx = {}     # source id -> notes
unmapped = {}   # source id -> [rel paths]
counts = {}


def rel(p):
    return os.path.relpath(p, ROOT).replace("\\", "/")


def add(src, url, path, overwrite=True):
    if url in pages and not overwrite:
        return
    pages[url] = rel(path)
    counts[src] = counts.get(src, 0) + 1


def read(p):
    with open(p, encoding="utf-8", errors="replace") as f:
        return f.read()


def frontmatter(text):
    m = re.match(r"^---\s*\r?\n(.*?)\r?\n---", text, re.S)
    out = {}
    if m:
        for line in m.group(1).splitlines():
            mm = re.match(r"^([A-Za-z_-]+):\s*(.*)$", line)
            if mm:
                out[mm.group(1)] = mm.group(2).strip().strip("'\"")
    return out


def write_toc(src_id, title, entries):
    os.makedirs(os.path.join(ROOT, "toc"), exist_ok=True)
    p = os.path.join(ROOT, "toc", f"{src_id}.md")
    lines = [f"# {title} (offline table of contents)", ""]
    for t, path in entries:
        lines.append(f"- [{t}](../{rel(path)})")
    with open(p, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    return p


# ---------------------------------------------------------------- MDN
def build_mdn():
    base = os.path.join(SRC, "mdn-content", "files", "en-us")
    slug_to_file = {}
    for dp, dn, fn in os.walk(base):
        if "index.md" in fn:
            p = os.path.join(dp, "index.md")
            fm = frontmatter(read(p))
            slug = fm.get("slug")
            if not slug:
                continue
            slug_to_file[slug.lower()] = (slug, p)
            add("mdn", "https://developer.mozilla.org/en-US/docs/" + slug, p)
    # redirects: old URLs (e.g. /Web/CSS/display) -> moved local page
    red = os.path.join(base, "_redirects.txt")
    n = 0
    if os.path.exists(red):
        for line in read(red).splitlines():
            if line.startswith("#") or "\t" not in line:
                continue
            frm, to = line.split("\t", 1)
            to = to.strip().split("#")[0]
            if not to.lower().startswith("/en-us/docs/"):
                continue
            key = to[len("/en-US/docs/"):].lower()
            if key in slug_to_file:
                url = "https://developer.mozilla.org" + frm.strip()
                if url not in pages:
                    add("mdn", url, slug_to_file[key][1])
                    n += 1
    approx["mdn"] = (f"URLs from front-matter 'slug:'; plus {n} legacy URLs from files/en-us/_redirects.txt "
                     "whose target is mirrored (MDN moved many pages, e.g. Web/CSS/display -> "
                     "Web/CSS/Reference/Properties/display). Content contains KumaScript macros {{...}}.")


# ---------------------------------------------------------------- javascript.info
def build_jsinfo():
    base = os.path.join(SRC, "javascript-info")
    toc = []
    strip = lambda name: re.sub(r"^\d+-", "", name)
    for part in sorted(os.listdir(base)):
        pp = os.path.join(base, part)
        if not (os.path.isdir(pp) and re.match(r"^\d+-", part)):
            continue
        for dp, dn, fn in os.walk(pp):
            dn.sort()
            name = os.path.basename(dp)
            slug = strip(name)
            if "article.md" in fn:
                p = os.path.join(dp, "article.md")
                add("jsinfo", f"https://javascript.info/{slug}", p)
                t = read(p).lstrip().splitlines()[0].lstrip("# ").strip() if read(p).strip() else slug
                toc.append((t, p))
            elif "index.md" in fn and dp != base:
                p = os.path.join(dp, "index.md")
                add("jsinfo", f"https://javascript.info/{slug}", p, overwrite=False)
                t = read(p).lstrip().splitlines()[0].lstrip("# ").strip()
                toc.append(("## " + t, p))
            if "task.md" in fn:
                add("jsinfo", f"https://javascript.info/task/{slug}", os.path.join(dp, "task.md"))
    tp = write_toc("jsinfo", "javascript.info", toc)
    add("jsinfo", "https://javascript.info/", tp)
    approx["jsinfo"] = ("slug = folder name minus numeric prefix (article.md; part/chapter index.md for "
                        "section pages; task.md -> /task/<slug>). Root URL -> generated toc/jsinfo.md. "
                        "Images (*.svg/png) sit beside article.md; solution.md next to task.md.")


# ---------------------------------------------------------------- Eloquent JS
def build_eloquent():
    base = os.path.join(SRC, "eloquent-javascript")
    toc = []
    for f in sorted(os.listdir(base)):
        if re.match(r"^\d\d_.*\.md$", f):
            p = os.path.join(base, f)
            add("eloquent", "https://eloquentjavascript.net/" + f[:-3] + ".html", p)
            m = re.search(r"^# (.+)$", read(p), re.M)
            toc.append((m.group(1).strip() if m else f, p))
    tp = write_toc("eloquent", "Eloquent JavaScript", toc)
    add("eloquent", "https://eloquentjavascript.net/", tp)
    approx["eloquent"] = ("NN_name.md -> eloquentjavascript.net/NN_name.html (4th edition, matches site). "
                          "Markdown has custom {{index ...}}/{{figure ...}} directives - strip when rendering.")


# ---------------------------------------------------------------- You Don't Know JS
def build_ydkjs():
    base = os.path.join(SRC, "you-dont-know-js")
    gh = "https://github.com/getify/You-Dont-Know-JS"
    for dp, dn, fn in os.walk(base):
        if ".git" in dp.split(os.sep):
            continue
        for f in fn:
            if f.endswith(".md"):
                p = os.path.join(dp, f)
                r = os.path.relpath(p, base).replace("\\", "/")
                add("ydkjs", f"{gh}/blob/2nd-ed/{r}", p)
                if f == "README.md":
                    d = os.path.dirname(r)
                    add("ydkjs", f"{gh}/tree/2nd-ed/{d}" if d else gh, p)
    approx["ydkjs"] = "Book lives on GitHub; mapped github.com/.../blob/2nd-ed/<path> (+ tree/ URLs for READMEs)."


# ---------------------------------------------------------------- Full Stack Open
def snake(s):
    """approximate lodash _.snakeCase (used by fullstackopen.com for section URLs)."""
    words = re.findall(r"[A-Z]?[a-z]+|[A-Z]+(?![a-z])|[0-9]+", s)
    return "_".join(w.lower() for w in words)


def parse_partnav(p):
    txt = read(p)
    m = re.search(r"\ben:\s*\{(.*?)\n  \},?", txt, re.S)
    nav = {}
    if not m:
        return nav
    for pm in re.finditer(r"(\d+):\s*\{(.*?)\}", m.group(1), re.S):
        for lm in re.finditer(r"([a-z]):\s*(['\"])(.*?)\2\s*,?\s*$", pm.group(2), re.M):
            nav[(int(pm.group(1)), lm.group(1))] = lm.group(3).replace("\\'", "'")
    return nav


def build_fso():
    base = os.path.join(SRC, "fullstackopen", "src", "content")
    nav = parse_partnav(os.path.join(base, "partnavigation", "partnavigation.js"))
    miss = []
    toc = []
    for part in sorted(os.listdir(base), key=lambda x: (not x.isdigit(), int(x) if x.isdigit() else 0)):
        en = os.path.join(base, part, "en")
        if not (part.isdigit() and os.path.isdir(en)):
            continue
        for f in sorted(os.listdir(en)):
            p = os.path.join(en, f)
            m = re.match(r"^part(\d+)([a-z]?)\.md$", f)
            if not m:
                continue
            n, letter = int(m.group(1)), m.group(2)
            if not letter:
                add("fso", f"https://fullstackopen.com/en/part{n}", p)
                toc.append((f"## Part {n}", p))
                continue
            title = nav.get((n, letter))
            if not title:
                miss.append(rel(p))
                continue
            add("fso", f"https://fullstackopen.com/en/part{n}/{snake(title)}", p)
            toc.append((f"{n}{letter} {title}", p))
    unmapped["fso"] = miss
    tp = write_toc("fso", "Full Stack Open (English)", toc)
    add("fso", "https://fullstackopen.com/en/", tp)
    add("fso", "https://fullstackopen.com/en/#course-contents", tp)
    approx["fso"] = ("Section URL = /en/part<N>/<snakeCase(title)> with titles from src/content/partnavigation/"
                     "partnavigation.js (lodash-like snakeCase, e.g. 'Validation and ESLint' -> validation_and_es_lint). "
                     "Parts 6-14 have no English section titles in partnavigation.js (the live site currently also lists no section links for them), so part<N><letter>.md for N>=6 are listed in 'unmapped'; part overview pages ARE mapped. Spot-checked live: validation_and_es_lint, java_script resolve. Images (src/content/images) not mirrored to save ~180MB; "
                     "files are Markdown with inline HTML (<div class='content'>, <i>, <pre>).")


# ---------------------------------------------------------------- Odin Project
def parameterize(s):
    return re.sub(r"[^a-z0-9\-_]+", "-", s.lower()).strip("-")


def build_odin():
    base = os.path.join(SRC, "odin-curriculum")
    fx = os.path.join(ROOT, "tools", "theodinproject", "db", "fixtures")
    lessons = {}  # funcname -> {key: github_path}
    for f in os.listdir(os.path.join(fx, "lessons")):
        txt = read(os.path.join(fx, "lessons", f))
        fn = re.search(r"def (\w+)", txt).group(1)
        d = {}
        for m in re.finditer(r"^\s*'((?:[^'\\]|\\.)*)' => \{(.*?)^\s*\},", txt, re.S | re.M):
            gp = re.search(r"github_path:\s*'([^']+)'", m.group(2))
            tt = re.search(r"title:\s*'((?:[^'\\]|\\.)*)'", m.group(2))
            if gp:
                d[m.group(1).replace("\\'", "'")] = (gp.group(1), (tt.group(1) if tt else m.group(1)).replace("\\'", "'"))
        lessons[fn] = d
    mapped_paths = set()
    rb_files = []
    for dp, dn, fn in os.walk(os.path.join(fx, "paths")):
        for f in sorted(fn):
            rb_files.append(os.path.join(dp, f))
    for p in rb_files:
        txt = read(p)
        short = None
        sm = re.search(r"path\.short_title\s*=\s*'([^']+)'", txt)
        if sm:
            short = sm.group(1)
        elif "full_stack_javascript" in p:
            short = "Node Path"
        elif "full_stack_rails" in p:
            short = "Rails Path"
        course = None
        for line in txt.splitlines():
            cm = re.search(r"course\.title\s*=\s*['\"](.+?)['\"]\s*$", line)
            if cm:
                course = cm.group(1)
                continue
            lm = re.search(r"(\w+_lessons)\.fetch\('((?:[^'\\]|\\.)*)'\)", line)
            if lm and course:
                entry = lessons.get(lm.group(1), {}).get(lm.group(2).replace("\\'", "'"))
                if not entry:
                    continue
                gp, title = entry
                local = os.path.join(base, gp.lstrip("/"))
                if not os.path.exists(local):
                    continue
                parts = [course] if course == title else [course, title]
                add("odin", "https://www.theodinproject.com/lessons/" + parameterize(" ".join(parts)), local, overwrite=False)
                if short:
                    parts2 = [short] + parts
                    add("odin", "https://www.theodinproject.com/lessons/" + parameterize(" ".join(parts2)), local, overwrite=False)
                mapped_paths.add(os.path.normcase(os.path.abspath(local)))
    miss = []
    for dp, dn, fn in os.walk(base):
        if any(x in dp.split(os.sep) for x in (".git", "node_modules", "templates", "markdownlint", "archive")):
            continue
        for f in fn:
            if f.endswith(".md") and dp != base:
                p = os.path.abspath(os.path.join(dp, f))
                if os.path.normcase(p) not in mapped_paths:
                    miss.append(rel(p))
    unmapped["odin"] = sorted(miss)
    approx["odin"] = ("Slugs reproduced from TheOdinProject/theodinproject db/fixtures (sparse clone in tools/theodinproject) "
                      "using friendly_id candidates: parameterize('<course title> <lesson title>') and, for courses "
                      "shared by both paths, also '<path short title> <course> <lesson>' (both registered; site uses whichever "
                      "was unique at seed time). Files not referenced by any course are listed in 'unmapped'.")


# ---------------------------------------------------------------- Pro Git
def build_progit():
    base = os.path.join(SRC, "progit2")
    toc = []
    chs = sorted(f for f in os.listdir(base) if re.match(r"^(ch\d\d|[A-C])-.*\.asc$", f))
    for f in chs:
        p = os.path.join(base, f)
        txt = read(p)
        cm = re.search(r"^== (.+)$", txt, re.M)
        if not cm:
            continue
        ctitle = cm.group(1).strip()
        if f[0] in "ABC" and f[1] == "-":
            ctitle = f"Appendix {f[0]}: {ctitle}"
        toc.append(("## " + ctitle, p))

        def u(sec):
            s = (ctitle + " " + sec).replace(" ", "-")
            return "https://git-scm.com/book/en/v2/" + quote(s, safe="-:'(),._!~*")
        for line in txt.splitlines():
            im = re.match(r"include::(book/[^\[]+\.asc)\[\]", line.strip())
            if im:
                sp = os.path.join(base, im.group(1))
                if os.path.exists(sp):
                    sm = re.search(r"^=== (.+)$", read(sp), re.M)
                    if sm:
                        add("progit", u(sm.group(1).strip()), sp)
                        toc.append((sm.group(1).strip(), sp))
            sm = re.match(r"^=== (.+)$", line)
            if sm:  # inline section e.g. Summary
                add("progit", u(sm.group(1).strip()), p)
    tp = write_toc("progit", "Pro Git (2nd ed.)", toc)
    add("progit", "https://git-scm.com/book/en/v2", tp)
    approx["progit"] = ("git-scm.com/book/en/v2/<Chapter-Title>-<Section-Title> (spaces->'-', '?' etc. percent-encoded). "
                        "Source is AsciiDoc (.asc), not Markdown: render headings (==/===), [source] blocks, "
                        "image:: and include:: minimally or show as preformatted text.")


SOURCES = [
    dict(id="mdn", name="MDN Web Docs (subset)", repo="https://github.com/mdn/content", dir="mdn-content",
         license="CC-BY-SA 2.5 (prose); code samples CC0 / public domain", urlBase="https://developer.mozilla.org/en-US/docs/",
         localRoot="sources/mdn-content/files/en-us", build=build_mdn),
    dict(id="jsinfo", name="The Modern JavaScript Tutorial (javascript.info)", repo="https://github.com/javascript-tutorial/en.javascript.info",
         dir="javascript-info", license="Custom licence based on CC BY-NC 4.0 (see LICENSE.md; task brief said CC-BY-NC-SA)", urlBase="https://javascript.info/", localRoot="sources/javascript-info", build=build_jsinfo),
    dict(id="ydkjs", name="You Don't Know JS Yet (2nd ed.)", repo="https://github.com/getify/You-Dont-Know-JS", dir="you-dont-know-js",
         license="CC BY-NC-ND 4.0", urlBase="https://github.com/getify/You-Dont-Know-JS/blob/2nd-ed/", localRoot="sources/you-dont-know-js", build=build_ydkjs),
    dict(id="fso", name="Full Stack Open (English parts)", repo="https://github.com/fullstack-hy2020/fullstack-hy2020.github.io",
         dir="fullstackopen", license="CC BY-NC-SA 3.0", urlBase="https://fullstackopen.com/en/", localRoot="sources/fullstackopen/src/content", build=build_fso),
    dict(id="eloquent", name="Eloquent JavaScript (4th ed.)", repo="https://github.com/marijnh/Eloquent-JavaScript", dir="eloquent-javascript",
         license="Text CC BY-NC 3.0; code MIT", urlBase="https://eloquentjavascript.net/", localRoot="sources/eloquent-javascript", build=build_eloquent),
    dict(id="odin", name="The Odin Project curriculum", repo="https://github.com/TheOdinProject/curriculum", dir="odin-curriculum",
         license="CC BY-NC-SA 4.0", urlBase="https://www.theodinproject.com/lessons/", localRoot="sources/odin-curriculum", build=build_odin),
    dict(id="progit", name="Pro Git (2nd ed.)", repo="https://github.com/progit/progit2", dir="progit2",
         license="CC BY-NC-SA 3.0", urlBase="https://git-scm.com/book/en/v2/", localRoot="sources/progit2", build=build_progit),
]


def dir_size_mb(p):
    t = 0
    for dp, dn, fn in os.walk(p):
        for f in fn:
            try:
                t += os.path.getsize(os.path.join(dp, f))
            except OSError:
                pass
    return round(t / 1048576, 1)


def norm(url):
    """Normalise a URL for lookup (same algorithm documented in README / lookup.js)."""
    s = urlsplit(url.strip())
    host = s.netloc.lower()
    if host.startswith("www."):
        host = host[4:]
    path = unquote(s.path).rstrip("/").lower() or "/"
    if host == "developer.mozilla.org" and path.startswith("/docs/"):
        path = "/en-us" + path
    return host + path


def main():
    out_sources = []
    for s in SOURCES:
        s["build"]()
        sha = subprocess.run(["git", "-C", os.path.join(SRC, s["dir"]), "rev-parse", "--short", "HEAD"],
                             capture_output=True, text=True).stdout.strip()
        out_sources.append(dict(id=s["id"], name=s["name"], repo=s["repo"], license=s["license"],
                                localRoot=s["localRoot"], sizeMB=dir_size_mb(os.path.join(SRC, s["dir"])),
                                urlBase=s["urlBase"], commit=sha, pagesMapped=counts.get(s["id"], 0),
                                mappingNotes=approx.get(s["id"], ""), unmapped=unmapped.get(s["id"], [])))
    manifest = dict(generated=datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
                    personalUseOnly=True,
                    lookup="normalise: lowercase host, drop www., drop query+#fragment, drop trailing '/', "
                           "percent-decode + lowercase path, MDN '/docs/' -> '/en-us/docs/'. See lookup.js.",
                    sources=out_sources, pages=dict(sorted(pages.items())))
    with open(os.path.join(ROOT, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=1, ensure_ascii=False)

    # coverage vs roadmap
    idx = {norm(u): v for u, v in pages.items()}
    cov = {"covered": {}, "notCoveredButMirroredHost": []}
    hosts = {"developer.mozilla.org", "javascript.info", "fullstackopen.com", "eloquentjavascript.net",
             "theodinproject.com", "git-scm.com"}
    if os.path.exists(AUDIT):
        audit = json.load(open(AUDIT, encoding="utf-8"))
        for u in audit:
            n = norm(u)
            if n in idx:
                cov["covered"][u] = idx[n]
            elif n.split("/")[0] in hosts or "you-dont-know-js" in n:
                cov["notCoveredButMirroredHost"].append(u)
        cov["auditTotal"] = len(audit)
    cov["coveredCount"] = len(cov["covered"])
    with open(os.path.join(ROOT, "coverage-report.json"), "w", encoding="utf-8") as f:
        json.dump(cov, f, indent=1, ensure_ascii=False)
    print(json.dumps({"pages": len(pages), "perSource": counts,
                      "sizes": {s["id"]: s["sizeMB"] for s in out_sources},
                      "totalMB": round(sum(s["sizeMB"] for s in out_sources), 1),
                      "covered": cov["coveredCount"], "auditTotal": cov.get("auditTotal"),
                      "missMirroredHost": len(cov["notCoveredButMirroredHost"]),
                      "unmapped": {k: len(v) for k, v in unmapped.items()}}, indent=1))


if __name__ == "__main__":
    main()

"""Shared loaders for the program builders (week picks + project briefs).

Everything is resolved from the canonical data at build time, so re-running
after the schedule changes (e.g. 74 -> 85 -> 97 weeks) keeps weeks correct:
  data/index.json                 nodes[] with week assignment
  vault/Program/Weeks/Week NN.md  phase + sprint flag per week
  research/library/library.json   curated free items
  research/data/*.json            roadmap.sh resources per node
  research/library/resource-audit.json  url -> status/cost/kind
Read-only on all of the above; writes only into this folder.
"""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
P = lambda *a: os.path.join(ROOT, *a)

OK_STATUS = {"ok", "blocked-bot"}
BAD_URL_BITS = ("Books-Collection",)  # pirated PDFs hosted on GitHub


def load_json(*a):
    with open(P(*a), encoding="utf8") as f:
        return json.load(f)


def load_all():
    idx = load_json("data", "index.json")
    lib = load_json("research", "library", "library.json")
    audit = load_json("research", "library", "resource-audit.json")
    res = {}
    for f in os.listdir(P("research", "data")):
        if f.startswith("_") or not f.endswith(".json"):
            continue
        d = load_json("research", "data", f)
        for t in d.get("topics", []):
            res.setdefault(t["id"], []).extend(t.get("resources", []))
    weeks = load_weeks()
    return idx, lib, audit, res, weeks


def load_weeks():
    """{week: {phase, sprint, start, end}} from the vault week notes."""
    out = {}
    wdir = P("vault", "Program", "Weeks")
    for f in os.listdir(wdir):
        m = re.match(r"Week (\d+)\.md$", f)
        if not m:
            continue
        txt = open(os.path.join(wdir, f), encoding="utf8").read()
        fm = {}
        mm = re.match(r"---\n(.*?)\n---", txt, re.S)
        if mm:
            for line in mm.group(1).splitlines():
                if ":" in line:
                    k, v = line.split(":", 1)
                    fm[k.strip()] = v.strip().strip('"')
        w = int(m.group(1))
        links = []
        for lm in re.finditer(r"\[\[(Tracks/[^|\]]+)(?:\|([^\]]+))?\]\]([^\n]*)", txt):
            pm = re.search(r"\(part (\d+)/(\d+)\)", lm.group(3))
            links.append({"note": lm.group(1) + ".md", "label": lm.group(2),
                          "part": (int(pm.group(1)), int(pm.group(2))) if pm else None})
        out[w] = {
            "links": links,
            "phase": fm.get("phase", ""),
            "sprint": fm.get("sprint", "false") == "true",
            "start": fm.get("start", ""),
            "end": fm.get("end", ""),
        }
    return out


def phase_num(phase_str):
    m = re.match(r"Phase (\d+)", phase_str or "")
    return int(m.group(1)) if m else None


def phase_bounds(weeks):
    """{phase_num: (first_week, last_week, sprint_week_or_None)}"""
    b = {}
    for w in sorted(weeks):
        k = phase_num(weeks[w]["phase"])
        if k is None:
            continue
        s, e, sp = b.get(k, (w, w, None))
        b[k] = (min(s, w), max(e, w), w if weeks[w]["sprint"] else sp)
    return b


class Nodes:
    def __init__(self, idx):
        self.nodes = idx["nodes"]
        self.by_id = {n["id"]: n for n in self.nodes}

    def find(self, track, label, nth=0):
        """Node by track + label (whitespace-insensitive); nth-th by week."""
        lab = label.strip().lower()
        c = [n for n in self.nodes if n["track"] == track and n["label"].strip().lower() == lab]
        c.sort(key=lambda n: (n["week"], n["optional"]))
        return c[nth] if len(c) > nth else None

    def get(self, ref):
        """ref = node id string or (track, label[, nth])."""
        if isinstance(ref, str):
            return self.by_id.get(ref)
        return self.find(*ref)

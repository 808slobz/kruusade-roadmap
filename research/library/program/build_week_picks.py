"""Build week-picks.json + week-picks.md for every week in the program.

Run:  python build_week_picks.py
Library items are anchored to roadmap NODES (not fixed week numbers), so the
week a pick lands in always follows data/index.json. Gaps are filled from the
week's nodes' roadmap.sh resources (audit ok/blocked-bot, cost free).
"""
import json, os
from program_common import (HERE, load_all, phase_bounds, phase_num, Nodes,
                            OK_STATUS, BAD_URL_BITS)

FE, BE, AI, WD = "frontend", "backend", "ai-engineer", "web-design"
REACT = "SGDf_rbfmFSHlxI-Czzlz"          # Frontend > React (the framework topic, not the package-manager one)
AI_AGENTS_2 = "4_ap0rD9Gl6Ep_4jMfPpG"    # AI Engineer > AI Agents (agents section)
CAP = {"watch": 2, "read": 3, "practice": 2}

# library index -> (slot, anchor).  anchor: node ref | ("phase", k) | ("sprint", k)
ANCHORS = {
    3: ("read", ("phase", 0)), 5: ("watch", ("phase", 0)), 16: ("read", ("phase", 0)),
    13: ("watch", (FE, "Internet")), 12: ("read", (FE, "DNS and how it works?")),
    10: ("watch", (FE, "HTML")), 4: ("read", (FE, "HTML")),
    31: ("watch", (FE, "CSS")), 20: ("read", (FE, "CSS")), 23: ("practice", (FE, "CSS")),
    14: ("watch", (FE, "JavaScript")), 38: ("read", (FE, "JavaScript")),
    17: ("read", (FE, "Version Control")), 7: ("watch", (FE, "Git")), 2: ("read", (FE, "Git")),
    15: ("practice", (FE, "Git")), 9: ("practice", (FE, "Git")), 8: ("practice", (FE, "GitHub")),
    35: ("watch", (FE, "Tailwind")), 36: ("read", (FE, "Tailwind")),
    27: ("read", (FE, "CSS Frameworks")), 24: ("practice", (FE, "CSS Frameworks")),
    19: ("read", ("phase", 1)), 22: ("read", ("phase", 1)), 26: ("watch", ("phase", 1)),
    54: ("read", (FE, "CORS")), 44: ("read", (FE, "Refactoring")),
    41: ("read", (FE, "Vite")), 37: ("watch", (FE, "Web APIs")), 59: ("read", (FE, "OWASP Risks")),
    39: ("watch", (FE, "Type Checkers")), 40: ("read", (FE, "Type Checkers")),
    42: ("watch", (FE, "Vitest")), 43: ("read", (FE, "Vitest")), 33: ("read", (FE, "Playwright")),
    30: ("watch", REACT), 34: ("read", REACT),
    21: ("read", (FE, "Cloudflare")), 28: ("watch", (FE, "Accessibility")),
    45: ("read", ("sprint", 1)),
    57: ("watch", ("phase", 2)), 51: ("watch", ("phase", 2)), 56: ("read", ("phase", 2)), 49: ("read", ("phase", 2)),
    0: ("read", (BE, "Pick a Backend Language")), 6: ("practice", (BE, "Pick a Backend Language")),
    1: ("read", (BE, "Python")),
    62: ("watch", (BE, "Relational Databases")), 63: ("practice", (BE, "Relational Databases")),
    60: ("read", (BE, "PostgreSQL")), 55: ("read", (BE, "PostgreSQL")), 64: ("practice", (BE, "PostgreSQL")),
    50: ("watch", (BE, "Learn about APIs")), 46: ("read", (BE, "Redis")),
    65: ("watch", (BE, "Authentication")), 58: ("read", (BE, "Authentication")),
    52: ("watch", (BE, "More about Databases")), 67: ("watch", (BE, "Architectural Patterns")),
    47: ("watch", (BE, "LXC")), 48: ("read", (BE, "LXC")), 61: ("read", (BE, "Twelve Factor Apps")),
    53: ("watch", (BE, "Learn about Web Servers")), 66: ("read", (BE, "Firebase")),
    68: ("read", (BE, "Building For Scale")), 69: ("read", ("sprint", 2)),
    99: ("watch", ("phase", 3)), 83: ("watch", ("phase", 3)), 72: ("read", ("phase", 3)),
    74: ("read", (AI, "Training")), 86: ("read", (AI, "Inference")), 87: ("read", (AI, "Inference")),
    85: ("watch", (AI, "Large Language Model (LLM)")), 76: ("read", (AI, "Large Language Model (LLM)")),
    98: ("watch", (AI, "Vector DBs")), 97: ("watch", (AI, "Tokens")),
    96: ("read", (AI, "Prompt Engineering")), 71: ("read", (AI, "Prompt Engineering")),
    90: ("watch", (AI, "How LLMs Work")), 79: ("read", (AI, "How LLMs Work")),
    70: ("read", (AI, "System Prompting")), 89: ("watch", (AI, "RAGs")), 88: ("watch", (AI, "MCP")),
    80: ("read", (AI, "Pre-trained Models")), 93: ("watch", (AI, "Ollama")), 92: ("read", (AI, "Ollama")),
    94: ("read", (AI, "Semantic Search")), 95: ("read", (AI, "Vector Databases")), 84: ("read", (AI, "Chroma")),
    82: ("watch", AI_AGENTS_2), 75: ("read", AI_AGENTS_2), 77: ("read", (AI, "Model Context Protocol (MCP)")),
    78: ("read", (AI, "Langchain")), 91: ("read", (AI, "MCP Server")),
    73: ("read", (AI, "LLM Observability")), 81: ("watch", (AI, "LLM Evaluations")),
    # Web Design track
    114: ("read", (WD, "Visual Hierarchy")), 109: ("read", (WD, "Gestalt Principles")),
    18: ("read", (WD, "Layout and Grid Systems")), 29: ("watch", (WD, "Grid")), 25: ("practice", (WD, "Grid")),
    119: ("watch", (WD, "Typography")), 108: ("read", (WD, "Typography")),
    115: ("read", (WD, "Type Scale and Pairing")), 122: ("read", (WD, "Type Scale and Pairing")),
    121: ("watch", (WD, "Color")), 103: ("read", (WD, "Color")), 111: ("read", (WD, "Functional Colors")),
    120: ("read", (WD, "Color Contrast and Accessibility")), 124: ("practice", (WD, "Color Contrast and Accessibility")),
    116: ("read", (WD, "Dark Mode")), 123: ("watch", (WD, "Wireframing")),
    106: ("watch", (WD, "Figma")), 104: ("read", (WD, "Figma")),
    110: ("watch", (WD, "Figma Auto Layout and Components")), 105: ("read", (WD, "Figma Auto Layout and Components")),
    100: ("read", (WD, "Responsive and Mobile-First Design")),
    107: ("read", (WD, "Motion and Micro-interactions")), 113: ("read", (WD, "Motion and Micro-interactions")),
    125: ("watch", (WD, "What is a Design System?")), 112: ("read", (WD, "What is a Design System?")),
    101: ("read", (WD, "Design Principles")), 118: ("read", (WD, "Component Catalog")),
    102: ("read", (WD, "Landing Page Patterns")), 117: ("watch", (WD, "Portfolio Case Studies")),
}
SKIPPED_LIB = {11: "24 h CS50 lecture dump; CS50x site (item 1) covers it",
               32: "patterns.dev unreachable at audit time"}

# 'continue:' notes for big courses: (lib idx, anchor, hint). Anchor resolves to a week like ANCHORS.
CONTINUES = [
    (10, (FE, "CSS"), "CSS lessons (box model, flexbox, responsive)"),
    (3, (FE, "JavaScript"), "Foundations path, the matching HTML/CSS/JS lessons"),
    (16, (FE, "Git"), "'Getting started' + 'Version control' modules"),
    (19, REACT, "Part 1 (Introduction to React)"),
    (19, (FE, "Type Checkers"), "Part 9 (TypeScript)"),
    (19, (BE, "JavaScript"), "Part 3 (Node.js + Express)"),
    (19, (BE, "Testing"), "Part 4 (testing Express servers)"),
    (39, (FE, "Vitest"), "remaining sections (generics, React + TS)"),
    (110, (WD, "Good Layout Rules"), "next module of the Figma course (prototyping)"),
    (57, (BE, "Python"), "Express routing + middleware sections"),
    (57, (BE, "Learn about APIs"), "REST API project section"),
    (62, (BE, "PostgreSQL"), "joins + aggregation sections"),
    (76, (AI, "Fine-tuning"), "the fine-tuning chapter"),
    (76, (AI, "Hugging Face"), "Hub + pipelines chapters"),
    (72, (AI, "RAGs"), "pick one free RAG short course"),
    (72, AI_AGENTS_2, "pick one free agents short course"),
    (72, (AI, "LLM Evaluations"), "pick one free evals short course"),
    (82, (AI, "Tools & Function Calling"), "tool-use sections"),
    (82, (AI, "Multi-agents"), "multi-agent sections"),
    (70, (AI, "MCP Host"), "the MCP course"),
]

PROJECT_BY_PHASE = {0: "Portfolio Site", 1: "React API App", 2: "Full-Stack App", 3: "Vault Assistant (RAG)"}
READ_TYPES = ["article", "course", "official", "book", "opensource"]  # bare "X Website" homepages last-ish


def _hours(length):
    if not length:
        return 0
    parts = [int(x) for x in length.split(":")]
    return parts[0] if len(parts) == 3 else 0


def main():
    idx, lib, audit, res, weeks = load_all()
    N = Nodes(idx)
    items = lib["items"]
    bounds = phase_bounds(weeks)
    allw = sorted(weeks)
    # the week notes are the truth for what is studied when (big topics span "part 1/3" etc.)
    by_note = {n["note"]: n for n in idx["nodes"]}
    nodes_by_week, part_of = {}, {}
    for w in allw:
        for l in weeks[w]["links"]:
            n = by_note.get(l["note"])
            if n and n not in nodes_by_week.setdefault(w, []):
                nodes_by_week[w].append(n)
                if l["part"]:
                    part_of[(w, n["id"])] = l["part"]
    for n in idx["nodes"]:                       # fallback: nodes not linked from any week note
        if not any(n in v for v in nodes_by_week.values()):
            nodes_by_week.setdefault(n["week"], []).append(n)

    def resolve(anchor):
        if isinstance(anchor, tuple) and anchor[0] == "phase":
            b = bounds.get(anchor[1]); return b and b[0]
        if isinstance(anchor, tuple) and anchor[0] == "sprint":
            b = bounds.get(anchor[1]); return b and (b[2] or b[1])
        n = N.get(anchor)
        return n and n["week"], n

    def anchor_week(anchor):
        r = resolve(anchor)
        if isinstance(r, tuple):
            return r[0], r[1]
        return r, None

    def url_ok(u):
        if any(b in u for b in BAD_URL_BITS):
            return False
        a = audit.get(u)
        return bool(a) and a["status"] in OK_STATUS and a["cost"] == "free"

    picks = {w: {"watch": [], "read": [], "practice": []} for w in allw}
    used, problems, spilled = set(), [], []

    # 1) library picks (main track before Web Design so the 3 read slots favour the main track)
    order = sorted(ANCHORS.items(), key=lambda kv: (items[kv[0]]["track"] == "web-design", kv[0]))
    for i, (slot, anchor) in order:
        it = items[i]
        if it.get("status") not in OK_STATUS or it.get("cost", "free") not in ("free", "free-tier"):
            problems.append(f"lib {i} skipped: status={it.get('status')} cost={it.get('cost')}"); continue
        w, node = anchor_week(anchor)
        if not w:
            problems.append(f"lib {i} '{it['title']}': anchor {anchor} not found"); continue
        target = w
        while target in picks and len(picks[target][slot]) >= CAP[slot]:
            target += 1
        if target not in picks or target - w > 3:
            problems.append(f"lib {i} '{it['title']}': no room near week {w}"); continue
        if target != w:
            spilled.append(f"lib {i} '{it['title']}' week {w} -> {target}")
        p = {"title": it["title"], "url": it["url"], "source": "library"}
        if node: p["nodeId"] = node["id"]
        if it.get("videoId"): p["videoId"] = it["videoId"]
        if it.get("embedUrl"): p["embedUrl"] = it["embedUrl"]
        if it.get("cost") == "free-tier": p["cost"] = "free-tier"
        picks[target][slot].append(p); used.add(it["url"])

    # 2) roadmap.sh resources of the week's nodes
    roadmap_fill = 0
    for w in allw:
        ns = sorted(nodes_by_week.get(w, []), key=lambda n: (n["optional"], n["track"] == "web-design"))
        for slot in ("watch", "read"):
            for pass_no in (0, 1):            # pass 0: one per node, pass 1: anything left
                seen_nodes = set()
                for n in ns:
                    if len(picks[w][slot]) >= CAP[slot]:
                        break
                    rs = [r for r in res.get(n["id"], []) if url_ok(r["url"]) and r["url"] not in used]
                    if slot == "watch":
                        rs = [r for r in rs if audit[r["url"]]["kind"] == "youtube"
                              and audit[r["url"]].get("videoId") and audit[r["url"]].get("embeddable")]
                    else:
                        rs = [r for r in rs if audit[r["url"]]["kind"] == "web" and r.get("type") in READ_TYPES]
                        rs.sort(key=lambda r: READ_TYPES.index(r["type"]))
                    for r in rs:
                        if len(picks[w][slot]) >= CAP[slot] or (pass_no == 0 and n["id"] in seen_nodes):
                            break
                        a = audit[r["url"]]
                        p = {"title": r.get("title") or a.get("ytTitle") or r["url"], "url": r["url"],
                             "source": "roadmap", "nodeId": n["id"]}
                        if a.get("videoId"): p["videoId"] = a["videoId"]
                        if a.get("embedUrl"): p["embedUrl"] = a["embedUrl"]
                        picks[w][slot].append(p); used.add(r["url"]); seen_nodes.add(n["id"]); roadmap_fill += 1

    # 3) notes
    cont = {}
    for i, anchor, hint in CONTINUES:
        w, _ = anchor_week(anchor)
        if w in picks:
            cont.setdefault(w, []).append(f"continue: {items[i]['title']} - {hint}")
        else:
            problems.append(f"continue for lib {i}: anchor {anchor} not found")
    # auto 'continue' for multi-part topics: point back at the big library item anchored to that node
    lib_by_node = {}
    for i, (slot, anchor) in ANCHORS.items():
        w0, node = anchor_week(anchor)
        if node and slot in ("watch", "read") and (items[i]["category"] == "course" or _hours(items[i].get("length")) >= 2):
            lib_by_node.setdefault(node["id"], []).append(i)
    for (w, nid), (k, tot) in part_of.items():
        if k > 1:
            for i in lib_by_node.get(nid, []):
                if any(items[i]["title"] in c for c in cont.get(w, [])):
                    continue
                cont.setdefault(w, []).append(f"continue: {items[i]['title']} (topic part {k}/{tot})")
    # backbone fallback: weeks without a video keep the latest long course of the phase going
    backbone, last_phase = None, None
    first_of_phase = {b[0]: k for k, b in bounds.items()}
    out = []
    for w in allw:
        info = weeks[w]; k = phase_num(info["phase"])
        ns = nodes_by_week.get(w, [])
        if k != last_phase:
            backbone, last_phase = None, k
        for slot in ("watch", "read"):
            for p in picks[w][slot]:
                if p["source"] == "library":
                    it = next(x for x in items if x["url"] == p["url"])
                    if it["track"] != "web-design" and (it["category"] == "course" or _hours(it.get("length")) >= 2):
                        backbone = it["title"]
        if not picks[w]["watch"] and backbone and not info["sprint"] and not any(backbone in c for c in cont.get(w, [])):
            cont.setdefault(w, []).append(f"continue: {backbone} (next sections)")
        lab = lambda n: n["label"].strip() + (" (part %d/%d)" % part_of[(w, n["id"])] if (w, n["id"]) in part_of else "")
        main = [lab(n) for n in ns if n["track"] != "web-design" and not n["optional"]]
        wd = [n["label"].strip() for n in ns if n["track"] == "web-design"]
        parts = []
        if w in first_of_phase:
            parts.append(f"{info['phase']} starts: pick the full course below as this phase's backbone and work through it a little each week.")
        if info["sprint"]:
            parts.append(f"Project sprint: no new topics; ship {PROJECT_BY_PHASE.get(k, 'the phase project')} (README, screenshots, live link).")
        if main:
            parts.append("Focus: " + ", ".join(main[:5]) + ("..." if len(main) > 5 else "") + ".")
        if wd:
            parts.append("Web Design: " + ", ".join(wd) + ".")
        if cont.get(w):
            parts.append("; ".join(cont[w][:3]) + ".")
        if not any(picks[w].values()):
            parts.append("No new links this week: use the topic notes and project time.")
        out.append({"week": w, "phase": info["phase"], "start": info["start"], "sprint": info["sprint"],
                    "watch": picks[w]["watch"], "read": picks[w]["read"], "practice": picks[w]["practice"],
                    "note": " ".join(parts)})

    with open(os.path.join(HERE, "week-picks.json"), "w", encoding="utf8") as f:
        json.dump({"generated": idx.get("generated"), "weeks": len(out),
                   "source": "library.json first, then roadmap.sh resources of the week's nodes (audit ok/blocked-bot, cost free)",
                   "items": out}, f, indent=1, ensure_ascii=False)

    md = ["# Week picks", "",
          f"One heading per week ({len(out)} weeks). Library = curated free extras; roadmap = the roadmap.sh link for one of that week's topics. "
          "Everything is free. Max 2 videos, 3 reads, 2 practice per week. Generated by `build_week_picks.py` from data/index.json, "
          "so re-run it if the schedule changes.", ""]
    for e in out:
        md.append(f"## Week {e['week']} · {e['start']} · {e['phase']}" + (" · sprint" if e["sprint"] else ""))
        md.append(""); md.append(f"_{e['note']}_"); md.append("")
        for slot, lab in (("watch", "Watch"), ("read", "Read"), ("practice", "Practice")):
            for p in e[slot]:
                node = N.by_id.get(p.get("nodeId"))
                tag = f" · {node['label'].strip()}" if node else ""
                ft = " · free tier" if p.get("cost") == "free-tier" else ""
                md.append(f"- **{lab}:** [{p['title']}]({p['url']}) · {p['source']}{tag}{ft}")
        md.append("")
    open(os.path.join(HERE, "week-picks.md"), "w", encoding="utf8").write("\n".join(md))

    log = {"weeks": len(out), "library_used": len([1 for e in out for s in ("watch", "read", "practice") for p in e[s] if p["source"] == "library"]),
           "roadmap_used": roadmap_fill, "spilled": spilled, "problems": problems, "skipped_library": SKIPPED_LIB,
           "library_unused": [i for i in range(len(items)) if items[i]["url"] not in used]}
    json.dump(log, open(os.path.join(HERE, "week-picks-build-log.json"), "w", encoding="utf8"), indent=1, ensure_ascii=False)
    print(json.dumps({k: (v if not isinstance(v, list) else len(v)) for k, v in log.items()}, indent=1))
    for p in problems: print("PROBLEM", p)


if __name__ == "__main__":
    main()

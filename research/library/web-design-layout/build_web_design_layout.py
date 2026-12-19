"""Generate a roadmap.sh-style map layout for the custom Web Design track.

Same schema as data/layouts/<slug>.json (written by research/build-vault.mjs):
  {slug,title,dimensions,nodes:[{id,type,label,x,y,w,h,style,links,href}],edges:[{id,source,target,sourceHandle,targetHandle,dashed}]}
Node ids are the real ids from data/index.json (web-design track), so clicks open the right vault note.
Handles (taken from roadmap.sh data): w=top, x=bottom, y=left, z=right.
Run: python build_web_design_layout.py  ->  web-design.json + preview.html
"""
import json, os

ROOT = r"C:\Users\FaZeF\kruusade-roadmap"
OUT = os.path.join(ROOT, r"research\library\web-design-layout")
idx = json.load(open(os.path.join(ROOT, r"data\index.json"), encoding="utf8"))
ID = {n["label"]: n["id"] for n in idx["nodes"] if n["track"] == "web-design"}

# module -> [(hub, [children])]   order = learning order (matches the weekly schedule)
MAP = [
 ("Visual foundations", [
    ("Visual Hierarchy", ["Gestalt Principles", "Icons"]),
    ("Layout and Grid Systems", ["Grid", "Spaces"]),
    ("Typography", ["Type Scale and Pairing", "Readability"]),
    ("Color", ["Functional Colors", "Color Contrast and Accessibility", "Dark Mode"]),
 ]),
 ("UX thinking", [
    ("Create User Personas", ["User Stories", "Competitor Analysis", "Customer Experience Map by Mel Edwards"]),
    ("Wireframing", ["Simple Flowchart"]),
    ("Figma", ["Figma Auto Layout and Components"]),
    ("Good Layout Rules", ["In general, keep it short and simple", "Make it easy to understand and complete",
                           "Clear the Page of Distractions", "Avoid Choice Overload", "Avoid Cognitive Overhead"]),
    ("Call to Action", ["Make it Clear, Where to Act", "Deploy Social Proof", "Make UI Professional and Beautiful",
                        "Incremental A/B Testing"]),
 ]),
 ("Responsive and motion", [
    ("Responsive and Mobile-First Design", ["Breakpoints", "Image and Asset Optimization"]),
    ("Motion and Micro-interactions", []),
 ]),
 ("Design systems", [
    ("What is a Design System?", ["What is Atomic Design", "Design Principles", "Performing a Visual Audit"]),
    ("Token", ["Tone of Voice", "Microcopy Guidelines"]),
    ("Component Catalog", ["Buttons", "Cards", "Forms"]),
 ]),
 ("Shipping", [
    ("Landing Page Patterns", []),
    ("Design Handoff to Code", []),
    ("Portfolio Case Studies", []),
 ]),
]

used = [l for _, hubs in MAP for h, ch in hubs for l in [h, *ch]]
missing = sorted(set(ID) - set(used)); extra = [l for l in used if l not in ID]
assert not missing and not extra and len(used) == len(set(used)), (missing, extra)

FS = {"fontSize": 17, "justifyContent": "flex-start", "textAlign": "center"}
HUB_W, SUB_W, H, ROW = 300, 300, 49, 54
SPINE_X = -HUB_W / 2          # hub left edge (spine centred on x=0)
GAP = 80                      # hub <-> subtopic column gap
nodes, edges = [], []


def node(id, type, label, x, y, w, h=H, style=None, links=None):
    nodes.append({"id": id, "type": type, "label": label, "x": round(x, 2), "y": round(y, 2), "w": w, "h": h,
                  "style": style if style is not None else dict(FS), "links": links, "href": None})


def edge(s, t, sh, th, dashed):
    edges.append({"id": f"wd-e-{s}-{t}", "source": s, "target": t, "sourceHandle": sh, "targetHandle": th, "dashed": dashed})


# header
node("wd-title", "title", "Web Design", -110, -150, 220, 68, {"fontSize": 28, "justifyContent": "flex-start", "textAlign": "center"})
node("wd-related", "linksgroup", "Related Roadmaps", -720, -260, 300, 151, None, [
    {"id": "wd-l1", "label": "UX Design Roadmap", "url": "https://roadmap.sh/ux-design"},
    {"id": "wd-l2", "label": "Design System Roadmap", "url": "https://roadmap.sh/design-system"},
    {"id": "wd-l3", "label": "Frontend Roadmap", "url": "https://roadmap.sh/frontend"}])
node("wd-about", "paragraph", "Custom Kruusade track: hand-picked nodes from roadmap.sh UX Design and Design System, plus our own (marked custom).",
     300, -260, 380, 130, {"fontSize": 15, "justifyContent": "flex-start", "textAlign": "left"})

y = 0
prev = "wd-title"
side_bottom = {"right": -1e9, "left": -1e9}
side = "right"
for module, hubs in MAP:
    # module header on the spine, like roadmap.sh's section labels
    mid = "wd-mod-" + module.lower().replace(" ", "-")
    node(mid, "label", module.upper(), -160, y, 320, 38, {"fontSize": 15, "justifyContent": "center", "textAlign": "center"})
    edge(prev, mid, "x2", "w1", False)   # spine runs through the section label, not behind it
    prev = mid
    y += 38 + 34
    for hub, children in hubs:
        span = len(children) * ROW - (ROW - H) if children else H
        # children are centred on the hub; push the hub down if that side is still occupied
        top = y + H / 2 - span / 2
        if children and top < side_bottom[side] + 26:
            y += side_bottom[side] + 26 - top; top = y + H / 2 - span / 2
        hid = ID[hub]
        node(hid, "topic", hub, SPINE_X, y, HUB_W)
        edge(prev, hid, "x2", "w1", False)
        for i, c in enumerate(children):
            cy = top + i * ROW
            cx = SPINE_X + HUB_W + GAP if side == "right" else SPINE_X - GAP - SUB_W
            node(ID[c], "subtopic", c, cx, cy, SUB_W)
            if side == "right": edge(hid, ID[c], "z2", "y1", True)
            else: edge(hid, ID[c], "y2", "z1", True)
        if children:
            side_bottom[side] = top + span
            side = "left" if side == "right" else "right"
        prev = hid
        y += H + 46
    y += 30

xs = [n["x"] for n in nodes]; xe = [n["x"] + n["w"] for n in nodes]
ys = [n["y"] for n in nodes]; ye = [n["y"] + n["h"] for n in nodes]
layout = {"slug": "web-design", "title": "Web Design", "dimensions": {"width": round(max(xe) - min(xs)), "height": round(max(ye) - min(ys))},
          "nodes": nodes, "edges": edges}
os.makedirs(OUT, exist_ok=True)
json.dump(layout, open(os.path.join(OUT, "web-design.json"), "w", encoding="utf8"), ensure_ascii=False)

# quick SVG preview (Kruusade-ish colours) to eyeball the layout
pad, ox, oy = 40, -min(xs), -min(ys)
by = {n["id"]: n for n in nodes}
def hp(n, h):
    x, y, w, hh = n["x"] + ox + pad, n["y"] + oy + pad, n["w"], n["h"]
    return {"w": (x + w / 2, y), "x": (x + w / 2, y + hh), "y": (x, y + hh / 2), "z": (x + w, y + hh / 2)}[h[0]]
svg = []
for e in edges:
    (x1, y1), (x2, y2) = hp(by[e["source"]], e["sourceHandle"]), hp(by[e["target"]], e["targetHandle"])
    dx = (x2 - x1) / 2
    d = f"M{x1},{y1} C{x1+dx},{y1} {x2-dx},{y2} {x2},{y2}" if e["sourceHandle"][0] in "yz" else f"M{x1},{y1} L{x2},{y2}"
    svg.append(f'<path d="{d}" fill="none" stroke="{"rgba(255,255,255,.35)" if e["dashed"] else "#7f9cf5"}" stroke-width="{2 if e["dashed"] else 3}" {"stroke-dasharray=\"1 7\" stroke-linecap=\"round\"" if e["dashed"] else ""}/>')
for n in nodes:
    x, y = n["x"] + ox + pad, n["y"] + oy + pad
    if n["type"] in ("topic", "subtopic"):
        fill = "rgba(127,156,245,.22)" if n["type"] == "topic" else "rgba(24,28,34,.85)"
        svg.append(f'<rect x="{x}" y="{y}" width="{n["w"]}" height="{n["h"]}" rx="12" fill="{fill}" stroke="rgba(214,220,230,.4)" stroke-width="1.5"/>')
        svg.append(f'<text x="{x+n["w"]/2}" y="{y+n["h"]/2+6}" fill="#f4f5f7" font-size="{16 if n["type"]=="topic" else 14}" font-weight="{600 if n["type"]=="topic" else 400}" text-anchor="middle">{n["label"].replace("&","&amp;")}</text>')
    elif n["type"] == "title":
        svg.append(f'<text x="{x+n["w"]/2}" y="{y+44}" fill="#f4f5f7" font-size="34" font-weight="700" text-anchor="middle">{n["label"]}</text>')
    elif n["type"] == "label":
        svg.append(f'<rect x="{x+60}" y="{y}" width="{n["w"]-120}" height="{n["h"]}" rx="19" fill="#0b0e12" stroke="rgba(127,156,245,.45)"/>')
        svg.append(f'<text x="{x+n["w"]/2}" y="{y+25}" fill="#7f9cf5" font-size="13" letter-spacing="2.5" text-anchor="middle">{n["label"]}</text>')
    elif n["type"] == "linksgroup":
        svg.append(f'<rect x="{x}" y="{y}" width="{n["w"]}" height="{n["h"]}" rx="14" fill="none" stroke="rgba(214,220,230,.3)"/><text x="{x+18}" y="{y+30}" fill="#b9bdc4" font-size="14">{n["label"]}</text>')
        for i, l in enumerate(n["links"]):
            svg.append(f'<text x="{x+18}" y="{y+62+i*28}" fill="#f4f5f7" font-size="14">◉ {l["label"]}</text>')
    elif n["type"] == "paragraph":
        svg.append(f'<foreignObject x="{x}" y="{y}" width="{n["w"]}" height="{n["h"]}"><div xmlns="http://www.w3.org/1999/xhtml" style="color:#b9bdc4;font:14px Outfit,sans-serif;border:1px solid rgba(214,220,230,.3);border-radius:14px;padding:16px">{n["label"]}</div></foreignObject>')
W, Hh = layout["dimensions"]["width"] + 2 * pad, layout["dimensions"]["height"] + 2 * pad
open(os.path.join(OUT, "preview.html"), "w", encoding="utf8").write(
    f'<html><body style="margin:0;background:#0b0e12;font-family:Outfit,Segoe UI,sans-serif"><svg width="{W}" height="{Hh}" xmlns="http://www.w3.org/2000/svg" style="display:block;margin:auto">{"".join(svg)}</svg></body></html>')
print(len(nodes), "nodes", len(edges), "edges", layout["dimensions"])

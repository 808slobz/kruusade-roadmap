"""Fill the 22 Web Design vault notes that have no resources, with verified free links.
Output (does not touch the vault): fill.json (keyed by node id) + fill.md (paste-ready ## Resources blocks).
Run: python build_fill.py
"""
import json, os, re, sys, datetime
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, r"C:\Users\FaZeF\kruusade-roadmap\research\library")
from audit_resources import check_web
from yt_lookup import search, oembed

ROOT = r"C:\Users\FaZeF\kruusade-roadmap"
idx = json.load(open(os.path.join(ROOT, r"data\index.json"), encoding="utf8"))
ID = {n["label"]: n for n in idx["nodes"] if n["track"] == "web-design"}
TODAY = datetime.date.today().isoformat()

# label -> (candidate articles [(type,title,url)], youtube query)
C = {
 "Breakpoints": ([("official","Using media queries (MDN)","https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_media_queries/Using_media_queries"),
                  ("article","Media queries (web.dev Learn Design)","https://web.dev/learn/design/media-queries"),
                  ("article","Responsive design (MDN)","https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout/Responsive_Design")],
                 "media queries breakpoints responsive css"),
 "Buttons": ([("article","Button states communicate interaction (NN/g)","https://www.nngroup.com/articles/button-states-communicate-interaction/"),
              ("official","Buttons (Material Design 3)","https://m3.material.io/components/buttons/overview"),
              ("article","A quick guide for designing better buttons (Smashing)","https://www.smashingmagazine.com/2016/11/a-quick-guide-for-designing-better-buttons/")],
             "button design UI tips"),
 "Clear the Page of Distractions": ([("article","Aesthetic and minimalist design (NN/g)","https://www.nngroup.com/articles/aesthetic-minimalist-design/"),
                                     ("article","Hick's law (Laws of UX)","https://lawsofux.com/hicks-law/"),
                                     ("article","Cognitive load (Laws of UX)","https://lawsofux.com/cognitive-load/")],
                                    "minimalist design remove clutter UI"),
 "Cards": ([("article","Cards: UI-component definition (NN/g)","https://www.nngroup.com/articles/cards-component/"),
            ("official","Cards (Material Design 3)","https://m3.material.io/components/cards/overview"),
            ("tool","Card examples (The Component Gallery)","https://component.gallery/components/card/")],
           "card UI design"),
 "Color": ([("article","Color in UI design: a practical framework (Learn UI Design)","https://www.learnui.design/blog/color-in-ui-design-a-practical-framework.html"),
            ("official","Color system (Material Design 3)","https://m3.material.io/styles/color/system/overview"),
            ("tool","Realtime Colors","https://www.realtimecolors.com/")],
           "color palette UI design"),
 "Component Catalog": ([("tool","The Component Gallery","https://component.gallery/"),
                        ("official","Why Storybook (Storybook docs)","https://storybook.js.org/docs/get-started/why-storybook"),
                        ("book","Atomic Design, ch. 4: Pattern Lab (Brad Frost)","https://atomicdesign.bradfrost.com/chapter-4/")],
                       "component library design system figma"),
 "Dark Mode": ([("article","Dark mode vs. light mode (NN/g)","https://www.nngroup.com/articles/dark-mode/"),
                ("article","prefers-color-scheme: hello darkness (web.dev)","https://web.dev/articles/prefers-color-scheme"),
                ("official","prefers-color-scheme (MDN)","https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-color-scheme")],
               "dark mode UI design tips"),
 "Icons": ([("article","Icon usability (NN/g)","https://www.nngroup.com/articles/icon-usability/"),
            ("official","Icons (Material Design 3)","https://m3.material.io/styles/icons/overview"),
            ("tool","Lucide (free open-source icons)","https://lucide.dev/")],
           "icons UI design tips"),
 "Design Principles": ([("article","10 usability heuristics (NN/g)","https://www.nngroup.com/articles/ten-usability-heuristics/"),
                        ("article","Laws of UX","https://lawsofux.com/"),
                        ("article","Design principles collection (principles.design)","https://principles.design/"),
                        ("official","Government design principles (GOV.UK)","https://www.gov.uk/guidance/government-design-principles")],
                       "10 usability heuristics"),
 "Grid": ([("official","CSS grid layout (MDN)","https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_grid_layout"),
           ("course","Grid (web.dev Learn CSS)","https://web.dev/learn/css/grid"),
           ("article","The 8-point grid (spec.fm)","https://spec.fm/specifics/8-pt-grid")],
          "layout grid web design columns"),
 "In general, keep it short and simple": ([("article","How users read on the web (NN/g)","https://www.nngroup.com/articles/how-users-read-on-the-web/"),
                                           ("official","Writing for GOV.UK","https://www.gov.uk/guidance/content-design/writing-for-gov-uk"),
                                           ("article","Occam's razor (Laws of UX)","https://lawsofux.com/occams-razor/")],
                                          "writing for the web scannable content UX"),
 "Make UI Professional and Beautiful": ([("article","7 rules for creating gorgeous UI, part 1 (Learn UI Design)","https://www.learnui.design/blog/7-rules-for-creating-gorgeous-ui-part-1.html"),
                                         ("article","7 rules for creating gorgeous UI, part 2 (Learn UI Design)","https://www.learnui.design/blog/7-rules-for-creating-gorgeous-ui-part-2.html"),
                                         ("article","The aesthetic-usability effect (NN/g)","https://www.nngroup.com/articles/aesthetic-usability-effect/")],
                                        "UI design tips make it look professional"),
 "Microcopy Guidelines": ([("article","Error-message guidelines (NN/g)","https://www.nngroup.com/articles/error-message-guidelines/"),
                           ("official","Mailchimp content style guide","https://styleguide.mailchimp.com/"),
                           ("official","Writing for user interfaces (GOV.UK)","https://www.gov.uk/service-manual/design/writing-for-user-interfaces")],
                          "microcopy UX writing"),
 "Make it easy to understand and complete": ([("article","Web form design guidelines (NN/g)","https://www.nngroup.com/articles/web-form-design/"),
                                              ("official","Question pages pattern (GOV.UK Design System)","https://design-system.service.gov.uk/patterns/question-pages/"),
                                              ("article","Goal-gradient effect (Laws of UX)","https://lawsofux.com/goal-gradient-effect/")],
                                             "form usability UX design"),
 "Performing a Visual Audit": ([("article","Interface inventory (Brad Frost)","https://bradfrost.com/blog/post/interface-inventory/"),
                                ("book","Atomic Design, ch. 4: the interface inventory (Brad Frost)","https://atomicdesign.bradfrost.com/chapter-4/"),
                                ("tool","Design System Checklist","https://www.designsystemchecklist.com/")],
                               "UI design audit"),
 "Make it Clear, Where to Act": ([("article","Beyond blue links: making clickable elements recognizable (NN/g)","https://www.nngroup.com/articles/clickable-elements/"),
                                  ("article","Flat UI elements attract less attention (NN/g)","https://www.nngroup.com/articles/flat-ui-less-attention-cause-uncertainty/"),
                                  ("article","Fitts's law (Laws of UX)","https://lawsofux.com/fittss-law/")],
                                 "signifiers affordances UI clickable"),
 "Functional Colors": ([("official","Color roles (Material Design 3)","https://m3.material.io/styles/color/roles"),
                        ("official","Colour (GOV.UK Design System)","https://design-system.service.gov.uk/styles/colour/"),
                        ("official","Color (IBM Carbon)","https://carbondesignsystem.com/elements/color/overview/")],
                       "semantic colors design system"),
 "Forms": ([("course","Learn Forms (web.dev)","https://web.dev/learn/forms"),
            ("article","Web form design guidelines (NN/g)","https://www.nngroup.com/articles/web-form-design/"),
            ("official","Web forms (MDN)","https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms")],
           "form design best practices UX"),
 "Readability": ([("article","Line length (Practical Typography)","https://practicaltypography.com/line-length.html"),
                  ("article","Legibility, readability and comprehension (NN/g)","https://www.nngroup.com/articles/legibility-readability-comprehension/"),
                  ("article","Typefaces and fonts (WebAIM)","https://webaim.org/techniques/fonts/")],
                 "readability typography web line length"),
 "Tone of Voice": ([("article","The four dimensions of tone of voice (NN/g)","https://www.nngroup.com/articles/tone-of-voice-dimensions/"),
                    ("official","Voice and tone (Mailchimp)","https://styleguide.mailchimp.com/voice-and-tone/"),
                    ("official","Voice and tone (Atlassian Design)","https://atlassian.design/content/voice-and-tone-principles")],
                   "tone of voice UX writing"),
 "Spaces": ([("official","Spacing (Atlassian Design)","https://atlassian.design/foundations/spacing"),
             ("official","Spacing (Material Design 3)","https://m3.material.io/foundations/layout/understanding-layout/spacing"),
             ("article","The 8-point grid (spec.fm)","https://spec.fm/specifics/8-pt-grid")],
            "spacing UI design whitespace"),
 "Typography": ([("article","Typography in ten minutes (Practical Typography)","https://practicaltypography.com/typography-in-ten-minutes.html"),
                 ("article","Typography (web.dev Learn Design)","https://web.dev/learn/design/typography"),
                 ("official","Typography (Material Design 3)","https://m3.material.io/styles/typography/overview"),
                 ("article","Google Fonts Knowledge","https://fonts.google.com/knowledge")],
                "typography UI design"),
}
CH = ["nngroup", "nn/g", "kevin powell", "flux", "designcourse", "sajid", "juxtopposed", "malewicz", "figma", "femke",
      "jesse showalter", "freecodecamp", "web dev simplified", "google design", "mizko", "tim gabe", "aj&smart", "hyperplexed",
      "the futur", "satori graphics", "dev ed", "fireship", "storybook"]
STOP = {"the", "and", "for", "make", "with", "ui", "design", "it", "of", "in", "a", "general", "where", "to", "is", "what"}


def mins(l):
    p = [int(x) for x in l.split(":")] if l and re.match(r"^[\d:]+$", l) else [0]
    while len(p) < 3: p.insert(0, 0)
    return p[0] * 60 + p[1] + p[2] / 60


# stricter picks where the generic keyword match chose weak videos: label -> (query, title must contain one of)
OVERRIDE = {
 "Icons": ("icon design UI tips", ["icon"]),
 "In general, keep it short and simple": ("NNgroup how people read online scanning", ["read", "scan", "concise", "writing"]),
 "Readability": ("readability line length typography web", ["readab", "line length", "legib"]),
 "Clear the Page of Distractions": ("NNgroup minimalist design", ["minimalis", "simplic", "distraction"]),
 "Make UI Professional and Beautiful": ("UI design tips beginners better UI", ["tips", "better ui", "ui design", "mistakes"]),
 "Microcopy Guidelines": ("UX writing microcopy NNgroup", ["writing", "microcopy", "error message", "copy"]),
 "Buttons": ("button design UI best practices", ["button"]),
 "Functional Colors": ("semantic color tokens design system", ["semantic", "color token", "color system", "colors"]),
}


def video(label, q):
    req = None
    if label in OVERRIDE: q, req = OVERRIDE[label]
    kw = req or [w for w in re.findall(r"[a-z]+", (label + " " + q).lower()) if w not in STOP and len(w) > 3]
    for r in search(q, limit=15):
        if not any(c in r["channel"].lower() for c in CH) or not 2 <= mins(r["length"]) <= 90: continue
        if not any((k if req else k[:5]) in r["title"].lower() for k in kw): continue
        code, _ = oembed(video_id=r["videoId"])
        if code != 200: continue
        v = r["videoId"]
        return {"type": "video", "title": r["title"], "url": f"https://www.youtube.com/watch?v={v}", "provider": r["channel"],
                "videoId": v, "embedUrl": f"https://www.youtube-nocookie.com/embed/{v}", "length": r["length"], "status": "ok"}
    return None


def do(label):
    arts, q = C[label]
    out, log = [], []
    for t, title, url in arts:
        rec = check_web(url)
        if rec.get("status") == "ok":
            out.append({"type": t, "title": title, "url": rec.get("finalUrl") or url, "frameable": rec.get("frameable"), "status": "ok"})
        else: log.append(f"  DROP {rec.get('status')} {rec.get('httpStatus')} {url}")
    v = video(label, q)
    if v: out.append(v)
    else: log.append(f"  no video for {q!r}")
    return label, out, log


with ThreadPoolExecutor(8) as ex: res = list(ex.map(do, C))
assert set(C) <= set(ID), set(C) - set(ID)
fill, md = {}, [f"# Web Design: resources for the 22 empty notes\n\nGenerated {TODAY}. All free, all fetched and verified. Paste each block over `_None listed upstream yet._`.\n"]
H = {"article": "Articles", "official": "Official", "book": "Books", "tool": "Tools", "course": "Courses", "video": "Videos"}
for label, items, log in res:
    n = ID[label]
    fill[n["id"]] = {"label": label, "note": n["note"], "resources": items, "checked": TODAY}
    print(f"{label}: {len(items)} ({sum(i['type']=='video' for i in items)} video)"); [print(l) for l in log]
    md.append(f"\n## {label}\n`{n['note']}`\n")
    for k, h in H.items():
        g = [i for i in items if i["type"] == k]
        if g: md.append(f"\n### {h}\n" + "".join(f"- [ ] [{i['title']}]({i['url']})" + (f" · {i['provider']} · {i['length']}" if k == 'video' else "") + "\n" for i in g))
os.makedirs(os.path.dirname(os.path.abspath(__file__)), exist_ok=True)
here = os.path.dirname(os.path.abspath(__file__))
json.dump({"generated": TODAY, "nodes": fill}, open(os.path.join(here, "fill.json"), "w", encoding="utf8"), indent=1, ensure_ascii=False)
open(os.path.join(here, "fill.md"), "w", encoding="utf8").write("".join(md))
print(sum(len(v["resources"]) for v in fill.values()), "resources for", len(fill), "notes")

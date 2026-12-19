"""Build projects/<Project Name>.md + projects.json from projects_content.py.

Run:  python build_projects.py
Skill refs and milestone anchors resolve against data/index.json + the vault
week notes, so weeks track the live schedule. Unknown nodes are reported, never
invented.
"""
import json, os
from program_common import HERE, load_all, phase_bounds, Nodes
from projects_content import PROJECTS, COMMON_README


def main():
    idx, lib, audit, res, weeks = load_all()
    N = Nodes(idx)
    bounds = phase_bounds(weeks)
    last_week = max(weeks)
    problems = []
    os.makedirs(os.path.join(HERE, "projects"), exist_ok=True)

    def week_of(anchor):
        if isinstance(anchor, tuple) and anchor and anchor[0] in ("phase_start", "phase_end", "after"):
            b = bounds.get(anchor[1])
            if not b:
                return None, "post-schedule"
            if anchor[0] == "phase_start":
                return b[0], None
            if anchor[0] == "phase_end":
                return (b[2] or b[1]), None
            return b[1] + anchor[2], "after the scheduled program"
        n = N.get(anchor)
        return (n["week"], None) if n else (None, None)

    out = []
    for p in PROJECTS:
        skills = []
        for ref in p["skills"]:
            n = N.get(ref)
            if not n:
                problems.append(f"{p['name']}: skill {ref} not in index.json (dropped)"); continue
            if n["id"] not in [s["id"] for s in skills]:
                skills.append({"id": n["id"], "label": n["label"].strip(), "track": n["track"], "week": n["week"], "note": n["note"]})
        ms = []
        for anchor, goal in p["milestones"]:
            w, flag = week_of(anchor)
            if w is None:
                problems.append(f"{p['name']}: milestone anchor {anchor} unresolved"); continue
            m = {"week": w, "goal": goal}
            if flag: m["when"] = flag
            if w > last_week: m["when"] = "after the scheduled program"
            ms.append(m)
        ms.sort(key=lambda m: m["week"])
        k = p["phase_num"]
        if k in bounds:
            span = [bounds[k][0], bounds[k][2] or bounds[k][1]]
        else:
            span = [ms[0]["week"], ms[-1]["week"]] if ms else [None, None]
        rec = {"name": p["name"], "phase": p["phase"], "weeks": span, "pitch": p["pitch"], "why": p["why"],
               "design_angle": p.get("design_angle"), "user_stories": p["user_stories"], "mvp": p["mvp"],
               "stretch": p["stretch"], "stack": p["stack"], "hosting": p["hosting"],
               "skills": [s["id"] for s in skills], "skill_labels": {s["id"]: s["label"] for s in skills},
               "milestones": ms, "definition_of_done": p["dod"], "references": p["refs"],
               "readme_checklist": COMMON_README + p.get("readme_extra", []), "repo_tree": p["repo_tree"],
               "file": f"projects/{p['name']}.md"}
        if not rec["design_angle"]:
            del rec["design_angle"]
        out.append(rec)
        write_md(rec, skills, weeks)

    json.dump(out, open(os.path.join(HERE, "projects.json"), "w", encoding="utf8"), indent=1, ensure_ascii=False)
    print(f"{len(out)} projects written; problems: {len(problems)}")
    for x in problems: print("PROBLEM", x)
    return problems


def write_md(r, skills, weeks):
    dates = lambda w: weeks.get(w, {}).get("start", "")
    L = ["---", f'phase: "{r["phase"]}"', f"weeks: [{r['weeks'][0]}, {r['weeks'][1]}]", 'status: "idea"', 'repo: ""', 'live: ""', 'kind: "project-brief"', "---", "",
         f"# {r['name']}", "", f"**{r['phase']}** · weeks {r['weeks'][0]}–{r['weeks'][1]}"
         + (f" ({dates(r['weeks'][0])} → {weeks.get(r['weeks'][1], {}).get('end', '')})" if r['weeks'][0] in weeks and r['weeks'][1] in weeks else "")
         + " · everything here is free (free tiers marked)", "",
         "## Pitch", "", r["pitch"], "", "## Why it matters for the portfolio", "", r["why"], ""]
    if r.get("design_angle"):
        L += ["## Use your design background", "", r["design_angle"], ""]
    L += ["## User stories", ""] + [f"- {u}" for u in r["user_stories"]] + [""]
    L += ["## MVP requirements", ""] + [f"- [ ] {m}" for m in r["mvp"]] + [""]
    L += ["## Stretch goals", ""] + [f"- [ ] {m}" for m in r["stretch"]] + [""]
    L += ["## Suggested free stack", ""] + [f"- {m}" for m in r["stack"]] + [""]
    L += ["## Free hosting", ""] + [f"- {m}" for m in r["hosting"]] + [""]
    L += ["## Repo structure", "", "```text", r["repo_tree"], "```", ""]
    L += ["## README checklist", ""] + [f"- [ ] {m}" for m in r["readme_checklist"]] + [""]
    L += ["## Milestones (program weeks)", "", "| Week | Starts | Goal |", "|---|---|---|"]
    for m in r["milestones"]:
        L.append(f"| {m['week']} | {dates(m['week']) or m.get('when', '')} | {m['goal']} |")
    L += ["", "Weeks come from the week each skill is scheduled in data/index.json; re-run `build_projects.py` if the schedule changes.", ""]
    L += ["## Skills used", ""]
    for s in skills:
        L.append(f"- `{s['id']}` · {s['label']} ({s['track']}, week {s['week']}) · [[{s['note'][:-3]}|{s['label']}]]")
    L += ["", "## Definition of done", ""] + [f"- [ ] {m}" for m in r["definition_of_done"]] + [""]
    L += ["## Real-world references", ""] + [f"- [{x['title']}]({x['url']}): {x['why']}" for x in r["references"]] + [""]
    open(os.path.join(HERE, "projects", f"{r['name']}.md"), "w", encoding="utf8").write("\n".join(L))


if __name__ == "__main__":
    main()

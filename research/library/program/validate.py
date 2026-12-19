"""Validate week-picks.json and projects.json against the canonical data.

Run:  python validate.py           (offline checks)
      python validate.py --live    (also HTTP-check project reference URLs)
Exit code 1 on any error.
"""
import json, os, sys, urllib.request
from program_common import HERE, load_all, OK_STATUS, BAD_URL_BITS

CAP = {"watch": 2, "read": 3, "practice": 2}


def main():
    idx, lib, audit, res, weeks = load_all()
    ids = {n["id"] for n in idx["nodes"]}
    lib_urls = {it["url"]: it for it in lib["items"]}
    errors, warns = [], []

    wp = json.load(open(os.path.join(HERE, "week-picks.json"), encoding="utf8"))["items"]
    got = [e["week"] for e in wp]
    expected = sorted(weeks)
    if got != expected:
        errors.append(f"weeks mismatch: picks {got[:3]}..{got[-3:]} ({len(got)}) vs vault {len(expected)}")
    if expected != list(range(1, len(expected) + 1)):
        errors.append("vault weeks are not contiguous 1..N")
    seen = {}
    for e in wp:
        for slot, cap in CAP.items():
            if len(e[slot]) > cap:
                errors.append(f"week {e['week']} {slot}: {len(e[slot])} > {cap}")
            for p in e[slot]:
                u = p["url"]
                if any(b in u for b in BAD_URL_BITS):
                    errors.append(f"week {e['week']}: blocked url {u}")
                if p["source"] == "library":
                    it = lib_urls.get(u)
                    if not it:
                        errors.append(f"week {e['week']}: library pick not in library.json: {u}")
                    elif it.get("status") not in OK_STATUS:
                        errors.append(f"week {e['week']}: library pick status {it.get('status')}: {u}")
                elif p["source"] == "roadmap":
                    a = audit.get(u)
                    if not a:
                        errors.append(f"week {e['week']}: roadmap pick not in resource-audit.json: {u}")
                    elif a["status"] not in OK_STATUS or a["cost"] != "free":
                        errors.append(f"week {e['week']}: roadmap pick status={a['status']} cost={a['cost']}: {u}")
                else:
                    errors.append(f"week {e['week']}: bad source {p['source']}")
                if p.get("nodeId") and p["nodeId"] not in ids:
                    errors.append(f"week {e['week']}: unknown nodeId {p['nodeId']}")
                if slot == "watch" and not p.get("videoId"):
                    warns.append(f"week {e['week']}: watch pick without videoId: {u}")
                seen.setdefault(u, []).append(e["week"])
        if not e.get("note"):
            errors.append(f"week {e['week']}: empty note")
    dups = {u: w for u, w in seen.items() if len(w) > 1}
    if dups:
        warns.append(f"{len(dups)} urls repeat across weeks: {list(dups.items())[:3]}")

    pj = json.load(open(os.path.join(HERE, "projects.json"), encoding="utf8"))
    if len(pj) != 7:
        errors.append(f"expected 7 projects, got {len(pj)}")
    ref_urls = []
    for p in pj:
        for k in ("name", "phase", "weeks", "pitch", "mvp", "stretch", "stack", "hosting", "skills", "milestones"):
            if not p.get(k):
                errors.append(f"{p.get('name')}: missing {k}")
        for s in p["skills"]:
            if s not in ids:
                errors.append(f"{p['name']}: unknown skill id {s}")
        for m in p["milestones"]:
            if not isinstance(m["week"], int):
                errors.append(f"{p['name']}: bad milestone week {m}")
            elif m["week"] not in weeks and m.get("when") != "after the scheduled program":
                errors.append(f"{p['name']}: milestone week {m['week']} not in schedule")
        if not os.path.exists(os.path.join(HERE, p["file"])):
            errors.append(f"{p['name']}: md file missing")
        if not 2 <= len(p["references"]) <= 4:
            errors.append(f"{p['name']}: {len(p['references'])} references")
        ref_urls += [r["url"] for r in p["references"]]

    if "--live" in sys.argv:
        for u in sorted(set(ref_urls)):
            try:
                req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
                code = urllib.request.urlopen(req, timeout=20).status
            except Exception as ex:
                code = getattr(ex, "code", str(ex))
            print(f"  ref {code} {u}")
            if code != 200:
                warns.append(f"reference not 200: {code} {u}")

    n_picks = sum(len(e[s]) for e in wp for s in CAP)
    print(f"weeks: {len(wp)} (vault {len(expected)}), picks: {n_picks}, projects: {len(pj)}")
    print(f"errors: {len(errors)}, warnings: {len(warns)}")
    for x in errors: print("ERROR", x)
    for x in warns: print("WARN", x)
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()

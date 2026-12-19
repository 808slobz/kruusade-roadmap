"""Validate a track's quiz file.

Usage: python validate_quizzes.py <track>

Checks quizzes/<track>.json against data/index.json:
  - every index.json node of the track has >= 2 questions
  - schema is valid (track, generated, nodes{id:{label, questions[]}})
  - mcq answer indexes are in range, mcq has exactly 4 choices
  - choices are unique within a question
  - no question text is duplicated within the track
Exits 1 if any error is found.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
INDEX = os.path.join(ROOT, "data", "index.json")

TYPES = {"mcq", "truefalse", "order", "short"}
DIFFS = {"easy", "medium"}


def nonempty_str(v):
    return isinstance(v, str) and v.strip() != ""


def validate(track):
    errors, warnings = [], []
    path = os.path.join(HERE, f"{track}.json")
    if not os.path.exists(path):
        return [f"missing file {path}"], warnings, {}
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
    except Exception as e:  # noqa: BLE001
        return [f"invalid JSON: {e}"], warnings, {}
    with open(INDEX, encoding="utf-8") as f:
        index = json.load(f)
    track_nodes = {n["id"]: n for n in index["nodes"] if n.get("track") == track}

    if not isinstance(data, dict):
        return ["top level must be an object"], warnings, {}
    if data.get("track") != track:
        errors.append(f"track field is {data.get('track')!r}, expected {track!r}")
    if not nonempty_str(data.get("generated")):
        errors.append("missing 'generated' string")
    nodes = data.get("nodes")
    if not isinstance(nodes, dict):
        return errors + ["'nodes' must be an object"], warnings, {}

    for nid in track_nodes:
        if nid not in nodes:
            errors.append(f"{nid} ({track_nodes[nid]['label']}): no quiz")
    for nid in nodes:
        if nid not in track_nodes:
            errors.append(f"{nid}: not a node of track {track}")

    seen_q = {}
    seen_id = set()
    total = 0
    type_counts = {}
    mcq_pos = [0, 0, 0, 0]
    for nid, entry in nodes.items():
        where = f"{nid}"
        if not isinstance(entry, dict):
            errors.append(f"{where}: entry must be an object")
            continue
        if not nonempty_str(entry.get("label")):
            errors.append(f"{where}: missing label")
        qs = entry.get("questions")
        if not isinstance(qs, list):
            errors.append(f"{where}: questions must be a list")
            continue
        if len(qs) < 2:
            errors.append(f"{where}: only {len(qs)} question(s), need >= 2")
        tf = 0
        for i, q in enumerate(qs):
            w = f"{where} q[{i}]"
            if not isinstance(q, dict):
                errors.append(f"{w}: must be an object")
                continue
            total += 1
            qid = q.get("id")
            if not nonempty_str(qid):
                errors.append(f"{w}: missing id")
            elif qid in seen_id:
                errors.append(f"{w}: duplicate id {qid}")
            else:
                seen_id.add(qid)
            t = q.get("type")
            type_counts[t] = type_counts.get(t, 0) + 1
            if t not in TYPES:
                errors.append(f"{w}: bad type {t!r}")
                continue
            text = q.get("q")
            if not nonempty_str(text):
                errors.append(f"{w}: missing q text")
            else:
                key = " ".join(text.lower().split())
                if key in seen_q:
                    errors.append(f"{w}: question text duplicates {seen_q[key]}")
                else:
                    seen_q[key] = w
            if not nonempty_str(q.get("explain")):
                errors.append(f"{w}: missing explain")
            if q.get("difficulty") not in DIFFS:
                errors.append(f"{w}: bad difficulty {q.get('difficulty')!r}")
            ans = q.get("answer")
            if t == "mcq":
                ch = q.get("choices")
                if not isinstance(ch, list) or len(ch) != 4 or not all(nonempty_str(c) for c in ch):
                    errors.append(f"{w}: mcq needs 4 non-empty choices")
                else:
                    norm = [" ".join(c.lower().split()) for c in ch]
                    if len(set(norm)) != 4:
                        errors.append(f"{w}: duplicate choices")
                    if any("all of the above" in c for c in norm):
                        errors.append(f"{w}: 'all of the above' not allowed")
                if not isinstance(ans, int) or isinstance(ans, bool) or not (0 <= ans < 4):
                    errors.append(f"{w}: mcq answer index out of range: {ans!r}")
                else:
                    mcq_pos[ans] += 1
            else:
                if "choices" in q and t != "order":
                    errors.append(f"{w}: choices only allowed for mcq")
                if t == "truefalse":
                    tf += 1
                    if not isinstance(ans, bool):
                        errors.append(f"{w}: truefalse answer must be true/false")
                elif t == "order":
                    if not isinstance(ans, list) or len(ans) < 3 or not all(nonempty_str(a) for a in ans):
                        errors.append(f"{w}: order answer must be a list of >= 3 strings")
                    elif len(set(ans)) != len(ans):
                        errors.append(f"{w}: duplicate items in order answer")
                elif t == "short":
                    if not nonempty_str(ans):
                        errors.append(f"{w}: short answer must be a model answer string")
        if tf > 1:
            errors.append(f"{where}: {tf} truefalse questions (max 1)")
        node = track_nodes.get(nid)
        if node is not None:
            want = 2 if node.get("optional") else (4 if node.get("kind") == "topic" else 3)
            if len(qs) < want:
                warnings.append(f"{where} ({node['kind']}{' optional' if node.get('optional') else ''}): {len(qs)} questions, brief wants {want}")
            if node.get("kind") == "topic" and not node.get("optional") and not any(
                isinstance(q, dict) and q.get("type") == "short" for q in qs
            ):
                warnings.append(f"{where}: topic without a short question")
    stats = {"nodes": len(nodes), "index_nodes": len(track_nodes), "questions": total,
             "types": type_counts, "mcq_answer_positions": mcq_pos}
    return errors, warnings, stats


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    errors, warnings, stats = validate(sys.argv[1])
    for w in warnings:
        print("WARN ", w)
    for e in errors:
        print("ERROR", e)
    print(json.dumps(stats))
    print(f"{len(errors)} error(s), {len(warnings)} warning(s)")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()

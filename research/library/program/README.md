# research/library/program

Portfolio project briefs + per-week resource picks for the Kruusade program. Read-only on vault/ and data/; everything is generated here.

| File | What |
|---|---|
| `projects/<Project Name>.md` | 7 GitHub-ready briefs (pitch, why, user stories, MVP checkboxes, stretch, free stack/hosting, repo tree, README checklist, milestones by program week, skills by node id, definition of done, verified references) |
| `projects.json` | Same data structured: name, phase, weeks[start,end], pitch, mvp, stretch, stack, hosting, skills[nodeId], milestones[{week,goal}], plus extras |
| `week-picks.json` / `.md` | Every program week: watch (<=2), read (<=3), practice (<=2), note. Library first, then roadmap.sh resources of that week's nodes (audit ok/blocked-bot, cost free) |
| `week-picks-build-log.json` | Spills, unused library items, problems |
| `build_week_picks.py`, `build_projects.py`, `projects_content.py`, `program_common.py` | Generators. Weeks are resolved from data/index.json + vault/Program/Weeks at build time |
| `validate.py` | `python validate.py --live` checks all weeks present, caps, every URL in library.json / resource-audit.json with non-dead status, skill ids exist, references load |

Re-run after any schedule change: `python build_week_picks.py && python build_projects.py && python validate.py`.

Notes for the merger:
- Library picks are anchored to nodes, not week numbers, so they move with the schedule. Multi-part topics ("HTML part 2/3") get "continue:" notes pointing at the big course anchored to that topic.
- Items with cost `free-tier` carry `"cost": "free-tier"` in the pick.
- Discord Bot milestones sit after the last scheduled week (marked `when: after the scheduled program`).
- Skipped library items: CS50 24 h video (duplicate of CS50x site), patterns.dev (unreachable at audit).
- Project stub links `React (VCS Hosting)`, `Prompt Engineering (How LLMs Work)`, `AI Agents (How LLMs Work)` do not exist in index.json; the briefs use React `SGDf_rbfmFSHlxI-Czzlz`, Prompt Engineering `ozrR8IvjNFbHd44kZrExX`, AI Agents `Uffu609uQbIzDl88Ddccv`.

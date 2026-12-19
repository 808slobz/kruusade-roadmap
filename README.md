# Kruusade Roadmap

A personal, roadmap.sh-inspired desktop app for learning Frontend, Backend, AI Engineering and Web Design. It has visible roadmaps, a topic drawer, progress tracking, a weekly program, quizzes and exercises, plus an Obsidian vault as its "brain". Styling follows kruusade.com/network.

**Private repo. Personal use only.**

## Layout

| Path | What | In git? |
|---|---|---|
| `app/` | Tauri 2 + React + TypeScript app | yes |
| `vault/` | Obsidian vault: one note per roadmap node, Program, Projects | **no** (has roadmap.sh content) |
| `data/` | Map layouts and node index the app reads | **no** (roadmap.sh-derived) |
| `research/` | Recon, build scripts, Phase 1 report | scripts yes; upstream, graphs and data **no** |
| `research/library/` | Free-resource library, link audit, replacements, program picks, project briefs, quizzes, exercises, Web Design map | yes |
| `research/reference/` | UI spec and the clickable UI concept (`ui-mockup.html`) | yes |
| `offline/` | Offline copies of MDN, javascript.info, Odin and others, plus manifest | scripts and manifest yes; `offline/sources/` **no** (rebuild with `offline/update.sh`) |

## License rule

roadmap.sh content may be used personally but must not be redistributed (see `research/PHASE-1-REPORT.md` §3). That's why `vault/`, `data/` and the raw research data are git-ignored.
- Keep this repo **private**.
- Never publish the vault.
- The Discord bot must stay in a private server or DMs.

## Run the app

```
cd app
npm install
npm run tauri dev
```

## Maintenance

| Task | Command |
|---|---|
| Weekly link check (owned content) | runs automatically on GitHub Actions every Monday (`.github/workflows/link-check.yml`) |
| Full audit of every roadmap resource (local) | `python research/library/audit_resources.py` |
| Refresh the offline copies | `bash offline/update.sh` |
| Rebuild the week picks after a schedule change | `cd research/library/program && python build_week_picks.py && python validate.py` |

---
phase: "Meta (this app)"
weeks: [20, 47]
status: "idea"
repo: ""
live: ""
kind: "project-brief"
---

# Kruusade Roadmap App

**Meta (this app)** · weeks 20–47 (2027-05-03 → 2027-11-14) · everything here is free (free tiers marked)

## Pitch

The Tauri desktop app he is learning with: it reads the Obsidian vault and renders the roadmaps, the week plan, the resource picks and progress. Building features for it (a new view, a filter, a Rust command) turns every phase into practice on a codebase he uses daily.

## Why it matters for the portfolio

A real desktop app with React, TypeScript and a Rust backend is a strong, unusual portfolio piece, and contributing to a codebase he did not write from scratch mirrors real jobs. Only his own code goes public; roadmap.sh content stays out of the repo.

## User stories

- As the learner, I open the app and see this week's topics, picks and project task.
- As the learner, ticking a topic in the app updates the vault note.
- As the learner, I can watch embedded videos and open links in an in-app window.
- As the developer, I can build an installer from GitHub Actions.

## MVP requirements

- [ ] Read and understand the existing code; run it locally (dev + build)
- [ ] Ship one small feature end to end (e.g. week-picks panel using week-picks.json)
- [ ] Add one Vitest test for a pure function
- [ ] Write a CONTRIBUTING-style README section for future-you

## Stretch goals

- [ ] A Rust Tauri command (e.g. fast vault search) called from React
- [ ] GitHub Actions release build with tauri-action (free for public repos)
- [ ] Vault Assistant panel (calls the Phase 3 API)
- [ ] Design System tokens applied to the app UI

## Suggested free stack

- Tauri 2
- React + TypeScript
- Vite
- Tailwind
- Rust (Tauri commands)
- Vitest

## Free hosting

- GitHub Releases (installers, free)
- GitHub Actions (free for public repos) with tauri-action

## Repo structure

```text
kruusade-roadmap/
  src/          (React UI)
  src-tauri/    (Rust: commands, config)
  data/         (generated index - keep roadmap.sh-derived files out of the public repo)
  research/     (local research, not published)
  .github/workflows/release.yml
  README.md
```

## README checklist

- [ ] One-line description + live link at the very top
- [ ] Screenshot or GIF (desktop + mobile)
- [ ] Why I built it / what I learned (3-5 bullets)
- [ ] Tech stack with links
- [ ] Run locally: prerequisites, install, `.env.example`, start command
- [ ] Features list (MVP ticked, stretch unticked)
- [ ] Project structure (short tree)
- [ ] Tests: how to run them
- [ ] Deployment notes (which free tier, limits)
- [ ] Credits + license (MIT for your own code)
- [ ] Licence note: which files are his code vs roadmap.sh content (not redistributed)
- [ ] Screenshots of each view

## Milestones (program weeks)

| Week | Starts | Goal |
|---|---|---|
| 20 | 2027-05-03 | Clone + run the app (dev and build); read the code; add a first unit test for a pure function |
| 21 | 2027-05-10 | First React feature: week-picks panel reading week-picks.json |
| 24 | 2027-05-31 | Tighten types around the vault/index data; fix strict-mode warnings |
| 29 | 2027-07-05 | Understand Tauri commands + permissions; add a menu item or window |
| 34 | 2027-08-09 | Write one Rust command and call it from React |
| 47 | 2027-11-08 | Release workflow with tauri-action |

Weeks come from the week each skill is scheduled in data/index.json; re-run `build_projects.py` if the schedule changes.

## Skills used

- `NQ95TJCe3E1IwEuBa__D6` · Type Checkers (frontend, week 24) · [[Tracks/Frontend/Type Checkers|Type Checkers]]
- `SGDf_rbfmFSHlxI-Czzlz` · React (frontend, week 21) · [[Tracks/Frontend/React|React]]
- `0Awx3zEI5_gYEIrD7IVX6` · Vite (frontend, week 18) · [[Tracks/Frontend/Vite|Vite]]
- `hVQ89f6G0LXEgHIOKHDYq` · Vitest (frontend, week 20) · [[Tracks/Frontend/Vitest|Vitest]]
- `KMA7NkxFbPoUDtFnGBFnj` · Desktop Apps (frontend, week 29) · [[Tracks/Frontend/Desktop Apps|Desktop Apps]]
- `GJctl0tVXe4B70s35RkLT` · Tauri (frontend, week 29) · [[Tracks/Frontend/Tauri|Tauri]]
- `CWwh2abwqx4hAxpAGvhIx` · Rust (backend, week 34) · [[Tracks/Backend/Rust|Rust]]
- `mGfD7HfuP184lFkXZzGjG` · CI / CD (backend, week 47) · [[Tracks/Backend/CI CD|CI / CD]]

## Definition of done

- [ ] `npm run tauri build` produces an installer from a fresh clone
- [ ] Feature merged via a PR with a description and screenshots
- [ ] No roadmap.sh content committed to any public repo

## Real-world references

- [Tauri 2 docs](https://v2.tauri.app/): Official guides for commands, permissions and builds.
- [tauri-action](https://github.com/tauri-apps/tauri-action): Free GitHub Actions release builds.
- [developer-roadmap (roadmap.sh source)](https://github.com/kamranahmedse/developer-roadmap): Upstream data source; read its licence before publishing anything derived.

# Phase 1 report: research

Date: 2026-12-18. Project folder: `C:\Users\FaZeF\kruusade-roadmap\` (separate from GreeD).

## 1. Where roadmap.sh's data lives

roadmap.sh is split into two parts:

| Part | Where | What it holds |
|---|---|---|
| Graph layout | `https://roadmap.sh/api/v1-official-roadmap/<slug>` (public GET, the same endpoint the repo's own sync script uses) | Every box on the map: id, type, label, x/y position, size, style, plus edges with handles |
| Topic content | `github.com/kamranahmedse/developer-roadmap` → `roadmaps/<slug>/content/<label>@<nodeId>.md` | One markdown file per clickable node: heading, description, and resource list |

The repo no longer holds the graph JSON. The old `src/data/roadmaps/...` layout has moved to `roadmaps/` at the top level, and layouts now live in their database. A node's `id` in the graph matches the `@<nodeId>` in the content filename.

**Graph format.** It is React Flow (xyflow) format. Node types include `title`, `topic` (main yellow boxes), `subtopic` (the smaller boxes), `section`, `paragraph`, `label`, `button`, `linksgroup`, `legend`, and `vertical`/`horizontal` lines. Only `topic` and `subtopic` nodes are clickable and carry content.

**Resource format.** Each resource is a markdown list line, `- [@type@Title](url)`. The types are `article`, `video`, `course`, `official`, `opensource`, `book` and `roadmap`.

**Progress on the site.** Each node can be Pending, **Learning** (in progress), Done or Skipped. Clicking a node opens a side drawer with the description, the resources, and a status dropdown. Done nodes get crossed out and dimmed, Learning nodes are highlighted, and a bar at the top shows "x of N done". Logged-out users keep progress in localStorage; logged-in users sync it to their account. Our app copies this model, with an extra "my notes" tab in the drawer.

## 2. What's been pulled (raw, untouched)

- `research/upstream/`: a sparse clone of the repo (only the 7 roadmaps below, plus the scripts and license).
- `research/graphs/<slug>.json`: the raw graph API responses.
- `research/data/<slug>.json`: the merged dataset built by `build-dataset.mjs`. For every topic node it holds the label, description, resources (type, title, url), the source page URL, the exact GitHub file URL and the retrieval date. It also keeps the full layout (nodes and edges) for drawing the map.

| Roadmap | Clickable nodes | Resources | Videos | Upstream last updated |
|---|---|---|---|---|
| Frontend Developer | 120 | 395 | 100 | 2026-12-09 |
| Backend Developer | 155 | 521 | 161 | 2026-12-09 |
| AI Engineer | 191 (+2 with no content: "Skills", "Apps") | 487 | 115 | 2026-12-09 |
| UX Design | 93 | 63 | 7 | 2026-11-20 |
| Design System | 124 | 58 | 7 | 2026-11-20 |
| HTML | 88 | 186 | 70 | 2026-11-20 |
| CSS | 104 | 238 | 82 | 2026-11-20 |

Every node has a description, and every topic node matched its content file.

## 3. License: what it allows

The license is custom, not an open-source license. In short:

- **Allowed:** personal use of the text and images, and linking to the repo or roadmap.sh.
- **Not allowed:** publishing or redistributing the content in any form (digital, written, graphical), or taking it out of the repo and sharing it through any other medium, without the author's prior consent.

**What this means for us.** A private learning app on your PC, with a private vault, counts as personal use. Three rules follow from that:

1. The vault and `research/data` must never go into a **public** GitHub repo, Obsidian Publish, or a shared Discord server. The app's *code* can be public if the content folders are git-ignored.
2. The Discord bot (Phase 4) has to run in a private server or DMs only.
3. Your own notes, summaries written in your own words, and your projects are yours and carry no restrictions.

## 4. Web Design track

roadmap.sh has **no Web Design roadmap**. The closest are UX Design, Design System, Product Design, HTML and CSS. Frontend already covers HTML and CSS basics.

**Proposal.** Build a custom "Web Design" track of about 60 nodes: a curated subset of UX Design (user research, wireframing, prototyping, usability) and Design System (tokens, typography, color, spacing, components). On top of that, add a few nodes of our own for things neither roadmap covers well: layout and grids, visual hierarchy, Figma, responsive and motion design, and portfolio case studies. The custom nodes are marked as ours and have no roadmap.sh source.

## 5. The 5-week plan

I searched the Hermes state database (8 sessions, 460 messages), the Hermes memory and your Claude Code history. **No 5-week plan was ever written down.** The only mention is in the Hermes session where this prompt was drafted ("I think we did something back in the past..."). So I'm starting the schedule fresh, and keeping "5 weeks" as the opening sprint.

**Is 5 weeks realistic for four tracks?** No. That's about 560 nodes. roadmap.sh's own guidance puts Frontend alone at several months. A phased plan is below. It assumes **about 12–15 hours a week**; tell me your real number and I'll rescale it.

| Phase | Weeks | Focus | Portfolio project |
|---|---|---|---|
| 0: Foundations sprint (the "5 weeks") | 1–5 | Internet, HTML, CSS, JS basics, Git/GitHub, accessibility basics | Personal portfolio site, hand-coded, deployed |
| 1: Frontend | 6–12 | Deep JS, TypeScript, React, Tailwind, build tools, testing, web performance | A React app that uses a public API |
| 2: Backend | 13–20 | Node + TypeScript (one language across the stack), REST, PostgreSQL, auth, caching, Docker, deploying | A full-stack app: your own API and database behind the Phase 1 app |
| 3: AI Engineer | 21–28 | LLM APIs, prompting, embeddings, vector DBs, RAG, agents, evals | A RAG assistant over this vault (the base for the Discord bot) |
| 4: Web Design | 29–32 | The custom track from §4, plus Figma | A small design system, then a redesign of the Phase 0 portfolio as a case study |

Each phase gets weekly goals (a set of nodes), a milestone check, and its project. **Option to consider:** Web Design overlaps heavily with Frontend, so it could run alongside Phases 0–1 at about 2 hours a week instead of coming last. That would make the Phase 0 portfolio look much better.

## 6. Tech decisions (recommended)

- **App: Tauri 2 + React + TypeScript + Vite.** Rust 1.96 and Node 24 are already installed, and Windows 11 ships WebView2. The install will be about 10 MB instead of Electron's 100+ MB. Electron would only win if we needed Chromium-only features or Node inside the UI, and we need neither.
- **Map renderer: React Flow (@xyflow/react).** roadmap.sh's graph is already in React Flow format, so the nodes and edges load almost directly. Zoom, pan and minimap come built in. Every node gets restyled in Kruusade glass.
- **Vault:** `C:\Users\FaZeF\kruusade-roadmap\vault\`, a new standalone Obsidian vault, opened on its own.
- **One source of truth:**
  - The vault holds content and notes: one markdown note per node, with frontmatter (`id`, `track`, `status`, `verified`, `source`, `retrieved`).
  - The app reads the vault and writes `status` back into each note's frontmatter, so progress shows up in Obsidian too (via Dataview).
  - The map layout stays in `data/*.json`, because x/y coordinates don't belong in notes.
  - An append-only `Program/progress-log.md` records each change, which streaks are built from.
- **Discord-ready:** a small Rust data layer handles reading notes, setting a status and getting today's lesson. Phase 4 puts a local HTTP API on top of it for the bot, with no rewrite.
- **Login:** set on first run. Only an Argon2id hash is stored, in `%APPDATA%`, never the password itself. Honest caveat: on a single-user PC this is a privacy screen, not real security, since the vault files are plain markdown either way.

## 7. Background

- Original: `assets/background-original.jpg` (2256×1504, ocean surface).
- Dimmed preview: `assets/background-dimmed.jpg` (about 59% navy overlay). In the app, the dimming will be a CSS overlay so it can be tuned, plus a slight blur behind the glass cards so the bright foam at the bottom doesn't fight with the text.

## 8. Need from you before Phase 2

1. Hours per week you can realistically put in.
2. OK on the vault location (`kruusade-roadmap\vault`)?
3. Web Design: last (phase 4) or alongside Phases 0–1?
4. OK on progress being saved into the note frontmatter (visible in Obsidian)?
5. Screenshots of your site's login and any other screens (needed for Phase 3, not Phase 2).

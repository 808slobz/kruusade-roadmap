---
phase: "Phase 1: Frontend"
weeks: [12, 30]
status: "idea"
repo: ""
live: ""
kind: "project-brief"
---

# React API App

**Phase 1: Frontend** · weeks 12–30 (2027-03-08 → 2027-07-18) · everything here is free (free tiers marked)

## Pitch

A React + TypeScript single-page app built on a free public API that needs no paid key, for example Open-Meteo (weather) or PokeAPI. Users search, browse results, open a detail view and save favourites locally. The app handles the boring-but-real parts properly: loading skeletons, empty states, errors, retries, URL-driven state and tests.

## Why it matters for the portfolio

This is the first 'real' frontend project: a modern toolchain (Vite, TypeScript, Tailwind, Vitest), async data, and polished UI states. It proves he can turn designs into a working, tested product, which is exactly what junior frontend job posts ask for.

## User stories

- As a user, I can search (e.g. a city or a Pokemon) and see results as I type, debounced.
- As a user, I see a skeleton while data loads and a friendly message with a Retry button if it fails.
- As a user, I can open a detail page with a shareable URL.
- As a user, I can save favourites and still see them after a reload.
- As a mobile user, the layout adapts and touch targets are at least 44 px.

## MVP requirements

- [ ] Vite + React + TypeScript project with strict mode on
- [ ] Search with debounced input calling a free public API with fetch
- [ ] Loading, empty, error and success states for every request
- [ ] Detail view reachable by URL (route or query param)
- [ ] Favourites persisted in localStorage
- [ ] Tailwind for styling, responsive from 360 px
- [ ] At least 5 Vitest unit tests (utils + one component)
- [ ] Deployed on Cloudflare Pages or GitHub Pages with README

## Stretch goals

- [ ] Playwright end-to-end test for the search -> detail flow
- [ ] TanStack Query (free, OSS) for caching and retries
- [ ] Dark mode using the tokens from the Design System project
- [ ] PWA: installable + offline favourites (service worker)
- [ ] GitHub Actions running lint + tests on every push (free for public repos)
- [ ] Lighthouse 90+ on mobile

## Suggested free stack

- React 19
- TypeScript
- Vite
- Tailwind CSS
- Vitest + Testing Library
- Playwright (stretch)
- Open-Meteo or PokeAPI (free, no key)

## Free hosting

- Cloudflare Pages (free plan)
- GitHub Pages (free) as alternative

## Repo structure

```text
react-api-app/
  src/
    api/        client.ts  types.ts
    components/ SearchBar.tsx  ResultCard.tsx  Skeleton.tsx  ErrorState.tsx
    pages/      Home.tsx  Detail.tsx  Favourites.tsx
    hooks/      useDebounce.ts  useFavourites.ts
    lib/        format.ts
    App.tsx  main.tsx  index.css
  tests/        format.test.ts  SearchBar.test.tsx
  e2e/          search.spec.ts   (stretch)
  public/
  .github/workflows/ci.yml  (stretch)
  index.html  vite.config.ts  tsconfig.json  package.json
  README.md  LICENSE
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
- [ ] Which API and why; link to its docs and terms
- [ ] Screenshots of loading / error / empty states

## Milestones (program weeks)

| Week | Starts | Goal |
|---|---|---|
| 11 | 2027-03-01 | Pick the API, write 5 user stories and a one-paragraph scope |
| 12 | 2027-03-08 | Sketch the UI states (loading/empty/error/success) |
| 14 | 2027-03-22 | Wireframe search, detail and favourites screens |
| 18 | 2027-04-19 | Scaffold Vite project, push repo, first fetch prototype |
| 19 | 2027-04-26 | Set up Vitest, test the formatting/helper functions |
| 20 | 2027-05-03 | Robust fetch layer: abort on new search, error handling, debounce |
| 21 | 2027-05-10 | Build the React components and pages |
| 24 | 2027-05-31 | Type the API responses; strict mode clean |
| 25 | 2027-06-07 | Deploy to Cloudflare Pages; preview builds per branch |
| 25 | 2027-06-07 | Performance pass: Lighthouse, image sizes, bundle check |
| 28 | 2027-06-28 | Accessibility pass: labels, focus, contrast |
| 30 | 2027-07-12 | Project sprint: polish, README, screenshots: SHIP |

Weeks come from the week each skill is scheduled in data/index.json; re-run `build_projects.py` if the schedule changes.

## Skills used

- `SGDf_rbfmFSHlxI-Czzlz` · React (frontend, week 21) · [[Tracks/Frontend/React|React]]
- `NQ95TJCe3E1IwEuBa__D6` · Type Checkers (frontend, week 24) · [[Tracks/Frontend/Type Checkers|Type Checkers]]
- `eghnfG4p7i-EDWfp3CQXC` · Tailwind (frontend, week 12) · [[Tracks/Frontend/Tailwind|Tailwind]]
- `0Awx3zEI5_gYEIrD7IVX6` · Vite (frontend, week 18) · [[Tracks/Frontend/Vite|Vite]]
- `hVQ89f6G0LXEgHIOKHDYq` · Vitest (frontend, week 20) · [[Tracks/Frontend/Vitest|Vitest]]
- `3HgiMfqihjWceSxd6ei8s` · Web APIs (frontend, week 20) · [[Tracks/Frontend/Web APIs|Web APIs]]
- `igg4_hb3XE3vuvY8ufV-4` · Testing (frontend, week 19) · [[Tracks/Frontend/Testing|Testing]]
- `jramLk8FGuaEH4YpHIyZT` · Playwright (frontend, week 20) · [[Tracks/Frontend/Playwright|Playwright]]
- `A1ZUy16cVRYqmHxoCtUb0` · Deployment (frontend, week 25) · [[Tracks/Frontend/Deployment|Deployment]]
- `_Uh-UFNe2wP2TV0x2lKY_` · Cloudflare (frontend, week 25) · [[Tracks/Frontend/Cloudflare|Cloudflare]]
- `dz7_QXoO7X0WmS5xuAhhJ` · Lighthouse (frontend, week 25) · [[Tracks/Frontend/Lighthouse|Lighthouse]]
- `tkbkpvHlWQeOnReanR8J7` · User Stories (web-design, week 11) · [[Tracks/Web Design/User Stories|User Stories]]
- `custom-wireframing` · Wireframing (web-design, week 14) · [[Tracks/Web Design/Wireframing|Wireframing]]

## Definition of done

- [ ] Live URL works on desktop and phone
- [ ] `npm run build` and `npm test` pass on a fresh clone
- [ ] No TypeScript errors in strict mode
- [ ] Every request has visible loading, error (with retry) and empty states
- [ ] Lighthouse Performance and Accessibility >= 90 on mobile
- [ ] README with screenshots, stack and run instructions

## Real-world references

- [Open-Meteo (free weather API, no key)](https://open-meteo.com/): Free API option for non-commercial use.
- [PokeAPI (free, no key)](https://pokeapi.co/): Fun, well-documented free API.
- [public-apis list](https://github.com/public-apis/public-apis): Find other free APIs (filter for 'Auth: No').
- [roadmap.sh Frontend project ideas](https://roadmap.sh/frontend/projects): Graded briefs to compare scope against.

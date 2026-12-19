---
phase: "Phase 2: Backend"
weeks: [31, 60]
status: "idea"
repo: ""
live: ""
kind: "project-brief"
---

# Full-Stack App

**Phase 2: Backend** · weeks 31–60 (2027-07-19 → 2028-02-13) · everything here is free (free tiers marked)

## Pitch

Give the Phase 1 app its own backend: a Node.js + Express REST API with PostgreSQL, user accounts (hashed passwords + JWT), saved data per user and a Redis cache in front of the slow external API calls. The React frontend talks to his API instead of the public API directly, and everything runs locally with Docker and deploys to free tiers.

## Why it matters for the portfolio

Full-stack ownership (schema, auth, API design, tests, deployment) is the difference between 'I can build UIs' and 'I can build products'. As a project manager he can also show proper engineering process here: issues, milestones, PRs, CI and an API spec.

## User stories

- As a visitor, I can sign up and log in with email + password.
- As a logged-in user, my favourites/collections are saved on the server and follow me across devices.
- As a user, repeated searches are fast because results are cached.
- As a developer, I can read the OpenAPI docs and try every endpoint.
- As the owner, I can run the whole stack locally with one command.

## MVP requirements

- [ ] Express API with routes: /auth/register, /auth/login, /me, /favourites (CRUD), /search (proxy)
- [ ] PostgreSQL schema with migrations (users, favourites)
- [ ] Passwords hashed with bcrypt; JWT access token; protected routes
- [ ] Input validation and consistent JSON errors
- [ ] Redis cache (TTL) for /search proxy responses
- [ ] CORS configured for the frontend origin only
- [ ] Integration tests for auth + favourites (Vitest/Jest + Supertest)
- [ ] docker-compose for api + postgres + redis locally
- [ ] Deployed: API on Render free, DB on Neon or Supabase free, Redis on Upstash free; frontend updated to use it

## Stretch goals

- [ ] OpenAPI spec + Swagger UI at /docs
- [ ] Refresh tokens in httpOnly cookies
- [ ] Rate limiting on auth routes
- [ ] GitHub Actions CI: lint, test, build Docker image
- [ ] Structured logging + a /health endpoint and uptime monitoring
- [ ] ORM (Prisma or Drizzle, both free OSS) instead of raw SQL

## Suggested free stack

- Node.js LTS
- Express
- PostgreSQL
- node-postgres or Drizzle/Prisma
- Redis
- bcrypt
- jsonwebtoken
- Zod (validation)
- Vitest/Jest + Supertest
- Docker + docker-compose

## Free hosting

- Render free web service (API; sleeps when idle)
- Neon free tier or Supabase free tier (Postgres)
- Upstash Redis free tier
- Cloudflare Pages (frontend, free)

## Repo structure

```text
full-stack-app/
  api/
    src/
      routes/   auth.ts  favourites.ts  search.ts
      db/       pool.ts  migrations/001_init.sql
      middleware/ auth.ts  errors.ts  validate.ts
      services/ cache.ts  externalApi.ts
      app.ts  server.ts
    tests/      auth.test.ts  favourites.test.ts
    Dockerfile  package.json  .env.example
  web/          (the Phase 1 React app, now calling the API)
  docker-compose.yml
  openapi.yaml  (stretch)
  .github/workflows/ci.yml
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
- [ ] Architecture diagram (frontend -> API -> Postgres/Redis -> external API)
- [ ] Environment variables table
- [ ] API endpoint table

## Milestones (program weeks)

| Week | Starts | Goal |
|---|---|---|
| 34 | 2027-08-09 | Express hello-world API, repo + issues/milestones board |
| 36 | 2027-08-23 | Schema + first migration; Postgres in docker-compose; Neon/Supabase project created |
| 36 | 2027-08-23 | Design the endpoints (resource names, status codes); /favourites CRUD |
| 38 | 2027-09-06 | Write openapi.yaml for the endpoints |
| 39 | 2027-09-13 | Register/login with bcrypt |
| 39 | 2027-09-13 | JWT middleware protecting /me and /favourites |
| 41 | 2027-09-27 | Cache /search with Redis TTL |
| 45 | 2027-10-25 | Lock CORS to the frontend origin; security headers |
| 47 | 2027-11-08 | GitHub Actions: lint + tests on every push |
| 49 | 2027-11-22 | Integration tests for auth + favourites |
| 50 | 2027-11-29 | Dockerfile + docker-compose for the whole stack |
| 52 | 2027-12-13 | Config via env vars; deploy API to Render, DB to Neon/Supabase, Redis to Upstash |
| 58 | 2028-01-24 | /health endpoint, logs, free uptime check |
| 60 | 2028-02-07 | Project sprint: connect the React app, README, diagram: SHIP |

Weeks come from the week each skill is scheduled in data/index.json; re-run `build_projects.py` if the schedule changes.

## Skills used

- `8-lO-v6jCYYoklEJXULxN` · JavaScript (backend, week 34) · [[Tracks/Backend/JavaScript (Pick a Backend Language)|JavaScript]]
- `FihTrMO56kj9jT8O_pO2T` · PostgreSQL (backend, week 36) · [[Tracks/Backend/PostgreSQL|PostgreSQL]]
- `MOLAXgs0CMCT7o84L0EaK` · Migrations (backend, week 36) · [[Tracks/Backend/Migrations|Migrations]]
- `lfNFDZZNdrB0lbEaMtU71` · REST (backend, week 36) · [[Tracks/Backend/REST|REST]]
- `PY9G7KQy8bF6eIdr1ydHf` · Authentication (backend, week 39) · [[Tracks/Backend/Authentication|Authentication]]
- `UxS_mzVUjLigEwKrXnEeB` · JWT (backend, week 39) · [[Tracks/Backend/JWT|JWT]]
- `dlG1bVkDmjI3PEGpkm1xH` · bcrypt (backend, week 44) · [[Tracks/Backend/bcrypt|bcrypt]]
- `g8GjkJAhvnSxXTZks0V1g` · Redis (backend, week 41) · [[Tracks/Backend/Redis (Caching)|Redis]]
- `9cD5ag1L0GqHx4_zxc5JX` · Open API Specs (backend, week 38) · [[Tracks/Backend/Open API Specs|Open API Specs]]
- `LU6WUbkWKbPM1rb2_gEqa` · CORS (backend, week 45) · [[Tracks/Backend/CORS|CORS]]
- `STQQbPa7PE3gbjMdL6P-t` · Testing (backend, week 49) · [[Tracks/Backend/Testing|Testing]]
- `381Kw1IMRv7CJp-Uf--qd` · Integration Testing (backend, week 49) · [[Tracks/Backend/Integration Testing|Integration Testing]]
- `mGfD7HfuP184lFkXZzGjG` · CI / CD (backend, week 47) · [[Tracks/Backend/CI CD|CI / CD]]
- `Z7jp_Juj5PffSxV7UZcBb` · ORMs (backend, week 48) · [[Tracks/Backend/ORMs|ORMs]]
- `31ZlpfIPr9-5vYZqvjUeL` · LXC (backend, week 50) · [[Tracks/Backend/LXC|LXC]]
- `8DmabQJXlrT__COZrDVTV` · Twelve Factor Apps (backend, week 52) · [[Tracks/Backend/Twelve Factor Apps|Twelve Factor Apps]]
- `QvMEEsXh0-rzn5hDGcmEv` · Monitoring (backend, week 58) · [[Tracks/Backend/Monitoring|Monitoring]]

## Definition of done

- [ ] Live frontend uses the live API end to end (sign up, log in, save, reload, still saved)
- [ ] `docker compose up` runs everything locally from a fresh clone
- [ ] Tests pass in CI; badge in README
- [ ] No secrets in the repo (.env.example only); passwords never stored in plain text
- [ ] API returns proper status codes (201, 400, 401, 404, 500) and JSON errors
- [ ] README with architecture diagram, endpoint table and free-tier limits

## Real-world references

- [RealWorld (spec + many example backends)](https://github.com/gothinkster/realworld): Same API spec built in many stacks; compare your design.
- [Full Stack Open](https://fullstackopen.com/en/): Parts 3-4 build almost exactly this (Express, tests, auth).
- [roadmap.sh Backend project ideas](https://roadmap.sh/backend/projects): Smaller backend briefs to warm up with.
- [Render free tier docs](https://docs.render.com/free): Know the free limits (spin-down, Postgres expiry) before deploying.

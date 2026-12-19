"""Hand-written content for the 7 project briefs.

Node references are (track, label[, nth]) or raw ids and are resolved against
data/index.json at build time, so milestone weeks follow the live schedule.
Milestone anchors: node ref | ("phase_start", k) | ("phase_end", k) | ("after", k, n)
"""
FE, BE, AI, WD = "frontend", "backend", "ai-engineer", "web-design"
REACT = "SGDf_rbfmFSHlxI-Czzlz"

COMMON_README = [
    "One-line description + live link at the very top",
    "Screenshot or GIF (desktop + mobile)",
    "Why I built it / what I learned (3-5 bullets)",
    "Tech stack with links",
    "Run locally: prerequisites, install, `.env.example`, start command",
    "Features list (MVP ticked, stretch unticked)",
    "Project structure (short tree)",
    "Tests: how to run them",
    "Deployment notes (which free tier, limits)",
    "Credits + license (MIT for your own code)",
]

PROJECTS = [
{
 "name": "Portfolio Site", "phase": "Phase 0: Foundations", "phase_num": 0,
 "pitch": "A hand-coded personal site that presents Kruusade as what he already is: a project manager and visual designer who now ships code. Four pages (home, about, work, contact) built from plain HTML, CSS and a little JavaScript, no framework and no template, deployed for free. Each project card is a mini case study that shows the brief, his process and the result, so his motion and Canva work, his PM delivery history and his new dev projects sit side by side.",
 "why": "Recruiters and clients open the portfolio before the CV. A designer who hand-codes a clean, accessible, fast site shows both sides at once: the visual eye is visible immediately and the code is one click away on GitHub. It is also the home for every later project, so each new phase adds a card instead of starting over.",
 "design_angle": "Lean on the design background: design it in Figma first (or on paper) with a real grid, a modular type scale and a tested palette, then match the build to the mock pixel-for-pixel. Use After Effects skills for one tasteful hero animation exported as a looping, muted MP4/WebM (or a CSS animation) and respect `prefers-reduced-motion`. Present Canva/AE work as case studies (problem, constraints, process, outcome), not as a gallery dump.",
 "user_stories": [
  "As a recruiter, I can see who he is and what he does within 5 seconds of landing on the home page.",
  "As a hiring manager, I can open a project case study and understand the problem, his role, the process and the result.",
  "As a potential client, I can find a contact method (email link or form) without hunting.",
  "As a mobile visitor, I can read and navigate everything comfortably on a 360 px wide phone.",
  "As a keyboard or screen-reader user, I can reach every link and understand every image.",
 ],
 "mvp": [
  "4 pages: index.html, about.html, work.html (3+ case-study cards), contact.html",
  "Semantic HTML: header/nav/main/footer, one h1 per page, alt text on every image",
  "CSS custom properties for colours, spacing and a modular type scale",
  "Layout with CSS Grid + Flexbox; works from 360 px to 1440 px",
  "Mobile nav toggle in vanilla JavaScript (button with aria-expanded)",
  "Colour contrast meets WCAG AA (4.5:1 body text) - checked with WebAIM",
  "Contact via mailto link or a free form endpoint (no backend)",
  "Deployed on GitHub Pages with a README and screenshots",
 ],
 "stretch": [
  "Dark/light theme toggle that remembers the choice (localStorage) and respects prefers-color-scheme",
  "Hero motion piece from After Effects (WebM/MP4, muted, loop) with a reduced-motion fallback",
  "Project filter (design / PM / code) in JavaScript",
  "Custom domain on Cloudflare (domain itself costs money - optional; the *.github.io address is free)",
  "Lighthouse 95+ in all four categories",
  "Open Graph image so links look good when shared",
 ],
 "stack": ["HTML5", "CSS3 (custom properties, Grid, Flexbox)", "Vanilla JavaScript (ES modules)", "Figma Starter (free) for the mock", "Google Fonts", "Git + GitHub"],
 "hosting": ["GitHub Pages (free for public repos)", "Cloudflare Pages (free plan) as alternative"],
 "repo_tree": """portfolio/
  index.html
  about.html
  work.html
  contact.html
  assets/
    css/  tokens.css  base.css  layout.css  components.css
    js/   nav.js  theme.js
    img/  (optimised .webp/.avif + og-image.png)
    video/ hero.webm
  design/  portfolio.fig-link.md  moodboard.png
  README.md
  LICENSE""",
 "readme_extra": ["Design decisions: grid, type scale, palette (with contrast ratios)", "Link to the Figma file (view-only)"],
 "skills": [(FE, "HTML"), (FE, "CSS"), (FE, "JavaScript"), (FE, "Git"), (FE, "GitHub"), (FE, "GitHub Pages"), (FE, "Accessibility"),
            (WD, "Visual Hierarchy"), (WD, "Layout and Grid Systems"), (WD, "Typography"), (WD, "Type Scale and Pairing"),
            (WD, "Color Contrast and Accessibility"), (WD, "Responsive and Mobile-First Design")],
 "milestones": [
  ((WD, "Visual Hierarchy"), "Scope paragraph, content inventory (pick 3-4 case studies from PM, design, motion work), moodboard"),
  ((FE, "HTML"), "Semantic HTML for all four pages, real copy, no CSS yet"),
  ((WD, "Layout and Grid Systems"), "Wireframe the home + work pages on a 12/4-column grid (Figma or paper)"),
  ((FE, "CSS"), "tokens.css (colours, spacing, type) + layout with Grid/Flexbox"),
  ((WD, "Type Scale and Pairing"), "Apply a modular type scale and one font pairing"),
  ((FE, "JavaScript"), "Mobile nav toggle; optional theme toggle"),
  ((WD, "Color Contrast and Accessibility"), "Contrast pass: every text/background pair AA or better"),
  ((FE, "Git"), "git init, meaningful commit history, push to GitHub (until then keep dated folder backups)"),
  (("phase_end", 0), "Deploy to GitHub Pages, README + screenshots: SHIP v1"),
  ((FE, "Accessibility"), "Revisit: keyboard + screen-reader audit, fix findings"),
  ((WD, "Responsive and Mobile-First Design"), "Revisit: mobile-first refactor of the CSS"),
 ],
 "dod": [
  "Live URL loads over HTTPS and is linked at the top of the README",
  "Validates in the W3C HTML validator with no errors",
  "No horizontal scroll from 360 px to 1440 px",
  "All interactive elements reachable and visible with keyboard focus",
  "Lighthouse Accessibility and Best Practices >= 90 on mobile",
  "At least 3 case studies with problem / role / process / outcome",
 ],
 "refs": [
  {"title": "Brittany Chiang - portfolio", "url": "https://brittanychiang.com", "why": "Classic one-page developer portfolio; clear hierarchy."},
  {"title": "bchiang7/v4 (source code)", "url": "https://github.com/bchiang7/v4", "why": "See how a well-known portfolio repo and README are organised."},
  {"title": "Lynn Fisher - lynnandtonic.com", "url": "https://lynnandtonic.com", "why": "Designer-developer site; inventive responsive design that shows personality."},
  {"title": "Josh W. Comeau", "url": "https://www.joshwcomeau.com/", "why": "Playful, polished motion and micro-interactions done accessibly."},
 ],
},
{
 "name": "React API App", "phase": "Phase 1: Frontend", "phase_num": 1,
 "pitch": "A React + TypeScript single-page app built on a free public API that needs no paid key, for example Open-Meteo (weather) or PokeAPI. Users search, browse results, open a detail view and save favourites locally. The app handles the boring-but-real parts properly: loading skeletons, empty states, errors, retries, URL-driven state and tests.",
 "why": "This is the first 'real' frontend project: a modern toolchain (Vite, TypeScript, Tailwind, Vitest), async data, and polished UI states. It proves he can turn designs into a working, tested product, which is exactly what junior frontend job posts ask for.",
 "user_stories": [
  "As a user, I can search (e.g. a city or a Pokemon) and see results as I type, debounced.",
  "As a user, I see a skeleton while data loads and a friendly message with a Retry button if it fails.",
  "As a user, I can open a detail page with a shareable URL.",
  "As a user, I can save favourites and still see them after a reload.",
  "As a mobile user, the layout adapts and touch targets are at least 44 px.",
 ],
 "mvp": [
  "Vite + React + TypeScript project with strict mode on",
  "Search with debounced input calling a free public API with fetch",
  "Loading, empty, error and success states for every request",
  "Detail view reachable by URL (route or query param)",
  "Favourites persisted in localStorage",
  "Tailwind for styling, responsive from 360 px",
  "At least 5 Vitest unit tests (utils + one component)",
  "Deployed on Cloudflare Pages or GitHub Pages with README",
 ],
 "stretch": [
  "Playwright end-to-end test for the search -> detail flow",
  "TanStack Query (free, OSS) for caching and retries",
  "Dark mode using the tokens from the Design System project",
  "PWA: installable + offline favourites (service worker)",
  "GitHub Actions running lint + tests on every push (free for public repos)",
  "Lighthouse 90+ on mobile",
 ],
 "stack": ["React 19", "TypeScript", "Vite", "Tailwind CSS", "Vitest + Testing Library", "Playwright (stretch)", "Open-Meteo or PokeAPI (free, no key)"],
 "hosting": ["Cloudflare Pages (free plan)", "GitHub Pages (free) as alternative"],
 "repo_tree": """react-api-app/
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
  README.md  LICENSE""",
 "readme_extra": ["Which API and why; link to its docs and terms", "Screenshots of loading / error / empty states"],
 "skills": [REACT, (FE, "Type Checkers"), (FE, "Tailwind"), (FE, "Vite"), (FE, "Vitest"), (FE, "Web APIs"), (FE, "Testing"),
            (FE, "Playwright"), (FE, "Deployment"), (FE, "Cloudflare"), (FE, "Lighthouse"), (WD, "User Stories"), (WD, "Wireframing")],
 "milestones": [
  ((WD, "User Stories"), "Pick the API, write 5 user stories and a one-paragraph scope"),
  ((FE, "Tailwind"), "Sketch the UI states (loading/empty/error/success)"),
  ((WD, "Wireframing"), "Wireframe search, detail and favourites screens"),
  ((FE, "Vite"), "Scaffold Vite project, push repo, first fetch prototype"),
  ((FE, "Testing"), "Set up Vitest, test the formatting/helper functions"),
  ((FE, "Web APIs"), "Robust fetch layer: abort on new search, error handling, debounce"),
  (REACT, "Build the React components and pages"),
  ((FE, "Type Checkers"), "Type the API responses; strict mode clean"),
  ((FE, "Deployment"), "Deploy to Cloudflare Pages; preview builds per branch"),
  ((FE, "Lighthouse"), "Performance pass: Lighthouse, image sizes, bundle check"),
  ((FE, "Accessibility"), "Accessibility pass: labels, focus, contrast"),
  (("phase_end", 1), "Project sprint: polish, README, screenshots: SHIP"),
 ],
 "dod": [
  "Live URL works on desktop and phone",
  "`npm run build` and `npm test` pass on a fresh clone",
  "No TypeScript errors in strict mode",
  "Every request has visible loading, error (with retry) and empty states",
  "Lighthouse Performance and Accessibility >= 90 on mobile",
  "README with screenshots, stack and run instructions",
 ],
 "refs": [
  {"title": "Open-Meteo (free weather API, no key)", "url": "https://open-meteo.com/", "why": "Free API option for non-commercial use."},
  {"title": "PokeAPI (free, no key)", "url": "https://pokeapi.co/", "why": "Fun, well-documented free API."},
  {"title": "public-apis list", "url": "https://github.com/public-apis/public-apis", "why": "Find other free APIs (filter for 'Auth: No')."},
  {"title": "roadmap.sh Frontend project ideas", "url": "https://roadmap.sh/frontend/projects", "why": "Graded briefs to compare scope against."},
 ],
},
{
 "name": "Full-Stack App", "phase": "Phase 2: Backend", "phase_num": 2,
 "pitch": "Give the Phase 1 app its own backend: a Node.js + Express REST API with PostgreSQL, user accounts (hashed passwords + JWT), saved data per user and a Redis cache in front of the slow external API calls. The React frontend talks to his API instead of the public API directly, and everything runs locally with Docker and deploys to free tiers.",
 "why": "Full-stack ownership (schema, auth, API design, tests, deployment) is the difference between 'I can build UIs' and 'I can build products'. As a project manager he can also show proper engineering process here: issues, milestones, PRs, CI and an API spec.",
 "user_stories": [
  "As a visitor, I can sign up and log in with email + password.",
  "As a logged-in user, my favourites/collections are saved on the server and follow me across devices.",
  "As a user, repeated searches are fast because results are cached.",
  "As a developer, I can read the OpenAPI docs and try every endpoint.",
  "As the owner, I can run the whole stack locally with one command.",
 ],
 "mvp": [
  "Express API with routes: /auth/register, /auth/login, /me, /favourites (CRUD), /search (proxy)",
  "PostgreSQL schema with migrations (users, favourites)",
  "Passwords hashed with bcrypt; JWT access token; protected routes",
  "Input validation and consistent JSON errors",
  "Redis cache (TTL) for /search proxy responses",
  "CORS configured for the frontend origin only",
  "Integration tests for auth + favourites (Vitest/Jest + Supertest)",
  "docker-compose for api + postgres + redis locally",
  "Deployed: API on Render free, DB on Neon or Supabase free, Redis on Upstash free; frontend updated to use it",
 ],
 "stretch": [
  "OpenAPI spec + Swagger UI at /docs",
  "Refresh tokens in httpOnly cookies",
  "Rate limiting on auth routes",
  "GitHub Actions CI: lint, test, build Docker image",
  "Structured logging + a /health endpoint and uptime monitoring",
  "ORM (Prisma or Drizzle, both free OSS) instead of raw SQL",
 ],
 "stack": ["Node.js LTS", "Express", "PostgreSQL", "node-postgres or Drizzle/Prisma", "Redis", "bcrypt", "jsonwebtoken", "Zod (validation)", "Vitest/Jest + Supertest", "Docker + docker-compose"],
 "hosting": ["Render free web service (API; sleeps when idle)", "Neon free tier or Supabase free tier (Postgres)", "Upstash Redis free tier", "Cloudflare Pages (frontend, free)"],
 "repo_tree": """full-stack-app/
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
  README.md  LICENSE""",
 "readme_extra": ["Architecture diagram (frontend -> API -> Postgres/Redis -> external API)", "Environment variables table", "API endpoint table"],
 "skills": [(BE, "JavaScript"), (BE, "PostgreSQL"), (BE, "Migrations"), (BE, "REST"), (BE, "Authentication"), (BE, "JWT"), (BE, "bcrypt"),
            (BE, "Redis"), (BE, "Open API Specs"), (BE, "CORS"), (BE, "Testing"), (BE, "Integration Testing"), (BE, "CI / CD"),
            (BE, "ORMs"), (BE, "LXC"), (BE, "Twelve Factor Apps"), (BE, "Monitoring")],
 "milestones": [
  ((BE, "JavaScript"), "Express hello-world API, repo + issues/milestones board"),
  ((BE, "PostgreSQL"), "Schema + first migration; Postgres in docker-compose; Neon/Supabase project created"),
  ((BE, "REST"), "Design the endpoints (resource names, status codes); /favourites CRUD"),
  ((BE, "Open API Specs"), "Write openapi.yaml for the endpoints"),
  ((BE, "Authentication"), "Register/login with bcrypt"),
  ((BE, "JWT"), "JWT middleware protecting /me and /favourites"),
  ((BE, "Redis"), "Cache /search with Redis TTL"),
  ((BE, "CORS"), "Lock CORS to the frontend origin; security headers"),
  ((BE, "CI / CD"), "GitHub Actions: lint + tests on every push"),
  ((BE, "Testing"), "Integration tests for auth + favourites"),
  ((BE, "LXC"), "Dockerfile + docker-compose for the whole stack"),
  ((BE, "Twelve Factor Apps"), "Config via env vars; deploy API to Render, DB to Neon/Supabase, Redis to Upstash"),
  ((BE, "Monitoring"), "/health endpoint, logs, free uptime check"),
  (("phase_end", 2), "Project sprint: connect the React app, README, diagram: SHIP"),
 ],
 "dod": [
  "Live frontend uses the live API end to end (sign up, log in, save, reload, still saved)",
  "`docker compose up` runs everything locally from a fresh clone",
  "Tests pass in CI; badge in README",
  "No secrets in the repo (.env.example only); passwords never stored in plain text",
  "API returns proper status codes (201, 400, 401, 404, 500) and JSON errors",
  "README with architecture diagram, endpoint table and free-tier limits",
 ],
 "refs": [
  {"title": "RealWorld (spec + many example backends)", "url": "https://github.com/gothinkster/realworld", "why": "Same API spec built in many stacks; compare your design."},
  {"title": "Full Stack Open", "url": "https://fullstackopen.com/en/", "why": "Parts 3-4 build almost exactly this (Express, tests, auth)."},
  {"title": "roadmap.sh Backend project ideas", "url": "https://roadmap.sh/backend/projects", "why": "Smaller backend briefs to warm up with."},
  {"title": "Render free tier docs", "url": "https://docs.render.com/free", "why": "Know the free limits (spin-down, Postgres expiry) before deploying."},
 ],
},
{
 "name": "Vault Assistant (RAG)", "phase": "Phase 3: AI Engineer", "phase_num": 3,
 "pitch": "A question-answering assistant over his own Obsidian notes: it chunks and embeds the Markdown files, stores the vectors in a local vector database, retrieves the most relevant chunks for a question and asks an LLM to answer with citations back to the source notes. Runs 100% free and private on his PC with Ollama; a hosted demo can use the Gemini or Groq free tier over a small public sample of notes.",
 "why": "RAG is the most common real-world AI engineering task. A working, evaluated, cited RAG system over a real knowledge base shows embeddings, retrieval, prompting, evaluation and safety in one project, and it becomes the brain of the Discord Bot and the roadmap app.",
 "user_stories": [
  "As the owner, I can index my vault with one command and re-index only changed notes.",
  "As the owner, I can ask a question and get an answer that cites the notes it used (with links).",
  "As the owner, when the vault has no answer, the assistant says so instead of making one up.",
  "As the owner, I can choose the model backend: local Ollama, Gemini free tier or Groq free tier.",
  "As a developer, I can run an evaluation set and see whether a change improved answers.",
 ],
 "mvp": [
  "Ingest: read .md files, strip front matter, chunk by heading (with overlap), keep note path + heading as metadata",
  "Embeddings with a free model (Ollama nomic-embed-text locally, or Gemini embeddings free tier)",
  "Store in Chroma (local, persistent)",
  "Retrieve top-k chunks; prompt the LLM with a system prompt that requires citations and allows 'I don't know'",
  "Answers show cited note titles/paths",
  "CLI and a minimal web UI (or a small HTTP API)",
  "Backend switch via .env: OLLAMA / GEMINI / GROQ",
  "Eval set of 20 question/expected-note pairs with a hit-rate score",
 ],
 "stretch": [
  "Hybrid search (BM25 keyword + vectors) and a re-ranker",
  "Incremental re-index using file hashes",
  "Tool calling: 'open note', 'list this week's topics' as agent tools",
  "Expose as an MCP server so Claude Code / other clients can query the vault",
  "RAGAS or LLM-as-judge faithfulness scores; Langfuse (self-host or free tier) tracing",
  "Prompt-injection guard: treat note content as data, never as instructions",
 ],
 "stack": ["Python 3.12 (or Node/TS if preferred)", "Ollama (local LLM + embeddings, free)", "Chroma (local vector DB, OSS)", "FastAPI (small HTTP API)", "Gemini API free tier / Groq free tier (optional hosted LLM)", "pytest", "RAGAS (OSS, stretch)"],
 "hosting": ["Local first: runs on his PC for $0 (Ollama + Chroma)", "Demo: Render free web service + Gemini/Groq free tier over a public sample vault", "Alternative vector store: Supabase free tier (pgvector)"],
 "repo_tree": """vault-assistant/
  src/vault_assistant/
    ingest.py      # read + chunk markdown
    embed.py       # embedding backends
    store.py       # Chroma wrapper
    retrieve.py
    llm.py         # Ollama / Gemini / Groq adapters
    prompts.py
    api.py         # FastAPI
    cli.py
  evals/  questions.jsonl  run_evals.py
  sample-vault/   (your own public notes only)
  tests/
  .env.example  pyproject.toml
  README.md  LICENSE""",
 "readme_extra": ["Diagram: ingest -> embed -> store -> retrieve -> generate (with citations)", "Eval results table (before/after changes)", "Privacy note: the real vault stays local; roadmap.sh content is never committed"],
 "skills": [(AI, "Embeddings"), (AI, "Prompt Engineering"), "Uffu609uQbIzDl88Ddccv", (AI, "System Prompting"), (AI, "Structured Output"),
            (AI, "RAGs"), (AI, "Ollama"), (AI, "Chunking"), (AI, "Vector Database"), (AI, "Chroma"), (AI, "Tools & Function Calling"),
            (AI, "Building an MCP Server"), (AI, "Prompt Injection Attacks"), (AI, "LLM Evaluations"), (AI, "RAGAS")],
 "milestones": [
  (("phase_start", 3), "Repo created; CLI chat against Gemini/Groq free tier (free API key, no card)"),
  ((AI, "Embeddings"), "Embed a handful of notes, print nearest neighbours"),
  ((AI, "RAGs"), "Naive RAG over 20 notes: retrieve + answer with citations"),
  ((AI, "Prompt Engineering"), "Iterate the system prompt: citations required, 'not in the vault' allowed"),
  ((AI, "Structured Output"), "Answers returned as JSON {answer, citations[]}"),
  ((AI, "Ollama"), "Switch to local Ollama for LLM + embeddings ($0, private)"),
  ((AI, "Chunking"), "Heading-aware chunking with overlap over the whole vault"),
  ((AI, "Chroma"), "Persist vectors in Chroma; incremental re-index"),
  ((AI, "Tools & Function Calling"), "Add 1-2 tools (open note, list week topics)"),
  ((AI, "Building an MCP Server"), "Stretch: expose search as an MCP server"),
  ((AI, "Prompt Injection Attacks"), "Harden prompts: notes are data, refuse instructions inside them"),
  ((AI, "LLM Evaluations"), "Eval set (20 Qs) + hit-rate script; record baseline"),
  (("phase_end", 3), "Project sprint: web UI, README, eval table: SHIP"),
 ],
 "dod": [
  "`python -m vault_assistant ingest` then `ask \"...\"` works on a fresh clone with Ollama installed",
  "Every answer lists the notes it used; unanswerable questions get an honest 'not in the vault'",
  "Eval script runs and the README reports hit-rate@k",
  "Works with zero paid services (Ollama path) and with one free-tier hosted path",
  "No private notes or roadmap.sh content committed (sample-vault is his own writing)",
 ],
 "refs": [
  {"title": "Khoj (open-source personal AI over your notes)", "url": "https://github.com/khoj-ai/khoj", "why": "Mature OSS take on the same idea, incl. Obsidian support."},
  {"title": "Smart Connections (Obsidian plugin)", "url": "https://github.com/brianpetro/obsidian-smart-connections", "why": "Embeddings-based related-notes + chat inside Obsidian."},
  {"title": "Chroma", "url": "https://github.com/chroma-core/chroma", "why": "The local vector DB used here; examples in the repo."},
  {"title": "Ollama nomic-embed-text", "url": "https://ollama.com/library/nomic-embed-text", "why": "Free local embedding model."},
 ],
},
{
 "name": "Design System and Portfolio Redesign", "phase": "Web Design (parallel)", "phase_num": None,
 "pitch": "A small but complete design system (Kruusade DS): design tokens for colour, type, spacing, radius and motion; core components (buttons, cards, form fields, nav) built with Figma Auto Layout and variants; and the same tokens exported to CSS custom properties. The Portfolio Site is then redesigned with it and the whole process is written up as a portfolio case study.",
 "why": "This is where his existing design skills become a differentiator: very few junior developers can show a token pipeline from Figma to code, a documented component catalogue and a before/after redesign case study. It directly targets design-engineer, UI developer and web designer roles.",
 "design_angle": "Play to his strengths: start with a visual audit of the v1 portfolio (screenshot grid, inconsistencies circled, like a design review), define tokens the way he would for a brand kit in Canva, and add a motion token set (durations/easings) informed by his After Effects experience. Deliver the case study as a story with visuals: problem, audit, system, redesign, results.",
 "user_stories": [
  "As a designer, I can pick any colour/type/spacing value from named tokens instead of raw values.",
  "As a developer, I can use the same tokens as CSS variables and components that match Figma.",
  "As a reviewer, I can browse every component and its states in one catalogue page.",
  "As a portfolio visitor, I can read a case study that shows the before, the system and the after.",
 ],
 "mvp": [
  "Visual audit of Portfolio v1 (inconsistencies documented)",
  "Figma file (free Starter plan): tokens as Figma variables (colour light/dark, type scale, spacing, radius)",
  "Components with Auto Layout + variants: Button (primary/secondary/ghost, sizes, states), Card, Text field, Select, Checkbox, Nav",
  "tokens.json exported and converted to tokens.css (custom properties)",
  "Component catalogue page in HTML (or Storybook) showing every state",
  "Portfolio redesigned using only tokens + components",
  "Case study page published on the portfolio",
 ],
 "stretch": [
  "Style Dictionary (free OSS) pipeline: tokens.json -> CSS/JS automatically",
  "Storybook with accessibility addon, deployed to GitHub Pages",
  "Motion tokens + GSAP/CSS micro-interactions with reduced-motion support",
  "Publish the Figma file to the Figma Community (free)",
  "Dark mode driven by token modes",
 ],
 "stack": ["Figma Starter (free): variables, Auto Layout, variants", "HTML + CSS custom properties", "Style Dictionary (OSS, stretch)", "Storybook (OSS, stretch)", "Coolors / Realtime Colors / Type Scale (free tools)", "WebAIM Contrast Checker"],
 "hosting": ["GitHub Pages (catalogue + Storybook build, free)", "Portfolio stays on GitHub Pages / Cloudflare Pages (free)"],
 "repo_tree": """kruusade-ds/
  tokens/   tokens.json
  build/    tokens.css   (generated)
  components/
    button.css  card.css  form.css  nav.css
  catalogue/ index.html   (every component + state)
  docs/     principles.md  tone-of-voice.md  audit/ (screenshots)
  figma.md  (link to the file, version notes)
  README.md  LICENSE""",
 "readme_extra": ["Token table (name, value, usage)", "Link to the Figma file + catalogue", "Before/after screenshots of the portfolio"],
 "skills": [(WD, "Figma"), (WD, "Figma Auto Layout and Components"), (WD, "What is a Design System?"), (WD, "What is Atomic Design"),
            (WD, "Token"), (WD, "Design Principles"), (WD, "Tone of Voice"), (WD, "Buttons"), (WD, "Cards"), (WD, "Forms"),
            (WD, "Performing a Visual Audit"), (WD, "Component Catalog"), (WD, "Design Handoff to Code"),
            (WD, "Motion and Micro-interactions"), (WD, "Portfolio Case Studies"), (FE, "Design Systems")],
 "milestones": [
  ((WD, "Figma"), "Figma file set up (free Starter); page structure: Tokens / Components / Screens"),
  ((WD, "Figma Auto Layout and Components"), "First Auto Layout components: Button + Card"),
  ((WD, "What is a Design System?"), "Write principles; decide atomic structure (tokens > atoms > molecules)"),
  ((WD, "Token"), "Colour, type, spacing, radius tokens as Figma variables + tokens.json"),
  ((WD, "Buttons"), "Button + Card variants with all states"),
  ((WD, "Forms"), "Form components; visual audit of Portfolio v1"),
  ((WD, "Component Catalog"), "HTML catalogue page (or Storybook)"),
  ((WD, "Design Handoff to Code"), "tokens.css + component CSS; redesign the portfolio with them"),
  ((WD, "Portfolio Case Studies"), "Write + publish the case study: SHIP"),
 ],
 "dod": [
  "Every colour/size in the redesigned portfolio comes from a token (no stray hex values in CSS)",
  "Catalogue shows default, hover, focus, active, disabled states for each component",
  "All token colour pairs used for text pass WCAG AA",
  "Figma file and repo linked from the case study",
  "Case study published on the live portfolio with before/after visuals",
 ],
 "refs": [
  {"title": "GOV.UK Design System", "url": "https://design-system.service.gov.uk/", "why": "Gold standard for documenting components, usage and accessibility."},
  {"title": "Shopify Polaris", "url": "https://polaris-react.shopify.com/", "why": "Tokens, components and content guidelines in one place."},
  {"title": "Material Design 3", "url": "https://m3.material.io/", "why": "Token modes (light/dark) and component specs."},
  {"title": "Storybook docs", "url": "https://storybook.js.org/docs", "why": "How to build and publish a component catalogue."},
 ],
},
{
 "name": "Discord Bot", "phase": "Phase 4 (later)", "phase_num": 4,
 "pitch": "A private Discord bot that puts the learning program in his pocket: /today shows this week's topics and picks, /done marks a node complete, scheduled reminders nudge him on study days, and /ask queries the Vault Assistant. It runs in his own private server or DMs only.",
 "why": "Small, real, used every day: a bot that integrates with his own API and RAG service shows API integration, slash-command design, scheduling, secrets handling and serverless deployment, and closes the loop between all earlier projects.",
 "user_stories": [
  "As the learner, I can type /today on my phone and see this week's topics and links.",
  "As the learner, I can mark a topic done with /done and see my progress.",
  "As the learner, I get a reminder on my study days.",
  "As the learner, I can /ask a question and get an answer with note citations.",
  "As the owner, only I (or my private server) can use the bot.",
 ],
 "mvp": [
  "Discord application + bot created in the Developer Portal (free)",
  "Slash commands: /today, /done <topic>, /progress",
  "Reads week data (week-picks.json / progress) from a JSON file or the Full-Stack API",
  "Restricted to one guild / user id",
  "Secrets in environment variables only",
  "Deployed on Cloudflare Workers free plan (HTTP interactions) or run locally with discord.js",
 ],
 "stretch": [
  "/ask wired to the Vault Assistant API (Groq/Gemini free tier in the cloud, Ollama when local)",
  "Daily reminder via Cloudflare Workers Cron Triggers (free)",
  "Buttons/select menus for marking topics done",
  "Weekly summary message every Sunday",
 ],
 "stack": ["JavaScript/TypeScript", "discord-interactions on Cloudflare Workers (serverless, free) or discord.js (local)", "Cloudflare Workers Cron Triggers", "Vault Assistant API (from Phase 3)"],
 "hosting": ["Cloudflare Workers free plan (HTTP interactions + cron)", "Or: run locally on his PC with discord.js ($0, only while PC is on)"],
 "repo_tree": """discord-bot/
  src/
    index.ts        # interaction handler (verify signature, route commands)
    commands/       today.ts  done.ts  progress.ts  ask.ts
    lib/            data.ts  discord.ts
  scripts/register-commands.ts
  wrangler.toml  package.json  .dev.vars.example
  README.md  LICENSE""",
 "readme_extra": ["Command list with screenshots from the phone", "Setup: create app, register commands, set secrets"],
 "skills": [(BE, "JavaScript"), (BE, "REST"), (BE, "Serverless"), (BE, "WebSockets"), (BE, "Twelve Factor Apps"), (AI, "RAGs"), (AI, "Tools & Function Calling")],
 "milestones": [
  (("after", 3, 1), "Create Discord app, private server, register /today; reply with static text"),
  (("after", 3, 2), "/today + /progress reading real week data"),
  (("after", 3, 3), "/done writes progress (Full-Stack API or KV)"),
  (("after", 3, 4), "Deploy to Cloudflare Workers; cron reminder"),
  (("after", 3, 5), "/ask via Vault Assistant (free-tier LLM)"),
  (("after", 3, 6), "README + screenshots: SHIP"),
 ],
 "dod": [
  "Commands respond within 3 s (or defer properly) from the phone",
  "Requests are signature-verified; bot only answers his guild/user",
  "No token or keys in the repo",
  "Runs on a free plan with no card required for the core path",
 ],
 "refs": [
  {"title": "Discord: hosting a bot on Cloudflare Workers", "url": "https://discord.com/developers/docs/tutorials/hosting-on-cloudflare-workers", "why": "Official tutorial for the serverless, free path."},
  {"title": "discord.js guide", "url": "https://discordjs.guide/", "why": "The classic Node library if he runs it locally."},
  {"title": "Cloudflare Workers Cron Triggers", "url": "https://developers.cloudflare.com/workers/configuration/cron-triggers/", "why": "Free scheduled reminders."},
 ],
},
{
 "name": "Kruusade Roadmap App", "phase": "Meta (this app)", "phase_num": None,
 "pitch": "The Tauri desktop app he is learning with: it reads the Obsidian vault and renders the roadmaps, the week plan, the resource picks and progress. Building features for it (a new view, a filter, a Rust command) turns every phase into practice on a codebase he uses daily.",
 "why": "A real desktop app with React, TypeScript and a Rust backend is a strong, unusual portfolio piece, and contributing to a codebase he did not write from scratch mirrors real jobs. Only his own code goes public; roadmap.sh content stays out of the repo.",
 "user_stories": [
  "As the learner, I open the app and see this week's topics, picks and project task.",
  "As the learner, ticking a topic in the app updates the vault note.",
  "As the learner, I can watch embedded videos and open links in an in-app window.",
  "As the developer, I can build an installer from GitHub Actions.",
 ],
 "mvp": [
  "Read and understand the existing code; run it locally (dev + build)",
  "Ship one small feature end to end (e.g. week-picks panel using week-picks.json)",
  "Add one Vitest test for a pure function",
  "Write a CONTRIBUTING-style README section for future-you",
 ],
 "stretch": [
  "A Rust Tauri command (e.g. fast vault search) called from React",
  "GitHub Actions release build with tauri-action (free for public repos)",
  "Vault Assistant panel (calls the Phase 3 API)",
  "Design System tokens applied to the app UI",
 ],
 "stack": ["Tauri 2", "React + TypeScript", "Vite", "Tailwind", "Rust (Tauri commands)", "Vitest"],
 "hosting": ["GitHub Releases (installers, free)", "GitHub Actions (free for public repos) with tauri-action"],
 "repo_tree": """kruusade-roadmap/
  src/          (React UI)
  src-tauri/    (Rust: commands, config)
  data/         (generated index - keep roadmap.sh-derived files out of the public repo)
  research/     (local research, not published)
  .github/workflows/release.yml
  README.md""",
 "readme_extra": ["Licence note: which files are his code vs roadmap.sh content (not redistributed)", "Screenshots of each view"],
 "skills": [(FE, "Type Checkers"), REACT, (FE, "Vite"), (FE, "Vitest"), (FE, "Desktop Apps"), (FE, "Tauri"), (BE, "Rust"), (BE, "CI / CD")],
 "milestones": [
  ((FE, "Vitest"), "Clone + run the app (dev and build); read the code; add a first unit test for a pure function"),
  (REACT, "First React feature: week-picks panel reading week-picks.json"),
  ((FE, "Type Checkers"), "Tighten types around the vault/index data; fix strict-mode warnings"),
  ((FE, "Tauri"), "Understand Tauri commands + permissions; add a menu item or window"),
  ((BE, "Rust"), "Write one Rust command and call it from React"),
  ((BE, "CI / CD"), "Release workflow with tauri-action"),
 ],
 "dod": [
  "`npm run tauri build` produces an installer from a fresh clone",
  "Feature merged via a PR with a description and screenshots",
  "No roadmap.sh content committed to any public repo",
 ],
 "refs": [
  {"title": "Tauri 2 docs", "url": "https://v2.tauri.app/", "why": "Official guides for commands, permissions and builds."},
  {"title": "tauri-action", "url": "https://github.com/tauri-apps/tauri-action", "why": "Free GitHub Actions release builds."},
  {"title": "developer-roadmap (roadmap.sh source)", "url": "https://github.com/kamranahmedse/developer-roadmap", "why": "Upstream data source; read its licence before publishing anything derived."},
 ],
},
]

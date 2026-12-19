---
phase: "Phase 3: AI Engineer"
weeks: [61, 85]
status: "idea"
repo: ""
live: ""
kind: "project-brief"
---

# Vault Assistant (RAG)

**Phase 3: AI Engineer** · weeks 61–85 (2028-02-14 → 2028-08-06) · everything here is free (free tiers marked)

## Pitch

A question-answering assistant over his own Obsidian notes: it chunks and embeds the Markdown files, stores the vectors in a local vector database, retrieves the most relevant chunks for a question and asks an LLM to answer with citations back to the source notes. Runs 100% free and private on his PC with Ollama; a hosted demo can use the Gemini or Groq free tier over a small public sample of notes.

## Why it matters for the portfolio

RAG is the most common real-world AI engineering task. A working, evaluated, cited RAG system over a real knowledge base shows embeddings, retrieval, prompting, evaluation and safety in one project, and it becomes the brain of the Discord Bot and the roadmap app.

## User stories

- As the owner, I can index my vault with one command and re-index only changed notes.
- As the owner, I can ask a question and get an answer that cites the notes it used (with links).
- As the owner, when the vault has no answer, the assistant says so instead of making one up.
- As the owner, I can choose the model backend: local Ollama, Gemini free tier or Groq free tier.
- As a developer, I can run an evaluation set and see whether a change improved answers.

## MVP requirements

- [ ] Ingest: read .md files, strip front matter, chunk by heading (with overlap), keep note path + heading as metadata
- [ ] Embeddings with a free model (Ollama nomic-embed-text locally, or Gemini embeddings free tier)
- [ ] Store in Chroma (local, persistent)
- [ ] Retrieve top-k chunks; prompt the LLM with a system prompt that requires citations and allows 'I don't know'
- [ ] Answers show cited note titles/paths
- [ ] CLI and a minimal web UI (or a small HTTP API)
- [ ] Backend switch via .env: OLLAMA / GEMINI / GROQ
- [ ] Eval set of 20 question/expected-note pairs with a hit-rate score

## Stretch goals

- [ ] Hybrid search (BM25 keyword + vectors) and a re-ranker
- [ ] Incremental re-index using file hashes
- [ ] Tool calling: 'open note', 'list this week's topics' as agent tools
- [ ] Expose as an MCP server so Claude Code / other clients can query the vault
- [ ] RAGAS or LLM-as-judge faithfulness scores; Langfuse (self-host or free tier) tracing
- [ ] Prompt-injection guard: treat note content as data, never as instructions

## Suggested free stack

- Python 3.12 (or Node/TS if preferred)
- Ollama (local LLM + embeddings, free)
- Chroma (local vector DB, OSS)
- FastAPI (small HTTP API)
- Gemini API free tier / Groq free tier (optional hosted LLM)
- pytest
- RAGAS (OSS, stretch)

## Free hosting

- Local first: runs on his PC for $0 (Ollama + Chroma)
- Demo: Render free web service + Gemini/Groq free tier over a public sample vault
- Alternative vector store: Supabase free tier (pgvector)

## Repo structure

```text
vault-assistant/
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
- [ ] Diagram: ingest -> embed -> store -> retrieve -> generate (with citations)
- [ ] Eval results table (before/after changes)
- [ ] Privacy note: the real vault stays local; roadmap.sh content is never committed

## Milestones (program weeks)

| Week | Starts | Goal |
|---|---|---|
| 61 | 2028-02-14 | Repo created; CLI chat against Gemini/Groq free tier (free API key, no card) |
| 62 | 2028-02-21 | Embed a handful of notes, print nearest neighbours |
| 63 | 2028-02-28 | Naive RAG over 20 notes: retrieve + answer with citations |
| 64 | 2028-03-06 | Iterate the system prompt: citations required, 'not in the vault' allowed |
| 67 | 2028-03-27 | Answers returned as JSON {answer, citations[]} |
| 71 | 2028-04-24 | Switch to local Ollama for LLM + embeddings ($0, private) |
| 73 | 2028-05-08 | Persist vectors in Chroma; incremental re-index |
| 75 | 2028-05-22 | Heading-aware chunking with overlap over the whole vault |
| 76 | 2028-05-29 | Add 1-2 tools (open note, list week topics) |
| 78 | 2028-06-12 | Harden prompts: notes are data, refuse instructions inside them |
| 79 | 2028-06-19 | Stretch: expose search as an MCP server |
| 81 | 2028-07-03 | Eval set (20 Qs) + hit-rate script; record baseline |
| 85 | 2028-07-31 | Project sprint: web UI, README, eval table: SHIP |

Weeks come from the week each skill is scheduled in data/index.json; re-run `build_projects.py` if the schedule changes.

## Skills used

- `XyEp6jnBSpCxMGwALnYfT` · Embeddings (ai-engineer, week 62) · [[Tracks/AI Engineer/Embeddings|Embeddings]]
- `VjXmSCdzi2ACv-W85Sy9D` · Prompt Engineering (ai-engineer, week 64) · [[Tracks/AI Engineer/Prompt Engineering (How LLMs Work)|Prompt Engineering]]
- `Uffu609uQbIzDl88Ddccv` · AI Agents (ai-engineer, week 62) · [[Tracks/AI Engineer/AI Agents (How LLMs Work)|AI Agents]]
- `S46Vaq8hYq6Ee1Id_-fSQ` · System Prompting (ai-engineer, week 65) · [[Tracks/AI Engineer/System Prompting|System Prompting]]
- `zqhmLzHsmDlrTFVHzhq6-` · Structured Output (ai-engineer, week 67) · [[Tracks/AI Engineer/Structured Output|Structured Output]]
- `IX1BJWGwGmB4L063g0Frf` · RAGs (ai-engineer, week 63) · [[Tracks/AI Engineer/RAGs|RAGs]]
- `rTT2UnvqFO3GH6ThPLEjO` · Ollama (ai-engineer, week 71) · [[Tracks/AI Engineer/Ollama|Ollama]]
- `mX987wiZF7p3V_gExrPeX` · Chunking (ai-engineer, week 75) · [[Tracks/AI Engineer/Chunking|Chunking]]
- `zZA1FBhf1y4kCoUZ-hM4H` · Vector Database (ai-engineer, week 75) · [[Tracks/AI Engineer/Vector Database|Vector Database]]
- `dSd2C9lNl-ymmCRT9_ZC3` · Chroma (ai-engineer, week 73) · [[Tracks/AI Engineer/Chroma|Chroma]]
- `eOqCBgBTKM8CmY3nsWjre` · Tools & Function Calling (ai-engineer, week 76) · [[Tracks/AI Engineer/Tools & Function Calling|Tools & Function Calling]]
- `oLGfKjcqBzJ3vd6Cg-T1B` · Building an MCP Server (ai-engineer, week 79) · [[Tracks/AI Engineer/Building an MCP Server|Building an MCP Server]]
- `cUyLT6ctYQ1pgmodCKREq` · Prompt Injection Attacks (ai-engineer, week 78) · [[Tracks/AI Engineer/Prompt Injection Attacks|Prompt Injection Attacks]]
- `FJ3ZwbTdiFyebrFi96tnz` · LLM Evaluations (ai-engineer, week 81) · [[Tracks/AI Engineer/LLM Evaluations|LLM Evaluations]]
- `CZ_-PSDzzSrSon5XdzLen` · RAGAS (ai-engineer, week 83) · [[Tracks/AI Engineer/RAGAS|RAGAS]]

## Definition of done

- [ ] `python -m vault_assistant ingest` then `ask "..."` works on a fresh clone with Ollama installed
- [ ] Every answer lists the notes it used; unanswerable questions get an honest 'not in the vault'
- [ ] Eval script runs and the README reports hit-rate@k
- [ ] Works with zero paid services (Ollama path) and with one free-tier hosted path
- [ ] No private notes or roadmap.sh content committed (sample-vault is his own writing)

## Real-world references

- [Khoj (open-source personal AI over your notes)](https://github.com/khoj-ai/khoj): Mature OSS take on the same idea, incl. Obsidian support.
- [Smart Connections (Obsidian plugin)](https://github.com/brianpetro/obsidian-smart-connections): Embeddings-based related-notes + chat inside Obsidian.
- [Chroma](https://github.com/chroma-core/chroma): The local vector DB used here; examples in the repo.
- [Ollama nomic-embed-text](https://ollama.com/library/nomic-embed-text): Free local embedding model.

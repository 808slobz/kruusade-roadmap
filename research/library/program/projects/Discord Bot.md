---
phase: "Phase 4 (later)"
weeks: [86, 91]
status: "idea"
repo: ""
live: ""
kind: "project-brief"
---

# Discord Bot

**Phase 4 (later)** · weeks 86–91 · everything here is free (free tiers marked)

## Pitch

A private Discord bot that puts the learning program in his pocket: /today shows this week's topics and picks, /done marks a node complete, scheduled reminders nudge him on study days, and /ask queries the Vault Assistant. It runs in his own private server or DMs only.

## Why it matters for the portfolio

Small, real, used every day: a bot that integrates with his own API and RAG service shows API integration, slash-command design, scheduling, secrets handling and serverless deployment, and closes the loop between all earlier projects.

## User stories

- As the learner, I can type /today on my phone and see this week's topics and links.
- As the learner, I can mark a topic done with /done and see my progress.
- As the learner, I get a reminder on my study days.
- As the learner, I can /ask a question and get an answer with note citations.
- As the owner, only I (or my private server) can use the bot.

## MVP requirements

- [ ] Discord application + bot created in the Developer Portal (free)
- [ ] Slash commands: /today, /done <topic>, /progress
- [ ] Reads week data (week-picks.json / progress) from a JSON file or the Full-Stack API
- [ ] Restricted to one guild / user id
- [ ] Secrets in environment variables only
- [ ] Deployed on Cloudflare Workers free plan (HTTP interactions) or run locally with discord.js

## Stretch goals

- [ ] /ask wired to the Vault Assistant API (Groq/Gemini free tier in the cloud, Ollama when local)
- [ ] Daily reminder via Cloudflare Workers Cron Triggers (free)
- [ ] Buttons/select menus for marking topics done
- [ ] Weekly summary message every Sunday

## Suggested free stack

- JavaScript/TypeScript
- discord-interactions on Cloudflare Workers (serverless, free) or discord.js (local)
- Cloudflare Workers Cron Triggers
- Vault Assistant API (from Phase 3)

## Free hosting

- Cloudflare Workers free plan (HTTP interactions + cron)
- Or: run locally on his PC with discord.js ($0, only while PC is on)

## Repo structure

```text
discord-bot/
  src/
    index.ts        # interaction handler (verify signature, route commands)
    commands/       today.ts  done.ts  progress.ts  ask.ts
    lib/            data.ts  discord.ts
  scripts/register-commands.ts
  wrangler.toml  package.json  .dev.vars.example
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
- [ ] Command list with screenshots from the phone
- [ ] Setup: create app, register commands, set secrets

## Milestones (program weeks)

| Week | Starts | Goal |
|---|---|---|
| 86 | after the scheduled program | Create Discord app, private server, register /today; reply with static text |
| 87 | after the scheduled program | /today + /progress reading real week data |
| 88 | after the scheduled program | /done writes progress (Full-Stack API or KV) |
| 89 | after the scheduled program | Deploy to Cloudflare Workers; cron reminder |
| 90 | after the scheduled program | /ask via Vault Assistant (free-tier LLM) |
| 91 | after the scheduled program | README + screenshots: SHIP |

Weeks come from the week each skill is scheduled in data/index.json; re-run `build_projects.py` if the schedule changes.

## Skills used

- `8-lO-v6jCYYoklEJXULxN` · JavaScript (backend, week 34) · [[Tracks/Backend/JavaScript (Pick a Backend Language)|JavaScript]]
- `lfNFDZZNdrB0lbEaMtU71` · REST (backend, week 36) · [[Tracks/Backend/REST|REST]]
- `nkmIv3dNwre4yrULMgTh3` · Serverless (backend, week 51) · [[Tracks/Backend/Serverless|Serverless]]
- `sVuIdAe08IWJVqAt4z-ag` · WebSockets (backend, week 53) · [[Tracks/Backend/WebSockets|WebSockets]]
- `8DmabQJXlrT__COZrDVTV` · Twelve Factor Apps (backend, week 52) · [[Tracks/Backend/Twelve Factor Apps|Twelve Factor Apps]]
- `IX1BJWGwGmB4L063g0Frf` · RAGs (ai-engineer, week 63) · [[Tracks/AI Engineer/RAGs|RAGs]]
- `eOqCBgBTKM8CmY3nsWjre` · Tools & Function Calling (ai-engineer, week 76) · [[Tracks/AI Engineer/Tools & Function Calling|Tools & Function Calling]]

## Definition of done

- [ ] Commands respond within 3 s (or defer properly) from the phone
- [ ] Requests are signature-verified; bot only answers his guild/user
- [ ] No token or keys in the repo
- [ ] Runs on a free plan with no card required for the core path

## Real-world references

- [Discord: hosting a bot on Cloudflare Workers](https://discord.com/developers/docs/tutorials/hosting-on-cloudflare-workers): Official tutorial for the serverless, free path.
- [discord.js guide](https://discordjs.guide/): The classic Node library if he runs it locally.
- [Cloudflare Workers Cron Triggers](https://developers.cloudflare.com/workers/configuration/cron-triggers/): Free scheduled reminders.

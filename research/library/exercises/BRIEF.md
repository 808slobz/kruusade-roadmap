# Brief: weekly practice exercises (for a subagent)

Project: a personal Windows learning app (roadmap.sh-style, Tauri) at C:\Users\FaZeF\kruusade-roadmap. The shell is git-bash and Python 3.14 is available.

HARD RULE: write only inside C:\Users\FaZeF\kruusade-roadmap\research\library\exercises\. Other agents own vault/, data/ and app/.

The learner is a beginner-to-intermediate web designer (Figma, After Effects, Canva) studying about 10 hours a week, with a project block every week. Everything must be completely free: free tools, free tiers, and Ollama / Gemini free tier / Groq free tier for anything LLM.

## Goal
One small hands-on exercise per week. It bridges watching/reading and the bigger portfolio projects, takes about 1–2 hours, and covers THAT week's nodes.

## Inputs (read-only)
- C:\Users\FaZeF\kruusade-roadmap\data\index.json: `totalWeeks` and `nodes[] {id, track, label, note, week, est, optional}`. Group the nodes by week.
- C:\Users\FaZeF\kruusade-roadmap\vault\Program\Weeks\Week NN.md: the week plans (Learn / Project / Web Design sections).
- C:\Users\FaZeF\kruusade-roadmap\research\library\program\projects.json and projects\*.md: the 7 portfolio projects and their milestone weeks. Where it fits, make the exercise a small stepping stone toward the active project, and say how.
- C:\Users\FaZeF\kruusade-roadmap\research\library\program\week-picks.json: that week's resources. You may reference them; never invent URLs.

## Output: exercises.json
`{generated, weeks:[{week, title, phase, nodes:[ids], goal, brief, steps:[...], starter?:{files:{"index.html":"..."}}, acceptance:[checkbox criteria], stretch:[...], hints:[...], est_hours, tools:[free tools], relatesToProject?:{name, how}, design_twist?}]}`

- Cover EVERY week from 1 to totalWeeks.
- In project sprint weeks, the exercise is a sprint checklist for the project instead.
- When it helps, add a design twist that uses his design background.
- Starter code must be small and correct.

Also write:
- `exercises.md`: a readable version
- `validate_exercises.py`: checks every week is present, every node id exists in index.json, required fields are present, and any URL appears in week-picks.json or library.json

Run the validator until it reports 0 errors. Return a summary with counts and any gaps.

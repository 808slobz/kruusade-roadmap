# Brief: self-check quizzes (for subagents)

Project: a personal Windows learning app (roadmap.sh-style, Tauri) at C:\Users\FaZeF\kruusade-roadmap. The shell is git-bash and Python 3.14 is available.

HARD RULE: write only inside C:\Users\FaZeF\kruusade-roadmap\research\library\quizzes\. Other agents own vault/, data/ and app/.

The learner is a beginner. The quizzes appear as a "Test yourself" tab in the topic drawer, and the learner marks a node Done after passing.

## Inputs (read-only)
- C:\Users\FaZeF\kruusade-roadmap\data\index.json: `nodes[] {id, track, label, note, kind, optional, week, est}`. Use only nodes for YOUR track.
- Each node's vault note: C:\Users\FaZeF\kruusade-roadmap\vault\<note>, which has frontmatter, a `## Summary` section (the lesson text) and resources.
  - You may add well-established general knowledge about the topic.
  - Questions must be accurate and uncontroversial.
  - If the Summary is thin, ask about the core, stable concept of the topic.
  - No trivia, no version-specific numbers that will go stale, and no questions about the roadmap itself.

## Output
You write the questions yourself.
- Save every ~15–20 nodes so work isn't lost, merging into `quizzes/<track>.json`.
- Final schema: `{track, generated:"2026-12-18", nodes: {"<nodeId>": {label, questions:[...]}}}`

Question object:

```
{id:"<nodeId>-q1", type:"mcq"|"truefalse"|"order"|"short", q, choices?:[4 strings, for mcq],
 answer: index (mcq) | true/false | array giving the correct order (order) | model answer string (short),
 explain: "1-2 sentences on why", difficulty:"easy"|"medium"}
```

How many questions per node:
- subtopic or custom: 3
- topic: 4–5, including 1 `short` "explain it in your own words" question with a model answer
- optional: 2

Rules:
- Mostly mcq: one correct answer, plausible distractors, the correct index spread across 0–3, and never "all of the above".
- At most 1 truefalse per node.
- Code snippets are allowed in backticks.
- Plain, friendly English.

## Validate
Create `quizzes/validate_quizzes.py <track>` if it doesn't exist yet. Sibling agents write other tracks, so keep it generic. It must check:
- every index.json node of the track has 2 or more questions
- the schema is valid
- mcq answer indexes are in range
- choices are unique
- no question text is duplicated

Run it and fix problems until there are 0 errors. Return node and question counts.

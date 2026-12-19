---
phase: "Web Design (parallel)"
weeks: [15, 35]
status: "idea"
repo: ""
live: ""
kind: "project-brief"
---

# Design System and Portfolio Redesign

**Web Design (parallel)** · weeks 15–35 (2027-03-29 → 2027-08-22) · everything here is free (free tiers marked)

## Pitch

A small but complete design system (Kruusade DS): design tokens for colour, type, spacing, radius and motion; core components (buttons, cards, form fields, nav) built with Figma Auto Layout and variants; and the same tokens exported to CSS custom properties. The Portfolio Site is then redesigned with it and the whole process is written up as a portfolio case study.

## Why it matters for the portfolio

This is where his existing design skills become a differentiator: very few junior developers can show a token pipeline from Figma to code, a documented component catalogue and a before/after redesign case study. It directly targets design-engineer, UI developer and web designer roles.

## Use your design background

Play to his strengths: start with a visual audit of the v1 portfolio (screenshot grid, inconsistencies circled, like a design review), define tokens the way he would for a brand kit in Canva, and add a motion token set (durations/easings) informed by his After Effects experience. Deliver the case study as a story with visuals: problem, audit, system, redesign, results.

## User stories

- As a designer, I can pick any colour/type/spacing value from named tokens instead of raw values.
- As a developer, I can use the same tokens as CSS variables and components that match Figma.
- As a reviewer, I can browse every component and its states in one catalogue page.
- As a portfolio visitor, I can read a case study that shows the before, the system and the after.

## MVP requirements

- [ ] Visual audit of Portfolio v1 (inconsistencies documented)
- [ ] Figma file (free Starter plan): tokens as Figma variables (colour light/dark, type scale, spacing, radius)
- [ ] Components with Auto Layout + variants: Button (primary/secondary/ghost, sizes, states), Card, Text field, Select, Checkbox, Nav
- [ ] tokens.json exported and converted to tokens.css (custom properties)
- [ ] Component catalogue page in HTML (or Storybook) showing every state
- [ ] Portfolio redesigned using only tokens + components
- [ ] Case study page published on the portfolio

## Stretch goals

- [ ] Style Dictionary (free OSS) pipeline: tokens.json -> CSS/JS automatically
- [ ] Storybook with accessibility addon, deployed to GitHub Pages
- [ ] Motion tokens + GSAP/CSS micro-interactions with reduced-motion support
- [ ] Publish the Figma file to the Figma Community (free)
- [ ] Dark mode driven by token modes

## Suggested free stack

- Figma Starter (free): variables, Auto Layout, variants
- HTML + CSS custom properties
- Style Dictionary (OSS, stretch)
- Storybook (OSS, stretch)
- Coolors / Realtime Colors / Type Scale (free tools)
- WebAIM Contrast Checker

## Free hosting

- GitHub Pages (catalogue + Storybook build, free)
- Portfolio stays on GitHub Pages / Cloudflare Pages (free)

## Repo structure

```text
kruusade-ds/
  tokens/   tokens.json
  build/    tokens.css   (generated)
  components/
    button.css  card.css  form.css  nav.css
  catalogue/ index.html   (every component + state)
  docs/     principles.md  tone-of-voice.md  audit/ (screenshots)
  figma.md  (link to the file, version notes)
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
- [ ] Token table (name, value, usage)
- [ ] Link to the Figma file + catalogue
- [ ] Before/after screenshots of the portfolio

## Milestones (program weeks)

| Week | Starts | Goal |
|---|---|---|
| 15 | 2027-03-29 | Figma file set up (free Starter); page structure: Tokens / Components / Screens |
| 16 | 2027-04-05 | First Auto Layout components: Button + Card |
| 27 | 2027-06-21 | Write principles; decide atomic structure (tokens > atoms > molecules) |
| 28 | 2027-06-28 | Colour, type, spacing, radius tokens as Figma variables + tokens.json |
| 30 | 2027-07-12 | Button + Card variants with all states |
| 31 | 2027-07-19 | Form components; visual audit of Portfolio v1 |
| 32 | 2027-07-26 | HTML catalogue page (or Storybook) |
| 34 | 2027-08-09 | tokens.css + component CSS; redesign the portfolio with them |
| 35 | 2027-08-16 | Write + publish the case study: SHIP |

Weeks come from the week each skill is scheduled in data/index.json; re-run `build_projects.py` if the schedule changes.

## Skills used

- `t46s6Piyd8MoJYzdDTsjr` · Figma (web-design, week 15) · [[Tracks/Web Design/Figma|Figma]]
- `custom-figma-auto-layout-and-components` · Figma Auto Layout and Components (web-design, week 16) · [[Tracks/Web Design/Figma Auto Layout and Components|Figma Auto Layout and Components]]
- `4PrkkoZ5fY-oow0O-bVhu` · What is a Design System? (web-design, week 27) · [[Tracks/Web Design/What is a Design System|What is a Design System?]]
- `6r9XbwlBtHmJrhviG2cTD` · What is Atomic Design (web-design, week 27) · [[Tracks/Web Design/What is Atomic Design|What is Atomic Design]]
- `jETJVuS_EczJiQASLqaQr` · Token (web-design, week 28) · [[Tracks/Web Design/Token|Token]]
- `1RJrMVJf_3clM7E5OML-f` · Design Principles (web-design, week 28) · [[Tracks/Web Design/Design Principles|Design Principles]]
- `fnlVIgsmyxj2UVCCjM-8g` · Tone of Voice (web-design, week 29) · [[Tracks/Web Design/Tone of Voice|Tone of Voice]]
- `s6oqvHgwK4Cwyx-JENBbY` · Buttons (web-design, week 30) · [[Tracks/Web Design/Buttons|Buttons]]
- `yLLAUGbGUHBTEDkZNK0fm` · Cards (web-design, week 30) · [[Tracks/Web Design/Cards|Cards]]
- `5LCMzBnnS206t5EtgaUx8` · Forms (web-design, week 31) · [[Tracks/Web Design/Forms|Forms]]
- `NKm-gXbt5Y7dDwKVkPHjX` · Performing a Visual Audit (web-design, week 31) · [[Tracks/Web Design/Performing a Visual Audit|Performing a Visual Audit]]
- `VeLiPzbGr22_Mh_8T2Gnf` · Component Catalog (web-design, week 32) · [[Tracks/Web Design/Component Catalog|Component Catalog]]
- `custom-design-handoff-to-code` · Design Handoff to Code (web-design, week 34) · [[Tracks/Web Design/Design Handoff to Code|Design Handoff to Code]]
- `custom-motion-and-micro-interactions` · Motion and Micro-interactions (web-design, week 25) · [[Tracks/Web Design/Motion and Micro-interactions|Motion and Micro-interactions]]
- `custom-portfolio-case-studies` · Portfolio Case Studies (web-design, week 35) · [[Tracks/Web Design/Portfolio Case Studies|Portfolio Case Studies]]
- `ap4h4v5Sr4jBH3GwWSH8x` · Design Systems (frontend, week 25) · [[Tracks/Frontend/Design Systems|Design Systems]]

## Definition of done

- [ ] Every colour/size in the redesigned portfolio comes from a token (no stray hex values in CSS)
- [ ] Catalogue shows default, hover, focus, active, disabled states for each component
- [ ] All token colour pairs used for text pass WCAG AA
- [ ] Figma file and repo linked from the case study
- [ ] Case study published on the live portfolio with before/after visuals

## Real-world references

- [GOV.UK Design System](https://design-system.service.gov.uk/): Gold standard for documenting components, usage and accessibility.
- [Shopify Polaris](https://polaris-react.shopify.com/): Tokens, components and content guidelines in one place.
- [Material Design 3](https://m3.material.io/): Token modes (light/dark) and component specs.
- [Storybook docs](https://storybook.js.org/docs): How to build and publish a component catalogue.

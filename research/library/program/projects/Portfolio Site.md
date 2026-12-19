---
phase: "Phase 0: Foundations"
weeks: [1, 11]
status: "idea"
repo: ""
live: ""
kind: "project-brief"
---

# Portfolio Site

**Phase 0: Foundations** · weeks 1–11 (2026-12-21 → 2027-03-07) · everything here is free (free tiers marked)

## Pitch

A hand-coded personal site that presents Kruusade as what he already is: a project manager and visual designer who now ships code. Four pages (home, about, work, contact) built from plain HTML, CSS and a little JavaScript, no framework and no template, deployed for free. Each project card is a mini case study that shows the brief, his process and the result, so his motion and Canva work, his PM delivery history and his new dev projects sit side by side.

## Why it matters for the portfolio

Recruiters and clients open the portfolio before the CV. A designer who hand-codes a clean, accessible, fast site shows both sides at once: the visual eye is visible immediately and the code is one click away on GitHub. It is also the home for every later project, so each new phase adds a card instead of starting over.

## Use your design background

Lean on the design background: design it in Figma first (or on paper) with a real grid, a modular type scale and a tested palette, then match the build to the mock pixel-for-pixel. Use After Effects skills for one tasteful hero animation exported as a looping, muted MP4/WebM (or a CSS animation) and respect `prefers-reduced-motion`. Present Canva/AE work as case studies (problem, constraints, process, outcome), not as a gallery dump.

## User stories

- As a recruiter, I can see who he is and what he does within 5 seconds of landing on the home page.
- As a hiring manager, I can open a project case study and understand the problem, his role, the process and the result.
- As a potential client, I can find a contact method (email link or form) without hunting.
- As a mobile visitor, I can read and navigate everything comfortably on a 360 px wide phone.
- As a keyboard or screen-reader user, I can reach every link and understand every image.

## MVP requirements

- [ ] 4 pages: index.html, about.html, work.html (3+ case-study cards), contact.html
- [ ] Semantic HTML: header/nav/main/footer, one h1 per page, alt text on every image
- [ ] CSS custom properties for colours, spacing and a modular type scale
- [ ] Layout with CSS Grid + Flexbox; works from 360 px to 1440 px
- [ ] Mobile nav toggle in vanilla JavaScript (button with aria-expanded)
- [ ] Colour contrast meets WCAG AA (4.5:1 body text) - checked with WebAIM
- [ ] Contact via mailto link or a free form endpoint (no backend)
- [ ] Deployed on GitHub Pages with a README and screenshots

## Stretch goals

- [ ] Dark/light theme toggle that remembers the choice (localStorage) and respects prefers-color-scheme
- [ ] Hero motion piece from After Effects (WebM/MP4, muted, loop) with a reduced-motion fallback
- [ ] Project filter (design / PM / code) in JavaScript
- [ ] Custom domain on Cloudflare (domain itself costs money - optional; the *.github.io address is free)
- [ ] Lighthouse 95+ in all four categories
- [ ] Open Graph image so links look good when shared

## Suggested free stack

- HTML5
- CSS3 (custom properties, Grid, Flexbox)
- Vanilla JavaScript (ES modules)
- Figma Starter (free) for the mock
- Google Fonts
- Git + GitHub

## Free hosting

- GitHub Pages (free for public repos)
- Cloudflare Pages (free plan) as alternative

## Repo structure

```text
portfolio/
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
  LICENSE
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
- [ ] Design decisions: grid, type scale, palette (with contrast ratios)
- [ ] Link to the Figma file (view-only)

## Milestones (program weeks)

| Week | Starts | Goal |
|---|---|---|
| 1 | 2026-12-21 | Scope paragraph, content inventory (pick 3-4 case studies from PM, design, motion work), moodboard |
| 2 | 2026-12-28 | Semantic HTML for all four pages, real copy, no CSS yet |
| 3 | 2027-01-04 | Wireframe the home + work pages on a 12/4-column grid (Figma or paper) |
| 4 | 2027-01-11 | tokens.css (colours, spacing, type) + layout with Grid/Flexbox |
| 6 | 2027-01-25 | Apply a modular type scale and one font pairing |
| 6 | 2027-01-25 | Mobile nav toggle; optional theme toggle |
| 9 | 2027-02-15 | Contrast pass: every text/background pair AA or better |
| 11 | 2027-03-01 | git init, meaningful commit history, push to GitHub (until then keep dated folder backups) |
| 11 | 2027-03-01 | Deploy to GitHub Pages, README + screenshots: SHIP v1 |
| 23 | 2027-05-24 | Revisit: mobile-first refactor of the CSS |
| 28 | 2027-06-28 | Revisit: keyboard + screen-reader audit, fix findings |

Weeks come from the week each skill is scheduled in data/index.json; re-run `build_projects.py` if the schedule changes.

## Skills used

- `yWG2VUkaF5IJVVut6AiSy` · HTML (frontend, week 2) · [[Tracks/Frontend/HTML|HTML]]
- `ZhJhf1M2OphYbEmduFq-9` · CSS (frontend, week 4) · [[Tracks/Frontend/CSS|CSS]]
- `ODcfFEorkfJNupoQygM53` · JavaScript (frontend, week 6) · [[Tracks/Frontend/JavaScript|JavaScript]]
- `R_I4SGYqLk5zze5I1zS_E` · Git (frontend, week 11) · [[Tracks/Frontend/Git|Git]]
- `qmTVMJDsEhNIkiwE_UTYu` · GitHub (frontend, week 12) · [[Tracks/Frontend/GitHub|GitHub]]
- `vpzh9bNXCxgdDFQLsot2_` · GitHub Pages (frontend, week 22) · [[Tracks/Frontend/GitHub Pages|GitHub Pages]]
- `e-k6EhoxYG9h0x6vWOrDh` · Accessibility (frontend, week 28) · [[Tracks/Frontend/Accessibility|Accessibility]]
- `custom-visual-hierarchy` · Visual Hierarchy (web-design, week 1) · [[Tracks/Web Design/Visual Hierarchy|Visual Hierarchy]]
- `custom-layout-and-grid-systems` · Layout and Grid Systems (web-design, week 3) · [[Tracks/Web Design/Layout and Grid Systems|Layout and Grid Systems]]
- `ODQ8zrHc2rsc8PN-APKvz` · Typography (web-design, week 5) · [[Tracks/Web Design/Typography|Typography]]
- `custom-type-scale-and-pairing` · Type Scale and Pairing (web-design, week 6) · [[Tracks/Web Design/Type Scale and Pairing|Type Scale and Pairing]]
- `custom-color-contrast-and-accessibility` · Color Contrast and Accessibility (web-design, week 9) · [[Tracks/Web Design/Color Contrast and Accessibility|Color Contrast and Accessibility]]
- `custom-responsive-and-mobile-first-design` · Responsive and Mobile-First Design (web-design, week 23) · [[Tracks/Web Design/Responsive and Mobile-First Design|Responsive and Mobile-First Design]]

## Definition of done

- [ ] Live URL loads over HTTPS and is linked at the top of the README
- [ ] Validates in the W3C HTML validator with no errors
- [ ] No horizontal scroll from 360 px to 1440 px
- [ ] All interactive elements reachable and visible with keyboard focus
- [ ] Lighthouse Accessibility and Best Practices >= 90 on mobile
- [ ] At least 3 case studies with problem / role / process / outcome

## Real-world references

- [Brittany Chiang - portfolio](https://brittanychiang.com): Classic one-page developer portfolio; clear hierarchy.
- [bchiang7/v4 (source code)](https://github.com/bchiang7/v4): See how a well-known portfolio repo and README are organised.
- [Lynn Fisher - lynnandtonic.com](https://lynnandtonic.com): Designer-developer site; inventive responsive design that shows personality.
- [Josh W. Comeau](https://www.joshwcomeau.com/): Playful, polished motion and micro-interactions done accessibly.

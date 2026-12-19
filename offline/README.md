# Kruusade offline library

Local mirrors of free, openly-licensed learning content so lessons keep working without internet
and survive upstream sites changing. **Personal use only — never publish, bundle into a release,
or redistribute these files.** Several licences are NonCommercial / NoDerivatives / ShareAlike.

## What is mirrored

All are shallow git clones (`--depth 1`, no history); big repos are sparse checkouts. `.git` is kept
so they can be updated. Sizes are file bytes incl. the shallow `.git` (≈ 297 MB total, ≈ 343 MB on disk).

| id | Source | Repo (verified 2026-12-18) | Licence | Mirrored part | Size | URLs mapped |
|---|---|---|---|---|---|---|
| mdn | MDN Web Docs | github.com/mdn/content | Prose CC-BY-SA 2.5; code samples CC0 | `files/en-us/` web/html, web/css, web/javascript, web/http, web/api (full), web/performance, web/progressive_web_apps, learn_web_development, glossary, `_redirects.txt` | 120 MB | 26,538 |
| jsinfo | javascript.info | github.com/javascript-tutorial/en.javascript.info | Custom licence based on CC BY-NC 4.0 (repo LICENSE.md) | whole repo | 53 MB | 456 |
| ydkjs | You Don't Know JS Yet (2nd ed.) | github.com/getify/You-Dont-Know-JS (default branch `2nd-ed`) | CC BY-NC-ND 4.0 | whole repo | 14 MB | 62 |
| fso | Full Stack Open | github.com/fullstack-hy2020/fullstack-hy2020.github.io (branch `source`) | CC BY-NC-SA 3.0 | `src/content/*/en/` + `partnavigation/` (no images) | 2.5 MB | 41 |
| eloquent | Eloquent JavaScript (4th ed.) | github.com/marijnh/Eloquent-JavaScript | Text CC BY-NC 3.0; code MIT | whole repo | 7 MB | 23 |
| odin | The Odin Project curriculum | github.com/TheOdinProject/curriculum | CC BY-NC-SA 4.0 | whole repo | 65 MB | 676 |
| progit | Pro Git 2nd ed. | github.com/progit/progit2 | CC BY-NC-SA 3.0 | whole repo | 34 MB | 102 |

No repo had moved. `tools/theodinproject/` is a tiny sparse clone of TheOdinProject's app repo
(`db/fixtures` only, MIT-licensed code) used solely to derive Odin lesson URL slugs.

Roadmap coverage: of the 1,646 URLs in `research/library/resource-audit.json`, **153 now resolve
to an offline copy** (MDN 148, javascript.info 2, Full Stack Open 1, YDKJS 1, Eloquent JS 1) — every
roadmap URL on a mirrored site. Details: `coverage-report.json`. The rest are YouTube, blogs, vendor docs, etc.

## Files

- `manifest.json` — `{generated, personalUseOnly, lookup, sources:[{id,name,repo,license,localRoot,sizeMB,urlBase,commit,pagesMapped,mappingNotes,unmapped}], pages:{"<public URL>": "<path relative to offline/>"}}` (27,898 URLs).
- `lookup.js` — `normalizeUrl`, `loadIndex`, `findOffline`, `stripMacros` (Node/JS, no deps).
- `toc/*.md` — generated tables of contents (site root URLs such as `https://javascript.info/` map here).
- `coverage-report.json` — which roadmap URLs are covered and by which file.
- `build_manifest.py` — rebuilds manifest, TOCs and coverage report. `update.sh` — updates everything.

## How the app should use it

1. Load `manifest.json` once, build a normalised index (`loadIndex`). Normalisation: lowercase host,
   drop `www.`, drop query and `#fragment`, drop trailing `/`, percent-decode and lowercase the path,
   MDN `/docs/...` → `/en-us/docs/...`.
2. For a resource URL, `findOffline(idx, url)`. If found, show an **"Offline copy"** option; use it
   automatically when there is no network. Keep the `#fragment` and scroll to the matching heading.
3. Render locally with a Markdown renderer (allow inline HTML, sanitise it; disable remote loads).
   Resolve relative image paths against the file's folder. Rewrite links: absolute site links
   (MDN uses root-relative `/en-US/docs/...`) → look them up in the index; if not offline, open online.
4. Always show source name + licence + "view online" link on the page (attribution requirement).

Format quirks:
- **MDN**: YAML front-matter (`title`, `slug`, `page-type`) and **KumaScript macros** like
  `{{cssxref("display")}}`, `{{jsxref("Array")}}`, `{{domxref("Element")}}`, `{{HTMLElement("div")}}`,
  `{{Glossary("CSS")}}`, plus `{{Compat}}`, `{{Specifications}}`, `{{EmbedInteractiveExample}}`,
  sidebar macros. Simple handling: turn xref macros into inline code / links to the MDN slug, drop
  the rest (`stripMacros` in `lookup.js` does this). Compat tables/live samples will not render offline.
- **Eloquent JS**: custom `{{index ...}}`, `{{figure {url: ...}}}`, `{{meta ...}}` directives — strip / turn into images.
- **javascript.info**: `article.md` plus `task.md`/`solution.md`; uses `[cut]`, `` ```js run `` and
  `[iframe ...]`/`[codetabs ...]` markers — strip markers, show code blocks.
- **Full Stack Open**: Markdown wrapped in inline HTML (`<div class="content">`, `<i>`, `<pre>`); images not mirrored.
- **Pro Git**: **AsciiDoc** (`.asc`), not Markdown — render `==`/`===` headings and `[source]` blocks
  minimally, or show as preformatted text. Images are in `sources/progit2/images/`.
- **Odin**: Markdown with `<div class="lesson-content__panel">`-style HTML and `#### Knowledge check` sections.

## URL mapping notes / approximations

- MDN: from front-matter `slug:`, plus legacy URLs from `_redirects.txt` whose target is mirrored
  (MDN moved e.g. `Web/CSS/display` → `Web/CSS/Reference/Properties/display`; both resolve).
- javascript.info: slug = folder name minus number prefix; `task.md` → `/task/<slug>`.
- Full Stack Open: `/en/part<N>/<lodash snakeCase(title)>` using titles in `partnavigation.js`
  (same as the site's gatsby-node.js; spot-checked live). Parts 6–14 currently have no English section
  titles upstream (the live site shows no section links either), so their section files are listed under
  `unmapped`; part overview pages `/en/partN` are mapped.
- Odin: friendly_id slugs reproduced from the app's seed fixtures: `parameterize("<course> <lesson>")`
  and, as fallback, `parameterize("<path short title> <course> <lesson>")` (both registered). 33
  files (OS-specific install guides, archived lessons) aren't referenced by any course → `unmapped`.
- Pro Git: `git-scm.com/book/en/v2/<Chapter>-<Section>` (spaces → `-`, `?`/`/` percent-encoded); spot-checked live.
- YDKJS: mapped as `github.com/getify/You-Dont-Know-JS/blob/2nd-ed/<path>`.

## Updating

```bash
bash /c/Users/FaZeF/kruusade-roadmap/offline/update.sh
```
Fetches depth-1 for each clone, hard-resets to it (stays shallow, keeps sparse settings), runs
`git gc`, then rebuilds the manifest. A failed fetch keeps the existing copy. To change the MDN
subset: `git -C sources/mdn-content sparse-checkout add '/files/en-us/web/<area>/'` then re-run.

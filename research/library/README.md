# research/library: free-resource audit + curated library

Built by the Hermes session, alongside the main build. It does not touch `../data`, `../graphs` or the app.
Everything here is personal-use (see ../PHASE-1-REPORT.md section 3).

## Files

| File | What it is |
|---|---|
| `resource-audit.json` | Every one of the 1,646 unique resource URLs in `../data/*.json`, keyed by URL. Join it onto `topics[].resources[]` with `resource.url`. |
| `library.json` | 126 hand-picked free extras (courses, videos, books, docs, practice, tools) grouped by track and phase. |
| `vault-notes/Library/*.md` | The same library as Obsidian notes (one per track, with checkboxes). Copy them into `vault/Library/`. |
| `audit-problems.json` | Dead, unreachable or paid links to hide or replace, plus Medium-family links that may be paywalled. |
| `audit_resources.py` | Re-runs the audit (cached; `--fresh` re-checks everything). |
| `build_library.py`, `yt_lookup.py` | Rebuild the library. YouTube picks are resolved live and confirmed through oEmbed. |

## resource-audit.json fields

- `kind`: `youtube` or `web`
- `status`: `ok`, `blocked-bot`, `dead`, `unreachable`, `ssl-error` or `http-NNN`
  - `blocked-bot` means an anti-bot wall answered our checker. These links usually work in a real browser, so show them.
  - Hide `dead`. Show the other non-ok statuses with an "unverified" badge.
- `cost`: `free`, `paywall-risk`, `paid`, `free-tier-tool` or `freemium`
  - `paywall-risk` covers Medium and its family of sites, where some posts are member-only.
  - Default filter: hide `paid`.
- YouTube links: `videoId` / `playlistId`, `embedUrl` (youtube-nocookie), `embeddable`, `ytTitle`, `channel`, `thumbnail`
- Web links: `frameable`, `finalUrl` (when the link redirected), `httpStatus`
- `tracks`, `checked`

Totals at build time:
- 1,547 ok, 91 blocked-bot, 2 dead, 6 unreachable or SSL errors, 1 HTTP 400
- 1 paid link (an O'Reilly book)
- 483 YouTube links, of which 477 can be embedded

## library.json item fields

`track` (foundations | frontend | backend | ai-engineer | web-design), `phase` (0-4, matching the phases in PHASE-1-REPORT), `category` (course | video | book | docs | practice | projects | reference | tool), `title`, `url`, `provider`, `why`, `cost` (`free` or `free-tier`), `status`, `checked`.

Videos also carry `videoId`, `embedUrl`, `thumbnail`, `length`, `views` and `embeddable`. Web items carry `frameable`.

## Showing it all inside the app (the "no leaving the program" requirement)

1. **Videos.** Use `<iframe src={embedUrl} referrerpolicy="strict-origin-when-cross-origin" allow="encrypted-media; picture-in-picture; fullscreen">`.
   - Add `frame-src https://www.youtube-nocookie.com https://www.youtube.com` to the Tauri CSP.
   - Test this early. YouTube shows "Error 153" when an embed arrives with no Referer, and the Tauri origin (`http://tauri.localhost`) has to send one.
2. **Web pages.** If `frameable` is true, show the page in an iframe in the drawer.
   - Otherwise open it in a Tauri `WebviewWindow` inside the app. This is not affected by X-Frame-Options.
   - 765 of the 1,163 web links block framing, MDN among them, so the WebviewWindow path is the main one.
3. **Never** open the system browser by default. Offer it only as an "open externally" button.
4. **Offline (optional, later).** MDN content (CC-BY-SA), javascript.info, You Don't Know JS and Full Stack Open are all on GitHub and could be mirrored locally. This hasn't been done yet.

## Being free: notes

- LLM APIs cost money. For the AI track, the library points to Ollama (local, $0), the Gemini API free tier and the Groq free tier.
- Hosting uses free tiers: GitHub Pages, Cloudflare Pages, Render, Supabase and Neon.
- Items marked `free-tier` are usable without paying. Paid upgrades on those sites are ignored.
- Unverified in the library: patterns.dev resolved to a private address on this network, and awwwards.com returned 403 to the checker. Both are normally free public sites.

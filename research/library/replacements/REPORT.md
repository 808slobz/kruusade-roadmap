# Resource replacement report
Generated 2026-12-18T22:01:44

Total items checked: 83 (9 audit problems + 73 paywall-risk + 1 vault-only paid link)

| reason | count |
|---|---|
| dead | 5 |
| unreachable | 5 |
| paid | 2 |
| ok-keep | 40 |
| uncertain-paywall | 20 |
| paywalled | 11 |

**Replacements proposed: 43**, all fetched and confirmed HTTP 200 with on-topic page titles. All are free; none need an account or payment.
**Kept: 40**: 33 Towards Data Science pages (TDS left Medium in 2025 and is free) + 7 Medium posts whose 2025-26 Wayback snapshot reads freely.

## Notes / could not fully verify
- **Unresolved: 0.** Every dead, paid, paywalled or uncertain link has a verified free replacement.
- 20 Medium-family links are marked `uncertain-paywall`: live Medium returns a Cloudflare 403 to both scripts and the automated browser, and there was no Wayback snapshot (or archive.org rate-limited us). A free alternative is proposed for each. The original may still be free.
- 'ok-keep' Medium posts are judged from archived snapshots. An author can paywall a post later.
- Not paywalls, but the TDS link `10-common-software-architectural-patterns...` now redirects to an unrelated article, and `blog.bitsrc.io/pnpm...` redirects to the blog index. Both are treated as dead and replaced.
- Vault grep for paid sites: only `refactoringui.com` (Web Design/Visual Hierarchy.md) and the O'Reilly library link (Backend/Architectural Patterns.md) are paid. Codecademy articles, Coursera /articles, DataCamp blog/tutorials, IxDF literature and AWS pages are free to read, so they were left alone.
- Tailwind: the original `/c/TailwindLabs/videos` is dead; the replacement is the channel page `@TailwindLabs/videos` (the oEmbed check only applies to individual videos, so it was verified by HTTP 200 and page title instead).

Files: replacements.json (this folder).
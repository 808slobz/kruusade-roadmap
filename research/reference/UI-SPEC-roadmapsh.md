# UI spec: roadmap.sh behaviour, Kruusade network look

**Direction from the user:** roadmap.sh is a *reference*, not something to copy exactly. Keep how it works (side menu, visible map, topic drawer, statuses, progress). Rework the look so it feels like kruusade.com/network.

References:
- `research/reference/roadmapsh-html-layout.png`: roadmap.sh, for function.
- `research/reference/kruusade-network-*.png`: the user's network page, for look. It has:
  - a smoky ocean background with a dark overlay and faint grid
  - rounded-square dark glass nodes
  - thin white curved lines plus faint dotted cross-links
  - a soft circular halo around the centre node
  - a round home button in the top-left
  - a small caps caption at the bottom ("DRAG THE WEB · HOVER A NODE")
- **Clickable concept:** `research/reference/ui-mockup.html`, built by `build_ui_mockup.py` from real data (the Web Design layout plus vault notes). Open it in a browser. Home → click Web Design → click any node → use L/D/S.

## What changes from roadmap.sh

| roadmap.sh | Ours |
|---|---|
| Solid sidebar with text links | **Floating rail of round glass buttons** (like the network page's home button), with labels as hover tooltips. A week-progress ring sits at the bottom, with a lock button below it. |
| Home = marketing/dashboard | **Home = the network web.** A Kruusade wordmark sits in a halo in the centre. The 4 tracks are draggable rounded-square nodes around it, each with a progress ring, joined by curved lines and dotted cross-links. A glass "This week" card on the right lists the week's checklist. Clicking a track opens its map. |
| Yellow/beige boxes, thick blue lines | **Dark glass boxes.** Topics are slightly lighter with a brighter border, subtopics darker. The spine is a thin white line, side branches are faint dotted curves. Section labels are blue small caps. The track title is in italic Cormorant. |
| Selected node: no special treatment | **Halo:** the selected node gets the soft circular halo from the network page's centre node. |
| White drawer docked to the edge | **Floating glass drawer** (16px inset, radius 24, blur) that slides in from the right. The map stays visible behind it. |
| Gold "Recommended" Pro course | **Recommended · free** card in soft-blue outline, with the video thumbnail playing *inside the app*. |
| Bright yellow/purple badges | Muted badges: Article amber at 18%, Video violet at 20%, Official/Docs/Book blue at 20%, Tool green at 18%. |
| AI Tutor tab, Pro upsell, newsletters | Removed. The drawer tabs are **Resources · My notes**. |
| Tabs and progress strip on a white page | A floating glass header bar: title, pill tabs (Roadmap · Projects · Resources) and a thin blue progress bar with "x of N done". |

## What stays the same (behaviour)

- Statuses: Pending / **Learning** (blue border) / **Done** (dimmed, strikethrough, ✓) / **Skip** (faded). They can be set in the drawer or with the **L / D / S** keys. **Esc** closes the drawer.
- Every status change updates the node, the progress bar, the home ring, the note frontmatter and the Progress Log.
- Pan by dragging, zoom with the wheel, and fit to width on open. Clicking a week item (Home or Program) opens the track, centres the node and opens the drawer.
- Deep links: `/<track>?node=<id>`, for the Discord bot later.
- Caption at the bottom of every canvas, small caps 0.14em, grey: "DRAG TO PAN · SCROLL TO ZOOM · CLICK A NODE · L / D / S".

## Rail items

Home · Roadmaps · Program · Videos · Library · Projects · Vault. Then a spacer, the week ring (3/7) and Lock. Search is reached with Ctrl+K: a glass command palette that searches nodes, library items and notes.

## Data hooks

- Maps: `data/layouts/<slug>.json`. Web Design: `research/library/web-design-layout/web-design.json`.
  - Node types: `title`, `topic`, `subtopic`, `label`, `paragraph`, `linksgroup`, `section`, `button`, `legend`, `vertical`/`horizontal`.
  - Handles: w=top, x=bottom, y=left, z=right.
  - `dashed` edges are drawn as dotted curves.
- Drawer content: the vault note (Summary, Resources, My notes).
  - Resource filtering: `research/library/resource-audit.json` (hide dead/paid, badge "unverified" or "may be paywalled").
  - Link swaps: `research/library/replacements/replacements.json`.
  - Recommended pick: `research/library/program/week-picks.json`, falling back to `library.json`.
- Opening content: video embeds use `embedUrl`. Articles open in an iframe if `frameable`, otherwise in an in-app Tauri WebviewWindow. When `offline/manifest.json` has the URL, show an offline copy.

## Tokens

- Background: `assets/background-original.jpg`, blurred 3px, under a `rgba(8,11,17,.86)→rgba(10,14,22,.78)` overlay, plus a 56px grid at 2.5% white.
- Glass: `rgba(20,24,31,.62)`, blur 12–16px, 1.5px border `rgba(214,220,230,.22)`.
- Accent: `#7f9cf5`, used for borders, rings, section labels and italic numerals only. No coloured glows.
- Type:
  - Outfit: 700 for headings at -0.025em, 400 for body
  - Cormorant Garamond italic 600: kickers, track title, "Week 7"
  - UnifrakturCook: Kruusade wordmark only
  - JetBrains Mono: meta chips

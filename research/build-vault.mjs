// Generates the Obsidian vault (vault/) and app data (data/) from research/data/*.json.
// Safe to re-run: keeps each note's status, verified, started/finished dates and its "## My notes" section.
// Run: node build-vault.mjs
import fs from 'node:fs';
import path from 'node:path';
import { WEB_DESIGN_MODULES, CUSTOM_NODES } from './web-design-track.mjs';
import { OUR_ALTERNATIVES, SUBTOPIC_HOURS, SPINES, EST_OVERRIDES, PARENT_OVERRIDES, FOUNDATIONS_END } from './curation.mjs';

const RESEARCH = path.dirname(new URL(import.meta.url).pathname).replace(/^\/([A-Z]:)/, '$1');
const ROOT = path.dirname(RESEARCH);
const VAULT = path.join(ROOT, 'vault');
const DATA = path.join(ROOT, 'data');
const TODAY = new Date().toLocaleDateString('en-CA');
const LIB = path.join(RESEARCH, 'library');
const readLib = rel => { const f = path.join(LIB, rel); return fs.existsSync(f) ? JSON.parse(fs.readFileSync(f, 'utf8')) : null; };
const REPLACE = new Map((readLib('replacements/replacements.json')?.items ?? []).filter(i => i.replacement?.url).map(i => [i.oldUrl, i.replacement]));
const WEEK_PICKS = new Map((readLib('program/week-picks.json')?.items ?? []).map(w => [w.week, w]));

// ---- Program settings (10 h/week; Web Design runs alongside) ----
const START = new Date('2026-12-21T00:00:00'); // first Monday
const LEARN_H = 6;      // main-track study per week
const PROJECT_H = 2;    // main-track project per week
const DESIGN_H = 2;     // Web Design per week (parallel)
const EST = { topic: 1, subtopic: 1.5, review: 0.5, design: 1, designCustom: 1.5 };

const TRACKS = [
  { slug: 'frontend', name: 'Frontend', folder: 'Frontend', phase: 1, project: 'React API App' },
  { slug: 'backend', name: 'Backend', folder: 'Backend', phase: 2, project: 'Full-Stack App' },
  { slug: 'ai-engineer', name: 'AI Engineer', folder: 'AI Engineer', phase: 3, project: 'Vault Assistant (RAG)' },
];

// ---------- helpers ----------
const load = s => JSON.parse(fs.readFileSync(path.join(RESEARCH, 'data', `${s}.json`), 'utf8'));
const clean = s => s.replace(/[\\/:*?"<>|#^\[\]]/g, '').replace(/\s+/g, ' ').trim().replace(/^\.+/, '').slice(0, 90);
const y = v => JSON.stringify(v ?? null);
const norm = s => clean(s).toLowerCase().replace(/^what is (an? )?|\?$/g, '').trim();
const write = (rel, text) => { const p = path.join(VAULT, rel); fs.mkdirSync(path.dirname(p), { recursive: true }); fs.writeFileSync(p, text); };
const link = (p, alias) => `[[${p.replace(/\.md$/, '')}|${alias}]]`;
const addDays = (d, n) => { const x = new Date(d); x.setDate(x.getDate() + n); return x; };
const iso = d => d.toLocaleDateString('en-CA');
const legendKind = l => !l ? 'core' : /alternative/i.test(l) ? 'alternative' : /recommend/i.test(l) ? 'recommended' : /order not strict/i.test(l) ? 'order-not-strict' : 'core';
const TYPE_ORDER = ['official', 'video', 'course', 'article', 'book', 'opensource', 'roadmap'];
const TYPE_NAME = { official: 'Official docs', video: 'Videos', course: 'Courses', article: 'Articles', book: 'Books', opensource: 'Open source', roadmap: 'Related roadmaps' };

// Keep user-owned fields when re-generating.
function preserved(rel) {
  const p = path.join(VAULT, rel);
  if (!fs.existsSync(p)) return null;
  const t = fs.readFileSync(p, 'utf8');
  const fm = {};
  for (const k of ['status', 'verified', 'started', 'finished']) {
    const m = t.match(new RegExp(`^${k}: (.*)$`, 'm'));
    if (m) fm[k] = m[1];
  }
  const notes = t.split(/^## My notes\s*$/m)[1];
  return { fm, notes: notes != null ? notes.replace(/^\n+/, '') : null };
}

// ---------- 1. Collect nodes per track (ordered) ----------
const graphs = {};
for (const s of ['frontend', 'backend', 'ai-engineer', 'ux-design', 'design-system']) graphs[s] = load(s);

function orderedTrack(slug) {
  const g = graphs[slug];
  const byId = new Map(g.nodes.map(n => [n.id, n]));
  const rawGraph = JSON.parse(fs.readFileSync(path.join(RESEARCH, 'graphs', `${slug}.json`), 'utf8'));
  const rawById = new Map(rawGraph.nodes.map(n => [n.id, n]));
  const box = id => { const n = byId.get(id); return { x0: n.x, y0: n.y, x1: n.x + (n.w || 0), y1: n.y + (n.h || 0), cy: n.y + (n.h || 0) / 2 }; };
  const boxDist = (a, b) => Math.hypot(Math.max(0, a.x0 - b.x1, b.x0 - a.x1), Math.max(0, a.y0 - b.y1, b.y0 - a.y1));
  const ourAlt = new Set(OUR_ALTERNATIVES[slug] || []);
  const topicIds = new Set(g.topics.filter(t => t.kind === 'topic').map(t => t.id));

  const entries = g.topics.map(t => ({ ...t, b: box(t.id), legendLabel: rawById.get(t.id)?.data?.legend?.label ?? null, ourAlt: ourAlt.has(t.label) }));
  for (const e of entries) {
    if (e.kind === 'topic') { e.parentId = null; continue; }
    // 1) direct edge to a topic  2) nearest topic box
    const edge = g.edges.find(x => (x.source === e.id && topicIds.has(x.target)) || (x.target === e.id && topicIds.has(x.source)));
    if (edge) { e.parentId = edge.source === e.id ? edge.target : edge.source; continue; }
    let best = null, bd = Infinity;
    for (const t of entries) if (t.kind === 'topic') { const d = boxDist(e.b, t.b); if (d < bd) { bd = d; best = t; } }
    e.parentId = best?.id ?? null;
  }
  const po = PARENT_OVERRIDES[slug] || {};
  for (const e of entries) if (e.kind !== 'topic' && po[e.label]) { const t = entries.find(t => t.kind === 'topic' && t.label.trim() === po[e.label]); if (t) e.parentId = t.id; }
  // order: topics by spine (or top to bottom), each followed by its subtopics (top to bottom)
  const spine = SPINES[slug] || [];
  const topics = entries.filter(e => e.kind === 'topic').sort((a, b) => a.b.cy - b.b.cy || a.b.x0 - b.b.x0);
  let last = -1;
  for (const t of topics) { const i = spine.findIndex(s => s.trim() === t.label.trim()); t.rank = i >= 0 ? (last = i) : last + 0.5; }
  topics.sort((a, b) => a.rank - b.rank || a.b.cy - b.b.cy);
  const out = [];
  for (const t of topics) out.push(t, ...entries.filter(e => e.parentId === t.id).sort((a, b) => a.b.cy - b.b.cy || a.b.x0 - b.b.x0));
  return out;
}

const notes = []; // every node note
const seenLabels = new Map(); // norm label -> first note (for cross-track "review")

for (const tr of TRACKS) {
  const list = orderedTrack(tr.slug);
  const labelCount = {};
  for (const e of list) labelCount[clean(e.label)] = (labelCount[clean(e.label)] || 0) + 1;
  const byId = new Map(list.map(e => [e.id, e]));
  const usedNames = new Set();
  list.forEach((e, i) => {
    let name = clean(e.label);
    if (labelCount[name] > 1 && e.parentId) name = `${name} (${clean(byId.get(e.parentId).label)})`;
    while (usedNames.has(name.toLowerCase())) name += ' 2';
    usedNames.add(name.toLowerCase());
    e.track = tr; e.order = i + 1; e.legend = e.ourAlt ? 'alternative-ours' : legendKind(e.legendLabel);
    e.optional = e.legend.startsWith('alternative');
    e.rel = `Tracks/${tr.folder}/${name}.md`; e.name = name; e.roadmap = tr.slug;
    const key = norm(e.label);
    e.reviewOf = seenLabels.get(key) && seenLabels.get(key).track !== tr ? seenLabels.get(key) : null;
    if (!seenLabels.has(key)) seenLabels.set(key, e);
    e.est = EST_OVERRIDES[tr.slug]?.[e.label] ?? (e.optional ? 0 : e.reviewOf ? EST.review : e.kind === 'subtopic' ? SUBTOPIC_HOURS[tr.slug] : EST.topic);
    notes.push(e);
  });
  for (const e of list) e.parent = e.parentId ? byId.get(e.parentId) : null;
}

// Web Design (custom track)
const wd = { slug: 'web-design', name: 'Web Design', folder: 'Web Design', phase: 'parallel', project: 'Design System and Portfolio Redesign' };
const wdNotes = [];
{
  let order = 0;
  for (const mod of WEB_DESIGN_MODULES) {
    for (const it of mod.items) {
      order++;
      let e;
      if (it.custom) {
        const c = CUSTOM_NODES[it.custom];
        if (!c) throw new Error('missing custom ' + it.custom);
        const resources = c.resources.map(r => { const x = REPLACE.get(r.url); return x ? { type: x.type || r.type, title: x.title, url: x.url, replacedFrom: r.url } : r; });
        e = { id: 'custom-' + it.custom.toLowerCase().replace(/[^a-z0-9]+/g, '-'), kind: 'custom', label: it.custom, title: it.custom, description: c.description, resources, source: null, est: EST.designCustom };
      } else {
        const hits = graphs[it.from].topics.filter(t => t.label === it.label);
        if (hits.length !== 1) throw new Error(`web design pick "${it.label}" in ${it.from}: ${hits.length} matches`);
        e = { ...hits[0], kind: 'subtopic', est: EST.design, from: it.from };
      }
      Object.assign(e, { track: wd, order, module: mod.name, legend: 'core', optional: false, roadmap: it.from || 'custom', name: clean(e.label), parent: null });
      e.rel = `Tracks/${wd.folder}/${e.name}.md`;
      notes.push(e); wdNotes.push(e);
    }
  }
}

// ---------- 2. Schedule ----------
const weeks = [];
const newWeek = (phase, phaseName) => { const w = { n: weeks.length + 1, phase, phaseName, start: addDays(START, weeks.length * 7), learn: [], optional: [], design: [], hours: 0, project: null, sprint: false }; weeks.push(w); return w; };
const phaseOf = (tr, e) => e.foundation ? 'Phase 0: Foundations' : `Phase ${tr.phase}: ${tr.name}`;
const PROJECT_FOR = { 'Phase 0: Foundations': 'Portfolio Site' };

for (const tr of TRACKS) {
  const list = notes.filter(n => n.track === tr);
  if (tr.slug === 'frontend') { let on = true; for (const e of list) { if (e.kind === 'topic' && !on) break; e.foundation = on; if (e.kind === 'topic' && e.label.trim() === FOUNDATIONS_END) on = false; } }
  let w = newWeek(tr.phase, phaseOf(tr, list[0]));
  for (const e of list) {
    const ph = phaseOf(tr, e);
    if (ph !== w.phaseName && w.learn.length) w = newWeek(tr.phase, ph);
    if (e.optional) { w.optional.push(e); e.week = w.n; continue; }
    // continuous filling: an item that doesn't fit spills into the next week (unless < 1 h is left)
    if (LEARN_H - w.hours < Math.min(1, e.est) - 0.01) w = newWeek(tr.phase, ph);
    let left = e.est; const chunks = [];
    while (left > 0.01) {
      if (LEARN_H - w.hours < 0.01) w = newWeek(tr.phase, ph);
      const take = Math.min(left, LEARN_H - w.hours);
      const item = { e, take }; w.learn.push(item); chunks.push({ item, n: w.n });
      w.hours += take; left -= take;
    }
    chunks.forEach((c, i) => { c.item.part = i + 1; c.item.parts = chunks.length; });
    e.week = chunks[0].n; e.weeks = chunks.map(c => c.n);
  }
  // project sprint week at the end of each track
  const s = newWeek(tr.phase, `Phase ${tr.phase}: ${tr.name}`); s.sprint = true;
}
for (const w of weeks) w.project = PROJECT_FOR[w.phaseName] || TRACKS.find(t => w.phaseName.endsWith(t.name))?.project;
// Web Design in parallel from week 1
{
  let wi = 0, h = 0;
  for (const e of wdNotes) {
    if (h + e.est > DESIGN_H + 0.01 && h > 0) { wi++; h = 0; }
    weeks[wi].design.push(e); e.week = weeks[wi].n; h += e.est;
  }
}
const totalWeeks = weeks.length;

// ---------- 3. Write node notes ----------
function nodeNote(e) {
  const prev = preserved(e.rel);
  const fm = {
    id: e.id, track: e.track.name, roadmap: e.roadmap, kind: e.kind,
    module: e.module ?? null,
    parent: e.parent ? link(e.parent.rel, e.parent.label) : null,
    legend: e.legend, optional: e.optional, order: e.order, week: e.week ?? null, est_hours: e.est,
    source: e.source?.page ?? (e.kind === 'custom' ? 'custom (Kruusade vault)' : null),
    source_file: e.source?.file ?? null,
    retrieved: e.source?.retrieved ?? TODAY,
  };
  const lines = ['---'];
  for (const [k, v] of Object.entries(fm)) if (v !== null) lines.push(`${k}: ${y(v)}`);
  lines.push(`status: ${prev?.fm.status ?? '"not-started"'}`);
  lines.push(`verified: ${prev?.fm.verified ?? 'false'}`);
  lines.push(`started: ${prev?.fm.started ?? '""'}`);
  lines.push(`finished: ${prev?.fm.finished ?? '""'}`);
  lines.push(`tags: ${y(['roadmap/' + e.track.slug, 'kind/' + e.kind, ...(e.optional ? ['optional'] : [])])}`);
  lines.push('---', '', `# ${e.label}`, '');

  if (e.kind === 'custom') {
    lines.push('> [!note] Source', '> Custom node written for this vault (not from roadmap.sh). Resources link-checked ' + TODAY + '.', '');
  } else {
    const g = graphs[e.roadmap];
    lines.push('> [!info] Source',
      `> From roadmap.sh: [${g.title}](${e.source.page}) · [content file](${e.source.file}) · retrieved ${e.source.retrieved} · upstream updated ${g.upstreamUpdatedAt.slice(0, 10)}.`,
      '> Personal use only, do not publish. See [[Research/License]].', '');
  }
  if (e.legend === 'alternative') lines.push('> [!tip] Alternative option', '> roadmap.sh marks this as an alternative: pick it *or* the recommended option next to it. Not counted in the schedule; set it to `skip` or do it as a bonus.', '');
  if (e.legend === 'alternative-ours') lines.push('> [!tip] Alternative (our pick)', '> One of several interchangeable vendors or tools in this section. We kept one default and made the rest optional (see [[Research/Tech Decisions]]). Not counted in the schedule.', '');
  if (e.reviewOf) lines.push('> [!abstract] Already covered', `> Learned first in ${link(e.reviewOf.rel, e.reviewOf.track.name + ': ' + e.reviewOf.label)}. Here it's a quick review (${EST.review} h) from the ${e.track.name} angle.`, '');

  lines.push('## Summary', '', e.description || '_No description upstream._', '');
  lines.push('## Resources', '');
  if (!e.resources.length) lines.push('_None listed upstream yet._', '');
  for (const t of TYPE_ORDER) {
    const rs = e.resources.filter(r => r.type === t);
    if (!rs.length) continue;
    lines.push(`### ${TYPE_NAME[t]}`);
    for (const r of rs) lines.push(`- [ ] [${r.title.replace(/[\[\]]/g, '')}](${r.url})${r.replacedFrom ? ` <!-- updated link; was ${r.replacedFrom} -->` : ''}`);
    lines.push('');
  }
  const kids = notes.filter(n => n.parent === e);
  lines.push('## Related', '');
  if (e.parent) lines.push(`- Part of: ${link(e.parent.rel, e.parent.label)}`);
  if (kids.length) lines.push(`- Subtopics: ${kids.map(k => link(k.rel, k.label)).join(' · ')}`);
  const also = notes.filter(n => n !== e && n.reviewOf === e);
  if (also.length) lines.push(`- Also on: ${also.map(n => link(n.rel, n.track.name)).join(' · ')}`);
  if (e.week) lines.push(`- Scheduled: ${(e.weeks?.length ? e.weeks : [e.week]).map(n => link(`Program/Weeks/Week ${String(n).padStart(2, '0')}`, 'Week ' + n)).join(' · ')}`);
  lines.push(`- Track: ${link(`Tracks/${e.track.folder}/_${e.track.name}`, e.track.name + ' overview')}`, '');
  lines.push('## My notes', '', prev?.notes ?? '<!-- Your own notes. The app edits only this section; regeneration keeps it. -->\n');
  return lines.join('\n');
}
for (const e of notes) write(e.rel, nodeNote(e));

// ---------- 4. Track overview notes ----------
for (const tr of [...TRACKS, wd]) {
  const list = notes.filter(n => n.track === tr);
  const core = list.filter(n => !n.optional);
  const hrs = core.reduce((a, n) => a + n.est, 0);
  const L = ['---', `track: ${y(tr.name)}`, 'kind: "overview"', '---', '', `# ${tr.name}`, ''];
  if (tr === wd) {
    L.push('Custom track. roadmap.sh has no Web Design roadmap, so this is a curated pick from [UX Design](https://roadmap.sh/ux-design) and [Design System](https://roadmap.sh/design-system), plus our own nodes for gaps. See [[Research/Web Design Track]].', '');
    L.push(`Runs alongside the main tracks at ${DESIGN_H} h/week. **${list.length} nodes · ~${hrs} h**.`, '');
    for (const mod of WEB_DESIGN_MODULES) {
      L.push(`## ${mod.name}`, '');
      for (const n of list.filter(n => n.module === mod.name)) L.push(`- ${link(n.rel, n.label)}${n.kind === 'custom' ? ' *(ours)*' : ''} · week ${n.week}`);
      L.push('');
    }
  } else {
    const g = graphs[tr.slug];
    L.push(`Source: [roadmap.sh/${tr.slug}](https://roadmap.sh/${tr.slug}) · upstream updated ${g.upstreamUpdatedAt.slice(0, 10)} · retrieved ${g.retrieved}.`, '');
    L.push(`**${list.length} nodes** (${list.filter(n => n.optional).length} alternatives, ${list.filter(n => n.reviewOf).length} reviews of earlier tracks) · **~${hrs} h** scheduled · project: ${link('Projects/' + tr.project, tr.project)}`, '');
    for (const t of list.filter(n => n.kind === 'topic')) {
      L.push(`## ${t.label}`, '', `- ${link(t.rel, t.label)} · week ${t.week}`);
      for (const k of list.filter(n => n.parent === t)) L.push(`  - ${link(k.rel, k.label)}${k.optional ? ' *(alternative)*' : ''}${k.reviewOf ? ' *(review)*' : ''}`);
      L.push('');
    }
  }
  write(`Tracks/${tr.folder}/_${tr.name}.md`, L.join('\n'));
}

// ---------- 5. Program ----------
const pad = n => String(n).padStart(2, '0');
const phases = [];
for (const w of weeks) { const p = phases.find(p => p.name === w.phaseName); if (p) p.end = w.n; else phases.push({ name: w.phaseName, start: w.n, end: w.n, project: w.project }); }
const wdEnd = Math.max(...wdNotes.map(n => n.week));

for (const w of weeks) {
  const end = addDays(w.start, 6);
  const L = ['---', `week: ${w.n}`, `phase: ${y(w.phaseName)}`, `start: ${iso(w.start)}`, `end: ${iso(end)}`, `sprint: ${w.sprint}`, '---', '',
    `# Week ${w.n}: ${w.sprint ? 'Project sprint' : w.phaseName}`, '',
    `${iso(w.start)} → ${iso(end)} · ${w.phaseName} · ${link('Program/Schedule', 'Schedule')}`, ''];
  if (w.sprint) {
    L.push(`## Project sprint (${LEARN_H + PROJECT_H} h)`, '', `No new topics this week. Finish and ship ${link('Projects/' + w.project, w.project)}, write its README, and check the milestone in ${link('Program/Milestones', 'Milestones')}.`, '');
  } else {
    L.push(`## Learn (${w.hours} h)`, '');
    for (const { e, take, part, parts } of w.learn) L.push(`- [ ] ${link(e.rel, e.label)}${parts > 1 ? ` (part ${part}/${parts})` : ''} · ${+take.toFixed(2)} h${e.reviewOf ? ' · review' : ''}`);
    L.push('');
    if (w.optional.length) { L.push('### Alternatives (optional, pick if relevant)', ''); for (const e of w.optional) L.push(`- ${link(e.rel, e.label)}`); L.push(''); }
    L.push(`## Project (${PROJECT_H} h)`, '', `- [ ] Apply this week's topics to ${link('Projects/' + w.project, w.project)}`, '');
  }
  const wp = WEEK_PICKS.get(w.n);
  if (wp) {
    const noteFor = id => { const n = notes.find(x => x.id === id); return n ? ` · for ${link(n.rel, n.label)}` : ''; };
    const pickLine = p => `- [ ] [${p.title.replace(/[\[\]]/g, '')}](${p.url})${p.length ? ` · ${p.length}` : ''}${p.cost === 'free-tier' ? ' · free tier' : ''}${p.nodeId ? noteFor(p.nodeId) : ''}`;
    L.push('## This week’s picks', '', wp.note ? `> ${wp.note}` : '', '');
    for (const [h, list] of [['Watch', wp.watch], ['Read', wp.read], ['Practice', wp.practice]]) if (list?.length) L.push(`### ${h}`, ...list.map(pickLine), '');
  }
  if (w.design.length) {
    L.push(`## Web Design (${DESIGN_H} h)`, '');
    for (const e of w.design) L.push(`- [ ] ${link(e.rel, e.label)} · ${e.est} h`);
    L.push('');
  }
  L.push('## Review', '', '- What clicked:', '- What was hard:', '- Carry over to next week:', '');
  write(`Program/Weeks/Week ${pad(w.n)}.md`, L.join('\n'));
}

{
  const L = ['# Schedule', '', `Pace: **10 h/week**: ${LEARN_H} h main-track study + ${PROJECT_H} h project + ${DESIGN_H} h Web Design. Starts Monday ${iso(START)}. Total **${totalWeeks} weeks** (ends ${iso(addDays(START, totalWeeks * 7 - 1))}).`, '',
    'Estimates: topic 1 h, subtopic 1.5 h, review of an earlier-track topic 0.5 h, Web Design node 1–1.5 h. Alternatives are optional and not counted. If a week runs over, just carry it: the schedule is a guide, the map is the truth.', '',
    '## Phases', '', '| Phase | Weeks | Dates | Project |', '|---|---|---|---|'];
  for (const p of phases) L.push(`| ${p.name} | ${p.start}–${p.end} | ${iso(weeks[p.start - 1].start)} → ${iso(addDays(weeks[p.end - 1].start, 6))} | ${link('Projects/' + p.project, p.project)} |`);
  L.push(`| Web Design (parallel) | 1–${wdEnd} | ${iso(START)} → ${iso(addDays(weeks[wdEnd - 1].start, 6))} | ${link('Projects/' + wd.project, wd.project)} |`, '');
  const mainH = notes.filter(n => n.track !== wd).reduce((a, n) => a + n.est, 0);
  const at = h => Math.ceil(mainH / (h - PROJECT_H - DESIGN_H)) + TRACKS.length;
  L.push('## Too long? Ways to shorten', '', `Main tracks total **~${Math.round(mainH)} h** of study. Weeks needed at other paces (same 2 h project + 2 h design):`, '',
    '| Pace | Weeks (approx.) | Months |', '|---|---|---|',
    ...[10, 12, 15, 20].map(h => `| ${h} h/week | ${at(h)} | ≈ ${Math.round(at(h) / 4.35)} months |`), '',
    '- Skip the AI-in-development nodes in Frontend/Backend that AI Engineer covers anyway.',
    '- Treat "Order not strict / learn anytime" nodes as optional.',
    '- Stop Backend after Scaling Databases and treat the rest as reference.',
    '- Edit pace in `research/build-vault.mjs` (`LEARN_H`, `PROJECT_H`, `DESIGN_H`) and regenerate. Progress is kept.', '');
  L.push('## Weeks', '');
  for (const w of weeks) L.push(`- ${link(`Program/Weeks/Week ${pad(w.n)}`, `Week ${w.n}`)} · ${iso(w.start)} · ${w.sprint ? '**project sprint**' : `${w.learn.map(x => x.e.label).filter((v, i, a) => a.indexOf(v) === i).length} topics`}${w.design.length ? ` + ${w.design.length} design` : ''} · ${w.phaseName}`);
  L.push('');
  write('Program/Schedule.md', L.join('\n'));
}
{
  const L = ['# Milestones', '', 'Tick when done. Each phase ends with a shipped project on GitHub (public repo is fine for *your* code; keep roadmap.sh content out of it, see [[Research/License]]).', ''];
  for (const p of phases) L.push(`- [ ] **Week ${p.end}**: ${p.name} complete · ${link('Projects/' + p.project, p.project)} shipped with README + live link`);
  L.push(`- [ ] **Week ${wdEnd}**: Web Design track complete · ${link('Projects/' + wd.project, wd.project)}`, '- [ ] **Later**: Discord bot (Phase 4) · [[Projects/Discord Bot]]', '');
  write('Program/Milestones.md', L.join('\n'));
}
if (!fs.existsSync(path.join(VAULT, 'Program/Progress Log.md'))) {
  write('Program/Progress Log.md', ['# Progress log', '', 'Append-only. The app adds one line per status change; streaks are counted from here. Format:', '`- YYYY-MM-DD HH:MM · [[note]] · old → new`', '', '<!-- log -->', ''].join('\n'));
}
write('Program/Progress.base', [
  'filters:',
  '  and:',
  '    - file.inFolder("Tracks")',
  '    - kind != "overview"',
  'views:',
  ...[...TRACKS, wd].flatMap(t => [
    '  - type: table',
    `    name: ${t.name}`,
    '    filters:',
    '      and:',
    `        - track == "${t.name}"`,
    '    order:',
    '      - file.name',
    '      - status',
    '      - week',
    '      - est_hours',
    '      - verified',
  ]),
  '',
].join('\n'));

// ---------- 6. Projects ----------
const find = (trackName, q) => notes.find(n => n.track.name === trackName && !n.optional && n.label.toLowerCase() === q.toLowerCase())
  || notes.find(n => n.track.name === trackName && n.label.toLowerCase().includes(q.toLowerCase()));
const unresolved = [];
const skills = (trackName, qs) => qs.map(q => { const n = find(trackName, q); if (!n) { unresolved.push(`${trackName}: ${q}`); return null; } return link(n.rel, n.label); }).filter(Boolean);
const PROJECTS = [
  { name: 'Portfolio Site', phase: 'Phase 0: Foundations', pitch: 'A hand-coded personal site in Kruusade style: home, about, projects, contact. No framework. Deployed on GitHub Pages or Cloudflare Pages.', skills: [['Frontend', ['HTML', 'CSS', 'JavaScript', 'Git', 'GitHub', 'Accessibility']], ['Web Design', ['Responsive and Mobile-First Design', 'Visual Hierarchy', 'Layout and Grid Systems', 'Type Scale and Pairing', 'Color Contrast and Accessibility']]] },
  { name: 'React API App', phase: 'Phase 1: Frontend', pitch: 'A React + TypeScript app built on a public API (for example a game, music or weather API), with search, loading and error states, and tests.', skills: [['Frontend', ['React', 'Type Checkers', 'Tailwind', 'Vite', 'Vitest', 'Web APIs']]] },
  { name: 'Full-Stack App', phase: 'Phase 2: Backend', pitch: 'Your own API and database behind the Phase 1 app: accounts, saved data, deployed with Docker.', skills: [['Backend', ['JavaScript', 'PostgreSQL', 'REST', 'JWT', 'Redis']]] },
  { name: 'Vault Assistant (RAG)', phase: 'Phase 3: AI Engineer', pitch: 'An assistant that answers questions from this vault: embeds the notes, retrieves the right ones, and cites them. Becomes the brain of the Discord bot.', skills: [['AI Engineer', ['Embeddings', 'Vector Database', 'RAG', 'Prompt Engineering', 'Agents']]] },
  { name: 'Design System and Portfolio Redesign', phase: 'Web Design (parallel)', pitch: 'A small Figma design system (tokens, type, colour, buttons, cards, forms), then a redesign of the Portfolio Site using it, written up as a case study.', skills: [['Web Design', ['Token', 'Figma Auto Layout and Components', 'Buttons', 'Cards', 'Forms', 'Portfolio Case Studies']]] },
  { name: 'Kruusade Roadmap App', phase: 'Meta (this app)', pitch: 'The desktop app that reads this vault: Tauri + React + TypeScript. Building it is practice in itself.', skills: [['Frontend', ['React', 'Type Checkers']], ['Backend', ['Rust']]] },
  { name: 'Discord Bot', phase: 'Phase 4 (later)', pitch: "Phone access: today's lesson, mark nodes done, reminders, ask the vault. Private server or DMs only (license).", skills: [['Backend', ['JavaScript', 'REST']], ['AI Engineer', ['RAG']]] },
];
for (const p of PROJECTS) {
  const L = ['---', `phase: ${y(p.phase)}`, 'status: "idea"', 'repo: ""', 'live: ""', 'kind: "project"', '---', '', `# ${p.name}`, '', p.pitch, '', '## Skills used', ''];
  for (const [t, qs] of p.skills) { const s = skills(t, qs); if (s.length) L.push(`- **${t}:** ${s.join(' · ')}`); }
  L.push('', '## Plan', '', '- [ ] Scope (one paragraph)', '- [ ] Repo created', '- [ ] MVP', '- [ ] README + screenshots', '- [ ] Deployed', '', '## Log', '', '## My notes', '');
  const rel = `Projects/${p.name}.md`;
  const brief = path.join(LIB, 'program', 'projects', `${p.name}.md`);
  if (fs.existsSync(brief)) {
    const old = fs.existsSync(path.join(VAULT, rel)) ? fs.readFileSync(path.join(VAULT, rel), 'utf8') : '';
    const keep = name => { const m = old.match(new RegExp(`^## ${name}\\s*$([\\s\\S]*?)(?=^## |(?![\\s\\S]))`, 'm')); return m ? m[1].trim() : ''; };
    let text = fs.readFileSync(brief, 'utf8').replace(/\r\n/g, '\n').replace(/\s*$/, '\n');
    for (const name of ['Log', 'My notes']) if (!new RegExp(`^## ${name}\\s*$`, 'm').test(text)) text += `\n## ${name}\n\n${keep(name)}${keep(name) ? '\n' : ''}`;
    // keep repo / live / status the user filled in
    for (const k of ['status', 'repo', 'live']) { const m = old.match(new RegExp(`^${k}: (.*)$`, 'm')); if (m && m[1] !== '""' && m[1] !== '"idea"') text = text.replace(new RegExp(`^${k}: .*$`, 'm'), `${k}: ${m[1]}`); }
    write(rel, text);
  } else if (!fs.existsSync(path.join(VAULT, rel))) write(rel, L.join('\n'));
}
if (!fs.existsSync(path.join(VAULT, 'Projects/_Ideas.md'))) write('Projects/_Ideas.md', '# Project ideas\n\nDrop raw ideas here. When one gets serious, give it its own note in `Projects/` and link the skills it uses.\n\n- \n');

// ---------- 7. App data ----------
fs.mkdirSync(path.join(DATA, 'layouts'), { recursive: true });
// One flat format for every layout: nodes {id,type,label,x,y,w,h,style,links,href,legend...}, edges {id,source,target,sourceHandle,targetHandle,dashed}
for (const tr of TRACKS) {
  const g = graphs[tr.slug];
  fs.writeFileSync(path.join(DATA, 'layouts', `${tr.slug}.json`), JSON.stringify({ slug: tr.slug, title: g.title, dimensions: g.dimensions, nodes: g.nodes, edges: g.edges }));
}
// Web Design layout is built by the Hermes session (research/library/web-design-layout/).
const WD_LAYOUT = path.join(RESEARCH, 'library', 'web-design-layout', 'web-design.json');
let wdLayout = null;
if (fs.existsSync(WD_LAYOUT)) {
  const L = JSON.parse(fs.readFileSync(WD_LAYOUT, 'utf8'));
  const ids = new Set(wdNotes.map(n => n.id));
  const clickable = L.nodes.filter(n => n.type === 'topic' || n.type === 'subtopic');
  const unknown = clickable.filter(n => !ids.has(n.id)).map(n => n.id);
  const missing = [...ids].filter(id => !clickable.some(n => n.id === id));
  if (unknown.length || missing.length) console.log('WEB DESIGN LAYOUT MISMATCH  unknown:', unknown, ' missing:', missing);
  fs.copyFileSync(WD_LAYOUT, path.join(DATA, 'layouts', 'web-design.json'));
  wdLayout = 'layouts/web-design.json';
}
// Reference maps (read-only, no notes): layout + topic content in one file.
const REFERENCE = [{ slug: 'html', name: 'HTML' }, { slug: 'css', name: 'CSS' }, { slug: 'ux-design', name: 'UX Design' }, { slug: 'design-system', name: 'Design System' }];
fs.mkdirSync(path.join(DATA, 'reference'), { recursive: true });
for (const r of REFERENCE) {
  const g = load(r.slug);
  fs.writeFileSync(path.join(DATA, 'reference', `${r.slug}.json`), JSON.stringify({ slug: r.slug, title: g.title, description: g.description, dimensions: g.dimensions, nodes: g.nodes, edges: g.edges, topics: g.topics }));
}
const index = {
  generated: TODAY, vault: 'vault', hoursPerWeek: 10, start: iso(START), totalWeeks,
  tracks: [...TRACKS, wd].map(t => ({ slug: t.slug, name: t.name, folder: t.folder, layout: t === wd ? wdLayout : `layouts/${t.slug}.json` })),
  nodes: notes.map(n => ({ id: n.id, track: n.track.slug, label: n.label, note: n.rel, kind: n.kind, optional: n.optional, week: n.week ?? null, weeks: n.weeks ?? (n.week ? [n.week] : []), est: n.est, module: n.module ?? null })),
  reference: REFERENCE.map(r => ({ slug: r.slug, name: r.name, layout: `reference/${r.slug}.json` })),
};
fs.writeFileSync(path.join(DATA, 'index.json'), JSON.stringify(index, null, 1));

// ---------- report ----------
console.log('notes:', notes.length, '| weeks:', totalWeeks, '| web design ends week', wdEnd);
for (const p of phases) console.log(' ', p.name, `weeks ${p.start}-${p.end}`);
for (const tr of [...TRACKS, wd]) { const l = notes.filter(n => n.track === tr); console.log(' ', tr.name, l.length, 'nodes,', l.filter(n => n.optional).length, 'alt,', l.filter(n => n.reviewOf).length, 'review,', l.reduce((a, n) => a + n.est, 0), 'h'); }
if (unresolved.length) console.log('UNRESOLVED project skills:', unresolved);

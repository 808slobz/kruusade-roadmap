// Builds research/data/<track>.json from the roadmap.sh graph API + repo content files.
// Personal use only (see research/LICENSE-NOTES.md). Run: node build-dataset.mjs
import fs from 'node:fs';
import path from 'node:path';

const ROOT = path.dirname(new URL(import.meta.url).pathname).replace(/^\/([A-Z]:)/, '$1');
const TRACKS = ['frontend', 'backend', 'ai-engineer', 'ux-design', 'design-system', 'html', 'css'];
const RETRIEVED = new Date().toLocaleDateString('en-CA');
const RES_RE = /^-\s*\[@([a-z]+)@([^\]]+)\]\(([^)]+)\)/;
// Link swaps verified by the Hermes session (dead / paid / paywalled -> free). Keeps the old URL as replacedFrom.
const REP_FILE = path.join(ROOT, 'library', 'replacements', 'replacements.json');
const REPLACE = new Map(fs.existsSync(REP_FILE) ? JSON.parse(fs.readFileSync(REP_FILE, 'utf8')).items.filter(i => i.replacement?.url).map(i => [i.oldUrl, i.replacement]) : []);
let swapped = 0;

fs.mkdirSync(path.join(ROOT, 'data'), { recursive: true });
const stats = [];

for (const slug of TRACKS) {
  const graph = JSON.parse(fs.readFileSync(path.join(ROOT, 'graphs', `${slug}.json`), 'utf8'));
  const dir = path.join(ROOT, 'upstream', 'roadmaps', slug, 'content');
  const byId = new Map();
  for (const f of fs.readdirSync(dir)) {
    const m = f.match(/^(.+)@(.+)\.md$/);
    if (m) byId.set(m[2], { file: f, slugName: m[1] });
  }

  const topics = [];
  const missing = [];
  const resTypes = {};
  for (const n of graph.nodes) {
    if (!['topic', 'subtopic'].includes(n.type)) continue;
    const hit = byId.get(n.id);
    if (!hit) { missing.push(n.data?.label); continue; }
    const raw = fs.readFileSync(path.join(dir, hit.file), 'utf8').replace(/\r/g, '');
    const lines = raw.split('\n');
    const title = (lines.find(l => l.startsWith('# ')) || '').slice(2).trim() || n.data?.label;
    const resources = [];
    const body = [];
    for (const l of lines) {
      const r = l.match(RES_RE);
      if (r) {
        const url = r[3].trim(), rep = REPLACE.get(url);
        const res = rep ? { type: rep.type || r[1], title: rep.title, url: rep.url, replacedFrom: url } : { type: r[1], title: r[2].trim(), url };
        if (rep) swapped++;
        resources.push(res); resTypes[res.type] = (resTypes[res.type] || 0) + 1;
      }
      else if (!l.startsWith('# ') && !/^Visit the following resources/i.test(l)) body.push(l);
    }
    topics.push({
      id: n.id,
      kind: n.type,
      label: n.data?.label,
      title,
      description: body.join('\n').trim(),
      resources,
      source: {
        page: `https://roadmap.sh/${slug}`,
        file: `https://github.com/kamranahmedse/developer-roadmap/blob/master/roadmaps/${slug}/content/${encodeURIComponent(hit.file)}`,
        retrieved: RETRIEVED,
      },
    });
  }

  const out = {
    slug,
    title: graph.title?.page,
    description: graph.description,
    upstreamUpdatedAt: graph.updatedAt,
    retrieved: RETRIEVED,
    dimensions: graph.dimensions,
    nodes: graph.nodes.map(n => ({
      id: n.id, type: n.type, label: n.data?.label ?? null,
      // `position` is authoritative; positionAbsolute/measured are stale editor leftovers.
      x: n.position?.x, y: n.position?.y,
      w: n.style?.width ?? n.width ?? n.measured?.width, h: n.style?.height ?? n.height ?? n.measured?.height,
      style: n.data?.style ?? null, links: n.data?.links ?? null, href: n.data?.href ?? null,
      legends: n.data?.legends ?? null, legend: n.data?.legend?.label ?? null, legendColor: n.data?.legend?.color ?? null, legendPos: n.data?.legend?.position ?? null,
    })),
    edges: graph.edges.map(e => ({ id: e.id, source: e.source, target: e.target, sourceHandle: e.sourceHandle, targetHandle: e.targetHandle, dashed: e.data?.edgeStyle === 'dashed' || e.style?.strokeDasharray !== '0' })),
    topics,
    missing,
  };
  fs.writeFileSync(path.join(ROOT, 'data', `${slug}.json`), JSON.stringify(out, null, 1));
  const totalRes = topics.reduce((a, t) => a + t.resources.length, 0);
  const noDesc = topics.filter(t => t.description.length < 20).length;
  stats.push({ slug, title: out.title, topics: topics.length, resources: totalRes, resTypes, noDesc, missing });
}
fs.writeFileSync(path.join(ROOT, 'data', '_stats.json'), JSON.stringify(stats, null, 1));
console.log('link swaps applied:', swapped);
console.table(stats.map(s => ({ ...s, resTypes: JSON.stringify(s.resTypes), missing: s.missing.join('; ') })));

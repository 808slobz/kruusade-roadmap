import { useEffect, useMemo, useRef, useState } from 'react'
import RoadmapMap, { bounds } from '../components/RoadmapMap'
import Drawer from '../components/Drawer'
import { go, nodeLink, setParam, useRoute } from '../lib/router'
import { getState, loadLayout, setStatus, statusOf, trackProgress, useStore, embedUrl } from '../lib/store'
import { openReader } from '../lib/backend'
import type { Layout, Status } from '../lib/types'

const SUBTITLE: Record<string, string> = {
  frontend: 'Step by step guide to becoming a modern frontend developer in 2026',
  backend: 'Step by step guide to becoming a modern backend developer in 2026',
  'ai-engineer': 'Step by step guide to becoming an AI engineer in 2026',
  'web-design': 'Our own track: visual design, UX and design systems for the web',
  html: 'Reference map: everything about HTML', css: 'Reference map: everything about CSS',
  'ux-design': 'Reference map: behaviour-driven UX design', 'design-system': 'Reference map: building a design system',
}
const FAQ: Record<string, string> = {
  frontend: 'Frontend is everything the user sees and touches in the browser: structure (HTML), style (CSS), behaviour (JavaScript), plus the frameworks, tooling, testing and performance work that turn pages into apps.',
  backend: 'Backend is the server side: languages, databases, APIs, authentication, caching, testing, scaling and deployment. It is what stores data and does the work behind the interface.',
  'ai-engineer': 'AI engineering is building products on top of existing models: prompting, embeddings, vector search, RAG, agents, safety and evaluation. Not training models from scratch.',
  'web-design': 'Web design here means the visual and UX craft behind good sites: hierarchy, layout, type, colour, flows, Figma, responsive and motion, and design systems. It runs alongside the main tracks at 2 h a week.',
}
const LIB_TRACKS: Record<string, string[]> = { frontend: ['foundations', 'frontend'], backend: ['backend'], 'ai-engineer': ['ai-engineer'], 'web-design': ['web-design'] }
const MILESTONES = ['Getting Started', 'Halfway', 'Almost There', 'Complete']

export default function Roadmap() {
  useStore(s => s.version)
  const route = useRoute()
  const slug = route.slug ?? 'frontend'
  const nodeId = route.params.get('node')
  const s = getState()
  const track = s.index?.tracks.find(t => t.slug === slug)
  const refTrack = s.index?.reference.find(t => t.slug === slug)
  const name = track?.name ?? refTrack?.name ?? slug
  const isVault = !!track

  const [layout, setLayout] = useState<Layout | null>(null)
  const [tab, setTab] = useState<'map' | 'projects' | 'resources'>('map')
  const [hideOpt, setHideOpt] = useState(() => localStorage.getItem('hideOptional') === '1')
  const [faq, setFaq] = useState(false)
  const [menu, setMenu] = useState(false)
  const [confirmReset, setConfirmReset] = useState(false)
  const [zoomMode, setZoomMode] = useState<'fit' | number>('fit')
  const [width, setWidth] = useState(900)
  const hovered = useRef<string | null>(null)
  const scroller = useRef<HTMLDivElement>(null)
  const mapBox = useRef<HTMLDivElement>(null)

  useEffect(() => { setLayout(null); setTab('map'); loadLayout(slug).then(setLayout) }, [slug])
  useEffect(() => { localStorage.setItem('hideOptional', hideOpt ? '1' : '0') }, [hideOpt])
  useEffect(() => {
    const el = mapBox.current
    if (!el) return
    const ro = new ResizeObserver(() => setWidth(el.clientWidth))
    ro.observe(el); return () => ro.disconnect()
  }, [layout, tab])

  const b = useMemo(() => (layout ? bounds(layout) : null), [layout])
  const fit = b ? Math.min(1.1, Math.max(0.35, (width - 8) / b.width)) : 1
  const zoom = zoomMode === 'fit' ? fit : zoomMode

  const idx = useMemo(() => new Map((s.index?.nodes ?? []).filter(n => n.track === slug).map(n => [n.id, n])), [slug, s.index])
  // ▶ badge like roadmap.sh: only where a featured video exists (a week pick with a video anchored to the node)
  const videoSet = useMemo(() => {
    const set = new Set<string>()
    for (const w of s.weekPicks) for (const p of w.watch) if (p.nodeId && (p.videoId || p.embedUrl)) set.add(p.nodeId)
    return set
  }, [s.weekPicks])
  const refTopics = useMemo(() => new Set((layout?.topics ?? []).map(t => t.id)), [layout])

  // open node from route: scroll it into view
  useEffect(() => {
    if (!nodeId || !layout || !b || !scroller.current || !mapBox.current) return
    const n = layout.nodes.find(x => x.id === nodeId)
    if (!n) return
    const top = mapBox.current.offsetTop + (n.y - b.oy) * zoom - scroller.current.clientHeight / 3
    scroller.current.scrollTo({ top, behavior: 'smooth' })
  }, [nodeId, layout, zoom])

  const open = (id: string) => setParam('node', id)
  const close = () => setParam('node', null)
  const keyFor = (id: string) => `${slug}:${id}`
  const quick = (id: string) => setStatus(keyFor(id), statusOf(keyFor(id)) === 'done' ? 'not-started' : 'done')

  useEffect(() => {
    const k = (e: KeyboardEvent) => {
      if ((e.target as HTMLElement)?.closest('input,textarea')) return
      if (e.key === 'Escape') { if (nodeId) close(); setMenu(false); return }
      const id = hovered.current ?? nodeId
      if (!id || !idx.has(id)) return
      const map: Record<string, Status> = { l: 'in-progress', d: 'done', s: 'skip', r: 'not-started' }
      const st = map[e.key.toLowerCase()]
      if (st && !e.ctrlKey && !e.metaKey) setStatus(keyFor(id), statusOf(keyFor(id)) === st ? 'not-started' : st)
    }
    window.addEventListener('keydown', k); return () => window.removeEventListener('keydown', k)
  }, [nodeId, idx])

  const prog = isVault ? trackProgress(slug) : null
  const projects = s.projects.filter(p => p.skills.some(id => idx.has(id)))
  const lib = s.library.filter(i => (LIB_TRACKS[slug] ?? []).includes(i.track))

  const resetTrack = async () => { for (const n of idx.values()) if (statusOf(keyFor(n.id)) !== 'not-started') await setStatus(keyFor(n.id), 'not-started'); setConfirmReset(false); setMenu(false) }
  const exportCsv = () => {
    const rows = [['id', 'label', 'status', 'week', 'started', 'finished'], ...[...idx.values()].map(n => { const fm = s.notes.get(keyFor(n.id))?.fm ?? {}; return [n.id, n.label, statusOf(keyFor(n.id)), String(n.week ?? ''), fm.started ?? '', fm.finished ?? ''] })]
    const blob = new Blob([rows.map(r => r.map(c => `"${String(c).replace(/"/g, '""')}"`).join(',')).join('\n')], { type: 'text/csv' })
    const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = `${slug}-progress.csv`; a.click(); setMenu(false)
  }
  const onLink = (url: string) => {
    const m = url.match(/roadmap\.sh\/([\w-]+)\/?$/)
    const internal = m && [...(s.index?.tracks ?? []), ...(s.index?.reference ?? [])].find(t => t.slug === m[1])
    if (internal) go('roadmap/' + internal.slug); else if (url) openReader(url, 'roadmap.sh')
  }

  return (
    <div className="roadmap-page">
      <div className="page-scroll" ref={scroller} onClick={() => nodeId && close()}>
        <div className="rm-head">
          <h1 className="rm-title">{name}</h1>
          <p className="rm-sub">{SUBTITLE[slug] ?? ''}</p>
          <div className="rm-tabs">
            <button className={tab === 'map' ? 'on' : ''} onClick={() => setTab('map')}>◫ Roadmap</button>
            {isVault && <button className={tab === 'projects' ? 'on' : ''} onClick={() => setTab('projects')}>◇ Projects</button>}
            {isVault && <button className={tab === 'resources' ? 'on' : ''} onClick={() => setTab('resources')}>❒ Resources</button>}
            <div className="spacer" />
            {isVault && <label className="toggle"><input type="checkbox" checked={hideOpt} onChange={e => setHideOpt(e.target.checked)} /> Hide optional</label>}
          </div>
        </div>

        {tab === 'map' && (
          <>
            <div className="rm-card glass">
              {prog && (
                <div className="progress-strip" onClick={e => e.stopPropagation()}>
                  {MILESTONES.map((m, i) => {
                    const fill = Math.max(0, Math.min(1, prog.pct * 4 - i))
                    return <div key={m} className="seg-bar"><div className="seg-fill" style={{ width: `${fill * 100}%` }} /><span>{m}</span></div>
                  })}
                  <div className="prog-text"><b>{prog.done}</b> of {prog.total} done{prog.learning ? ` · ${prog.learning} learning` : ''}</div>
                  <div className="menu-wrap">
                    <button className="icon-btn" onClick={() => setMenu(m => !m)}>…</button>
                    {menu && (
                      <div className="menu glass">
                        <button onClick={exportCsv}>Export progress (CSV)</button>
                        {!confirmReset ? <button onClick={() => setConfirmReset(true)}>Reset progress…</button>
                          : <button className="danger" onClick={resetTrack}>Yes, reset {name}</button>}
                      </div>
                    )}
                  </div>
                </div>
              )}
              <button className="faq" onClick={() => setFaq(f => !f)}>
                <span>ⓘ What is {name} and what will I learn?</span><span>{faq ? '▴' : '▾'}</span>
              </button>
              {faq && <div className="faq-body">{FAQ[slug] ?? 'A reference map from roadmap.sh. Click any node to read it; progress is tracked on the four main tracks.'}{isVault && ` · ${idx.size} nodes, ~${Math.round([...idx.values()].reduce((a, n) => a + n.est, 0))} h scheduled.`}</div>}
            </div>

            <div className="map-box" ref={mapBox}>
              {!layout && <div className="muted pad">Loading map…</div>}
              {layout && (
                <div className="map-center">
                  <RoadmapMap
                    layout={layout} zoom={zoom} hideOptional={hideOpt} selected={nodeId}
                    statuses={id => (isVault && idx.has(id) ? statusOf(keyFor(id)) : null)}
                    clickable={id => (isVault ? idx.has(id) : refTopics.has(id))}
                    optional={id => !!idx.get(id)?.optional}
                    hasVideo={id => videoSet.has(id)}
                    onOpen={id => open(id)}
                    onQuickStatus={id => isVault && quick(id)}
                    onHover={id => (hovered.current = id)}
                    onLink={onLink}
                  />
                </div>
              )}
              <div className="map-hint caption">Click a topic to open it · right-click = done · hover + L / D / S / R</div>
            </div>
          </>
        )}

        {tab === 'projects' && (
          <div className="grid-cards">
            {projects.map(p => (
              <button key={p.name} className="card glass" onClick={() => go('projects?p=' + encodeURIComponent(p.name))}>
                <div className="kicker sm">{p.phase}</div><h3>{p.name}</h3><p className="muted">{p.pitch.slice(0, 180)}…</p>
                <div className="caption">{p.skills.filter(id => idx.has(id)).length} skills from this track</div>
              </button>
            ))}
            {!projects.length && <div className="muted">No projects use this track yet.</div>}
          </div>
        )}

        {tab === 'resources' && (
          <div className="grid-cards">
            {lib.map(i => (
              <button key={i.url} className="card glass" onClick={() => {
                const e = embedUrl({ url: i.url, audit: i.embedUrl ? { kind: 'youtube', status: 'ok', cost: 'free', embedUrl: i.embedUrl, embeddable: i.embeddable } : undefined })
                if (e) go('videos?play=' + encodeURIComponent(i.url)); else go('library?q=' + encodeURIComponent(i.title))
              }}>
                <div className="kicker sm">{i.category} · {i.provider ?? ''}</div><h3>{i.title}</h3><p className="muted">{i.why}</p>
              </button>
            ))}
          </div>
        )}
      </div>

      {tab === 'map' && layout && (
        <div className="zoom-ctl glass">
          <button onClick={() => setZoomMode(Math.max(0.3, +(zoom - 0.1).toFixed(2)))} title="Zoom out">−</button>
          <button onClick={() => setZoomMode('fit')} className={zoomMode === 'fit' ? 'on' : ''} title="Fit to width">Fit</button>
          <button onClick={() => setZoomMode(Math.min(2, +(zoom + 0.1).toFixed(2)))} title="Zoom in">+</button>
        </div>
      )}
      {nodeId && <div className="dim" onClick={close} />}
      {nodeId && <Drawer key={nodeId} track={slug} id={nodeId} layout={layout} onClose={close} />}
    </div>
  )
}

export function RoadmapsIndex() {
  useStore(s => s.version)
  const s = getState()
  return (
    <div className="page-scroll pad-page">
      <div className="kicker">Roadmaps</div>
      <h1 className="page-title">Pick a track</h1>
      <div className="grid-cards">
        {s.index?.tracks.map(t => {
          const p = trackProgress(t.slug)
          return (
            <button key={t.slug} className="card glass track-card" onClick={() => go('roadmap/' + t.slug)}>
              <h3>{t.name}</h3><p className="muted">{SUBTITLE[t.slug]}</p>
              <div className="bar"><div style={{ width: `${p.pct * 100}%` }} /></div>
              <div className="caption">{p.done} of {p.total} done</div>
            </button>
          )
        })}
      </div>
      <div className="side-caption big">Reference maps</div>
      <div className="grid-cards">
        {s.index?.reference.map(t => (
          <button key={t.slug} className="card glass" onClick={() => go('roadmap/' + t.slug)}><h3>{t.name}</h3><p className="muted">{SUBTITLE[t.slug]}</p></button>
        ))}
      </div>
    </div>
  )
}

export const linkToNode = nodeLink

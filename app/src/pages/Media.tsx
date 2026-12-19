// Videos, Library, Projects, Settings.
import { useMemo, useState } from 'react'
import { go, nodeLink, useRoute } from '../lib/router'
import { findNode, getState, keyOf, statusOf, useStore } from '../lib/store'
import { backend, openExternal } from '../lib/backend'
import { StatusDot, ViewerModal, toView } from './shared'
import type { ViewItem } from '../components/Viewer'

const TRACK_NAMES: Record<string, string> = { foundations: 'Foundations', frontend: 'Frontend', backend: 'Backend', 'ai-engineer': 'AI Engineer', 'web-design': 'Web Design' }

export function Videos() {
  useStore(s => s.version)
  const s = getState()
  const route = useRoute()
  const [filter, setFilter] = useState('all')
  const [view, setView] = useState<ViewItem | null>(() => { const u = route.params.get('play'); return u ? toView({ title: 'Video', url: u }) : null })
  const vids = useMemo(() => {
    const out: { title: string; url: string; embed: string; thumb?: string; channel?: string; tracks: string[]; length?: string; src: string }[] = []
    const seen = new Set<string>()
    for (const i of s.library) if (i.embedUrl && i.embeddable !== false && !seen.has(i.url)) { seen.add(i.url); out.push({ title: i.title, url: i.url, embed: i.embedUrl, thumb: i.thumbnail, channel: i.provider, tracks: [i.track === 'foundations' ? 'frontend' : i.track], length: i.length, src: 'Library pick' }) }
    for (const [url, a] of Object.entries(s.audit)) if (a.kind === 'youtube' && a.embeddable && a.embedUrl && a.status !== 'dead' && !seen.has(url)) { seen.add(url); out.push({ title: a.ytTitle ?? url, url, embed: a.embedUrl, thumb: a.thumbnail, channel: a.channel, tracks: a.tracks ?? [], src: 'Roadmap resource' }) }
    return out
  }, [s.version])
  const shown = vids.filter(v => filter === 'all' || v.tracks.includes(filter))
  return (
    <div className="page-scroll pad-page">
      <div className="kicker">Videos</div>
      <h1 className="page-title">{vids.length} videos, played in the app</h1>
      <div className="chips">
        {['all', 'frontend', 'backend', 'ai-engineer', 'web-design'].map(f => <button key={f} className={'chip' + (filter === f ? ' on' : '')} onClick={() => setFilter(f)}>{f === 'all' ? 'All' : TRACK_NAMES[f]}</button>)}
      </div>
      <div className="video-grid">
        {shown.slice(0, 240).map(v => (
          <button key={v.url} className="video-card glass" onClick={() => setView({ title: v.title, url: v.url, embed: v.embed })}>
            {v.thumb ? <img src={v.thumb} alt="" loading="lazy" /> : <div className="thumb-ph">▶</div>}
            <div className="vc-body"><div className="vc-title">{v.title}</div><div className="caption">{[v.channel, v.length, v.src].filter(Boolean).join(' · ')}</div></div>
          </button>
        ))}
      </div>
      {shown.length > 240 && <p className="muted">Showing 240 of {shown.length}. Use a track filter or search to narrow down.</p>}
      <ViewerModal item={view} onClose={() => setView(null)} />
    </div>
  )
}

export function Library() {
  useStore(s => s.version)
  const s = getState()
  const route = useRoute()
  const [q, setQ] = useState(route.params.get('q') ?? '')
  const [view, setView] = useState<ViewItem | null>(null)
  const items = s.library.filter(i => !q || (i.title + ' ' + (i.provider ?? '') + ' ' + (i.why ?? '')).toLowerCase().includes(q.toLowerCase()))
  const groups = Object.entries(items.reduce<Record<string, typeof items>>((acc, i) => { (acc[i.track] ??= []).push(i); return acc }, {}))
  return (
    <div className="page-scroll pad-page">
      <div className="kicker">Library</div>
      <h1 className="page-title">Hand-picked free courses, books, docs and tools</h1>
      <input className="text-input" placeholder="Filter…" value={q} onChange={e => setQ(e.target.value)} />
      {groups.map(([track, list]) => (
        <section key={track}>
          <h2 className="sec-title">{TRACK_NAMES[track] ?? track}</h2>
          <div className="grid-cards">
            {list.map(i => (
              <button key={i.url} className="card glass lib-card" onClick={() => setView(toView({ title: i.title, url: i.url, embedUrl: i.embeddable === false ? null : i.embedUrl }))}>
                <div className="kicker sm">{i.category}{i.cost === 'free-tier' ? ' · free tier' : ''}</div>
                <h3>{i.title}</h3>
                <div className="caption">{i.provider}{i.length ? ' · ' + i.length : ''}</div>
                {i.why && <p className="muted">{i.why}</p>}
              </button>
            ))}
          </div>
        </section>
      ))}
      <ViewerModal item={view} onClose={() => setView(null)} />
    </div>
  )
}

export function Projects() {
  useStore(s => s.version)
  const s = getState()
  const route = useRoute()
  const [open, setOpen] = useState<string | null>(route.params.get('p') ?? s.projects[0]?.name ?? null)
  const p = s.projects.find(x => x.name === open)
  return (
    <div className="page-scroll pad-page">
      <div className="kicker">Projects</div>
      <h1 className="page-title">Portfolio projects</h1>
      <div className="proj-layout">
        <div className="proj-list">
          {s.projects.map(x => (
            <button key={x.name} className={'proj-item glass' + (x.name === open ? ' on' : '')} onClick={() => setOpen(x.name)}>
              <div className="kicker sm">{x.phase}</div><div className="pi-name">{x.name}</div>
              <div className="caption">weeks {x.weeks?.[0]}–{x.weeks?.[1]}</div>
            </button>
          ))}
        </div>
        {p && (
          <div className="proj-detail glass">
            <div className="kicker sm">{p.phase} · weeks {p.weeks?.[0]}–{p.weeks?.[1]}</div>
            <h2>{p.name}</h2>
            <p>{p.pitch}</p>
            {p.mvp?.length ? <><h4>MVP</h4><ul className="checks">{p.mvp.map(m => <li key={m}>{m}</li>)}</ul></> : null}
            <h4>Skills</h4>
            <div className="chips">
              {p.skills.map(id => { const n = findNode(id); return n ? <button key={id} className="chip" onClick={() => go(nodeLink(n.track, n.id))}><StatusDot s={statusOf(keyOf(n))} /> {n.label}</button> : null })}
            </div>
            {p.milestones?.length ? <><h4>Milestones</h4><ul className="milestones">{p.milestones.map((m, i) => <li key={i}><b>{m.week ? 'Week ' + m.week : m.when ?? ''}</b> {m.goal}</li>)}</ul></> : null}
            {p.references?.length ? <><h4>Real-world references</h4><ul className="refs">{p.references.map(r => <li key={r.url}><button className="link" onClick={() => openExternal(r.url)}>{r.title} ↗</button></li>)}</ul></> : null}
            <p className="caption">Full brief, README checklist and repo layout: vault › Projects › {p.name}.md</p>
          </div>
        )}
      </div>
    </div>
  )
}

export function Settings() {
  const [dim, setDim] = useState(() => Number(localStorage.getItem('bgDim') ?? 0.62))
  const [cur, setCur] = useState(''); const [pw, setPw] = useState(''); const [msg, setMsg] = useState('')
  const s = getState()
  const applyDim = (v: number) => { setDim(v); localStorage.setItem('bgDim', String(v)); document.documentElement.style.setProperty('--bg-dim', String(v)) }
  const change = async () => { try { await backend.authSet(pw, cur); setMsg('Password changed.'); setCur(''); setPw('') } catch (e) { setMsg(String((e as Error).message ?? e)) } }
  return (
    <div className="page-scroll pad-page narrow">
      <div className="kicker">Settings</div>
      <h1 className="page-title">Settings</h1>
      <div className="card glass">
        <h3>Background</h3>
        <label className="field"><span>Dim: {Math.round(dim * 100)}%</span><input type="range" min="0.3" max="0.9" step="0.01" value={dim} onChange={e => applyDim(Number(e.target.value))} /></label>
      </div>
      <div className="card glass">
        <h3>Change password</h3>
        <label className="field"><span>Current password</span><input type="password" value={cur} onChange={e => setCur(e.target.value)} /></label>
        <label className="field"><span>New password (8+ characters)</span><input type="password" value={pw} onChange={e => setPw(e.target.value)} /></label>
        <button className="btn" onClick={change} disabled={!cur || pw.length < 8}>Change</button> {msg && <span className="muted">{msg}</span>}
      </div>
      <div className="card glass">
        <h3>Data</h3>
        <p className="muted small">Project folder: <code>{s.root}</code></p>
        <p className="muted small">Vault: <code>{s.root}\vault</code> · {s.notes.size} notes loaded · generated {s.index?.generated}</p>
        <p className="muted small">Keys on the map: hover a topic and press <code>L</code> learning, <code>D</code> done, <code>S</code> skip, <code>R</code> reset. Right-click toggles done. <code>Ctrl+K</code> searches.</p>
      </div>
    </div>
  )
}

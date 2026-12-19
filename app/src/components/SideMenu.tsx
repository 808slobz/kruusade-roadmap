import { useMemo, useRef, useState, useEffect } from 'react'
import { go, nodeLink, useRoute } from '../lib/router'
import { currentWeek, getState, keyOf, statusOf, useStore, weekNodes } from '../lib/store'
import { backend, openExternal } from '../lib/backend'

const ICONS: Record<string, string> = { home: '⌂', roadmaps: '◫', program: '▦', videos: '▷', library: '❒', projects: '◇', notes: '✎', settings: '⚙', lock: '⏻' }

export default function SideMenu({ onLock, collapsed, onToggle }: { onLock: () => void; collapsed: boolean; onToggle: () => void }) {
  useStore(s => s.version)
  const route = useRoute()
  const s = getState()
  const [q, setQ] = useState('')
  const [searchOpen, setSearchOpen] = useState(false)
  const inputRef = useRef<HTMLInputElement>(null)
  const wk = currentWeek()
  const items = weekNodes(wk.n)
  const done = items.filter(n => statusOf(keyOf(n)) === 'done').length

  useEffect(() => {
    const k = (e: KeyboardEvent) => { if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') { e.preventDefault(); setSearchOpen(true); setTimeout(() => inputRef.current?.focus(), 0) } }
    window.addEventListener('keydown', k); return () => window.removeEventListener('keydown', k)
  }, [])

  const results = useMemo(() => {
    const t = q.trim().toLowerCase()
    if (t.length < 2) return []
    const nodes = (s.index?.nodes ?? []).filter(n => n.label.toLowerCase().includes(t)).slice(0, 12)
      .map(n => ({ key: n.id, label: n.label, sub: s.index!.tracks.find(x => x.slug === n.track)?.name ?? n.track, go: () => go(nodeLink(n.track, n.id)) }))
    const lib = s.library.filter(i => i.title.toLowerCase().includes(t)).slice(0, 6)
      .map(i => ({ key: i.url, label: i.title, sub: 'Library · ' + i.category, go: () => go('library?q=' + encodeURIComponent(i.title)) }))
    return [...nodes, ...lib]
  }, [q, s.version])

  const nav = (page: string, label: string, active: boolean) => (
    <button className={'nav-item' + (active ? ' on' : '')} onClick={() => go(page)} title={label}>
      <span className="nav-ic">{ICONS[page.split('/')[0]] ?? '•'}</span><span className="nav-tx">{label}</span>
    </button>
  )
  const openVault = async () => openExternal(`obsidian://open?path=${encodeURIComponent((await backend.rootPath()).replace(/\\/g, '/') + '/vault')}`)

  return (
    <nav className={'side' + (collapsed ? ' collapsed' : '')}>
      <div className="side-top">
        <button className="side-logo" onClick={onToggle} title="Collapse menu">{collapsed ? 'K' : <span className="wordmark sm">Kruusade</span>}</button>
        <button className="icon-btn" title="Search (Ctrl+K)" onClick={() => { setSearchOpen(o => !o); setTimeout(() => inputRef.current?.focus(), 0) }}>⌕</button>
      </div>
      {searchOpen && !collapsed && (
        <div className="search">
          <input ref={inputRef} placeholder="Search topics & library…" value={q} onChange={e => setQ(e.target.value)}
            onKeyDown={e => { if (e.key === 'Escape') { setSearchOpen(false); setQ('') } if (e.key === 'Enter' && results[0]) { results[0].go(); setSearchOpen(false); setQ('') } }} />
          {results.length > 0 && (
            <div className="search-results glass">
              {results.map(r => <button key={r.key} onClick={() => { r.go(); setSearchOpen(false); setQ('') }}><span>{r.label}</span><small>{r.sub}</small></button>)}
            </div>
          )}
        </div>
      )}

      <div className="side-nav">
        {nav('home', 'Home', route.page === 'home')}
        {nav('roadmaps', 'Roadmaps', route.page === 'roadmaps')}
        {!collapsed && (
          <div className="side-sub">
            {s.index?.tracks.map(t => (
              <button key={t.slug} className={'sub-item' + (route.page === 'roadmap' && route.slug === t.slug ? ' on' : '')} onClick={() => go('roadmap/' + t.slug)}>{t.name}</button>
            ))}
            <div className="side-caption">Reference maps</div>
            {s.index?.reference.map(t => (
              <button key={t.slug} className={'sub-item ref' + (route.page === 'roadmap' && route.slug === t.slug ? ' on' : '')} onClick={() => go('roadmap/' + t.slug)}>{t.name}</button>
            ))}
          </div>
        )}
        {nav('program', 'Program', route.page === 'program')}
        {nav('videos', 'Videos', route.page === 'videos')}
        {nav('library', 'Library', route.page === 'library')}
        {nav('projects', 'Projects', route.page === 'projects')}
        <button className="nav-item" onClick={openVault} title="Open the vault in Obsidian"><span className="nav-ic">{ICONS.notes}</span><span className="nav-tx">Notes ↗</span></button>
      </div>

      <div className="side-bottom">
        <button className="week-pill" onClick={() => go('program')} title="This week's topics done">
          <span className="ring" style={{ ['--p' as any]: items.length ? done / items.length : 0 }} />
          <span className="nav-tx">This week <b>{done}/{items.length}</b></span>
        </button>
        {nav('settings', 'Settings', route.page === 'settings')}
        <button className="nav-item" onClick={onLock} title="Lock"><span className="nav-ic">{ICONS.lock}</span><span className="nav-tx">Lock</span></button>
      </div>
    </nav>
  )
}

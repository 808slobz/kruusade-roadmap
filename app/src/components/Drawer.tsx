import { useEffect, useMemo, useRef, useState } from 'react'
import { inlineMd } from '../lib/note'
import { openExternal } from '../lib/backend'
import {
  embedUrl, getState, loadOffline, offlineFile, resolveResource, saveMyNotes, setStatus, statusOf, useStore,
  type ResolvedResource,
} from '../lib/store'
import type { Layout, Pick, Status } from '../lib/types'
import Viewer, { type ViewItem } from './Viewer'

const TYPE_LABEL: Record<string, string> = { article: 'Article', video: 'Video', official: 'Official', course: 'Course', opensource: 'Open source', book: 'Book', roadmap: 'Roadmap', practice: 'Practice' }

function findPick(id: string): Pick | null {
  for (const w of getState().weekPicks) for (const p of [...w.watch, ...w.read, ...w.practice]) if (p.nodeId === id) return p
  return null
}

export default function Drawer({ track, id, layout, onClose }: { track: string; id: string; layout: Layout | null; onClose: () => void }) {
  useStore(s => s.version)
  const s = getState()
  const key = `${track}:${id}`
  const note = s.notes.get(key)
  const ref = layout?.topics?.find(t => t.id === id)          // reference maps: read-only
  const isVault = !!note
  const [tab, setTab] = useState<'res' | 'notes'>('res')
  const [view, setView] = useState<ViewItem | null>(null)
  useEffect(() => { setView(null); setTab('res') }, [id])
  useEffect(() => { loadOffline() }, [])

  const title = note?.title ?? ref?.title ?? s.byId.get(key)?.label ?? ''
  const summary = note?.summary ?? ref?.description ?? ''
  const resources: ResolvedResource[] = useMemo(
    () => (note?.resources ?? ref?.resources ?? []).map(resolveResource).filter(r => !r.hidden),
    [note, ref],
  )
  const status = isVault ? statusOf(key) : null
  const pick = isVault ? findPick(id) : null
  const recommended: ViewItem | null = useMemo(() => {
    if (pick) return { title: pick.title, url: pick.url, embed: pick.embedUrl ?? null, frameable: s.audit[pick.url]?.frameable }
    const v = resources.find(r => embedUrl(r))
    return v ? { title: v.title, url: v.url, embed: embedUrl(v) } : null
  }, [pick, resources])

  const open = (r: ResolvedResource) =>
    setView({ title: r.title, url: r.url, embed: r.type === 'video' || r.audit?.kind === 'youtube' ? embedUrl(r) : null, frameable: r.audit?.frameable, offline: offlineFile(r.url) })

  const setSt = (st: Status) => setStatus(key, status === st ? 'not-started' : st)
  const source = note?.fm.source_file || note?.fm.source || ref?.source?.file
  const obsidian = () => openExternal(`obsidian://open?path=${encodeURIComponent((s.root + '/vault/' + s.byId.get(key)?.note).replace(/\\/g, '/'))}`)

  return (
    <aside className={'drawer' + (view ? ' wide' : '')} onClick={e => e.stopPropagation()}>
      <header className="drawer-head">
        <div className="seg">
          <button className={tab === 'res' ? 'on' : ''} onClick={() => setTab('res')}>Resources</button>
          {isVault && <button className={tab === 'notes' ? 'on' : ''} onClick={() => setTab('notes')}>My Notes</button>}
        </div>
        <div className="spacer" />
        {isVault && (
          <div className="seg status-seg">
            <button className={status === 'in-progress' ? 'on learning' : ''} onClick={() => setSt('in-progress')} title="L">Learning</button>
            <button className={status === 'done' ? 'on done' : ''} onClick={() => setSt('done')} title="D">✓ Done</button>
            <button className={status === 'skip' ? 'on skip' : ''} onClick={() => setSt('skip')} title="S">✕ Skip</button>
          </div>
        )}
        <button className="icon-btn" onClick={onClose} title="Close (Esc)">✕</button>
      </header>

      <div className="drawer-body">
        {view && <Viewer item={view} onClose={() => setView(null)} />}
        <h1 className="drawer-title">{title}</h1>

        {tab === 'res' ? (
          <>
            <div className="drawer-desc" dangerouslySetInnerHTML={{ __html: inlineMd(summary) }}
              onClick={e => { const a = (e.target as HTMLElement).closest('a'); if (a) { e.preventDefault(); setView({ title: a.textContent || '', url: a.getAttribute('href')!, offline: offlineFile(a.getAttribute('href')!) }) } }} />

            {recommended && (
              <div className="rec-card">
                <div className="rec-head">★ Recommended <span className="muted">· {pick ? 'this week’s pick' : 'top free video'}</span></div>
                <div className="rec-row">
                  <div>
                    <div className="rec-title">{recommended.title}</div>
                    <div className="rec-meta">{[pick?.provider, pick?.length, pick?.cost === 'free-tier' ? 'free tier' : 'free'].filter(Boolean).join(' · ')}</div>
                  </div>
                  <button className="btn primary" onClick={() => setView(recommended)}>Start ↗</button>
                </div>
              </div>
            )}

            <div className="res-card">
              <div className="res-head">♥ Free Resources</div>
              {resources.length === 0 && <div className="muted small">No resources listed upstream yet.</div>}
              {resources.map(r => (
                <div key={r.url} className="res-row">
                  <span className={'badge t-' + r.type}>{TYPE_LABEL[r.type] ?? r.type}</span>
                  <button className="res-link" onClick={() => open(r)}>{r.title}</button>
                  {offlineFile(r.url) && <span className="badge t-offline" title="Offline copy available">offline</span>}
                  {r.badge === 'paywall' && <span className="badge warn" title="Medium-family site: some posts are member-only">may be paywalled</span>}
                  {r.badge === 'unverified' && <span className="badge warn" title={`Link check: ${r.audit?.status}`}>unverified</span>}
                  {r.replacedFrom && <span className="badge t-replaced" title={`Replaced dead link: ${r.replacedFrom}`}>updated</span>}
                </div>
              ))}
            </div>

            <div className="drawer-foot">
              {source && <button className="link" onClick={() => openExternal(source)}>Source ↗</button>}
              {isVault && <span className="muted">retrieved {note!.fm.retrieved} · {note!.fm.verified ? 'verified ✓' : 'not verified yet'}</span>}
              {isVault && <button className="link" onClick={obsidian}>Open in Obsidian</button>}
              {!isVault && <span className="muted">Reference map · progress isn’t tracked here</span>}
            </div>
          </>
        ) : (
          <NotesTab id={key} initial={note?.myNotes ?? ''} />
        )}
      </div>
    </aside>
  )
}

function NotesTab({ id, initial }: { id: string; initial: string }) {
  const [text, setText] = useState(initial)
  const [state, setState] = useState<'saved' | 'dirty' | 'saving'>('saved')
  const timer = useRef<number | undefined>(undefined)
  useEffect(() => { setText(initial); setState('saved') }, [id])
  const save = async (t: string) => { setState('saving'); await saveMyNotes(id, t); setState('saved') }
  return (
    <div className="notes-tab">
      <textarea
        value={text}
        placeholder="Write anything: what clicked, questions, code snippets. Saved to this node's note in the vault (## My notes)."
        onChange={e => { setText(e.target.value); setState('dirty'); clearTimeout(timer.current); const v = e.target.value; timer.current = window.setTimeout(() => save(v), 900) }}
        onBlur={() => state === 'dirty' && save(text)}
      />
      <div className="muted small">{state === 'saved' ? 'Saved to vault' : state === 'saving' ? 'Saving…' : 'Editing…'}</div>
    </div>
  )
}

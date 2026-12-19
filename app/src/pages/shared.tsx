import { useState } from 'react'
import Viewer, { type ViewItem } from '../components/Viewer'
import { go, nodeLink } from '../lib/router'
import { findNode, getState, offlineFile, youtubeId } from '../lib/store'
import type { Pick, Status, WeekPicks } from '../lib/types'

export function StatusDot({ s }: { s: Status }) {
  return <span className={'sdot s-' + s} title={s}>{s === 'done' ? '✓' : s === 'skip' ? '–' : ''}</span>
}

export function toView(p: { title: string; url: string; embedUrl?: string | null }): ViewItem {
  const id = youtubeId(p.url)
  const a = getState().audit[p.url]
  return { title: p.title, url: p.url, embed: p.embedUrl ?? (id ? `https://www.youtube-nocookie.com/embed/${id}` : null), frameable: a?.frameable, offline: offlineFile(p.url) }
}

/** Modal wrapper around the Viewer, for pages without a drawer. */
export function ViewerModal({ item, onClose }: { item: ViewItem | null; onClose: () => void }) {
  if (!item) return null
  return <div className="modal" onClick={onClose}><div className="modal-inner" onClick={e => e.stopPropagation()}><Viewer item={item} onClose={onClose} /></div></div>
}

export function PickList({ picks }: { picks: WeekPicks }) {
  const [view, setView] = useState<ViewItem | null>(null)
  const row = (p: Pick) => {
    const node = p.nodeId ? findNode(p.nodeId, picks.week) : null
    return (
      <div key={p.url} className="pick-row">
        <button className="res-link" onClick={() => setView(toView(p))}>{p.title}</button>
        {p.length && <span className="caption">{p.length}</span>}
        {p.cost === 'free-tier' && <span className="badge warn">free tier</span>}
        {node && <button className="chip" onClick={() => go(nodeLink(node.track, node.id))}>{node.label}</button>}
      </div>
    )
  }
  return (
    <div className="picks">
      {(['watch', 'read', 'practice'] as const).map(k => picks[k]?.length ? (
        <div key={k} className="pick-col"><div className="side-caption">{k}</div>{picks[k].map(row)}</div>
      ) : null)}
      <ViewerModal item={view} onClose={() => setView(null)} />
    </div>
  )
}

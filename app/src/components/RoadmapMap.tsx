// Draws a roadmap.sh-format layout as a scrollable page (like roadmap.sh), restyled in Kruusade glass.
import { useMemo, type CSSProperties } from 'react'
import type { Layout, LayoutNode, Status } from '../lib/types'

const PAD = 40
type Side = 'top' | 'bottom' | 'left' | 'right'
const SIDE: Record<string, Side> = { w: 'top', x: 'bottom', y: 'left', z: 'right' }

function anchor(n: LayoutNode, side: Side, ox: number, oy: number) {
  const x = n.x - ox, y = n.y - oy
  switch (side) {
    case 'top': return { x: x + n.w / 2, y, dx: 0, dy: -1 }
    case 'bottom': return { x: x + n.w / 2, y: y + n.h, dx: 0, dy: 1 }
    case 'left': return { x, y: y + n.h / 2, dx: -1, dy: 0 }
    case 'right': return { x: x + n.w, y: y + n.h / 2, dx: 1, dy: 0 }
  }
}

export interface MapProps {
  layout: Layout
  zoom: number
  statuses: (id: string) => Status | null      // null = not clickable (reference map without progress)
  clickable: (id: string) => boolean
  optional: (id: string) => boolean
  hasVideo: (id: string) => boolean
  hideOptional: boolean
  selected: string | null
  onOpen: (id: string) => void
  onQuickStatus: (id: string) => void          // right-click
  onHover: (id: string | null) => void
  onLink: (url: string) => void
}

export function bounds(layout: Layout) {
  let x0 = Infinity, y0 = Infinity, x1 = -Infinity, y1 = -Infinity
  for (const n of layout.nodes) { x0 = Math.min(x0, n.x); y0 = Math.min(y0, n.y); x1 = Math.max(x1, n.x + (n.w || 0)); y1 = Math.max(y1, n.y + (n.h || 0)) }
  return { ox: x0 - PAD, oy: y0 - PAD, width: x1 - x0 + PAD * 2, height: y1 - y0 + PAD * 2 }
}

export default function RoadmapMap(p: MapProps) {
  const { layout, zoom } = p
  const b = useMemo(() => bounds(layout), [layout])
  const byId = useMemo(() => new Map(layout.nodes.map(n => [n.id, n])), [layout])

  // draw order: sections first, lines, then everything else
  const order = (t: string) => (t === 'section' ? 0 : t === 'vertical' || t === 'horizontal' ? 1 : 2)
  const nodes = useMemo(() => [...layout.nodes].sort((a, c) => order(a.type) - order(c.type)), [layout])

  return (
    <div className="map-scroll-size" style={{ width: b.width * zoom, height: b.height * zoom }}>
      <div className="map" style={{ width: b.width, height: b.height, transform: `scale(${zoom})` }}>
        <svg className="map-edges" width={b.width} height={b.height}>
          {layout.edges.map(e => {
            const s = byId.get(e.source), t = byId.get(e.target)
            if (!s || !t) return null
            const a = anchor(s, SIDE[e.sourceHandle?.[0]] ?? 'bottom', b.ox, b.oy)
            const c = anchor(t, SIDE[e.targetHandle?.[0]] ?? 'top', b.ox, b.oy)
            const dist = Math.hypot(c.x - a.x, c.y - a.y)
            // solid spine: gentle, mostly straight; dotted branches: roadmap.sh-style fan curves
            const k = e.dashed ? Math.max(24, dist * 0.45) : Math.min(Math.max(12, dist * 0.25), 60)
            const d = `M${a.x},${a.y} C${a.x + a.dx * k},${a.y + a.dy * k} ${c.x + c.dx * k},${c.y + c.dy * k} ${c.x},${c.y}`
            const faded = p.hideOptional && (p.optional(e.source) || p.optional(e.target))
            return <path key={e.id} d={d} className={(e.dashed ? 'edge dashed' : 'edge solid') + (faded ? ' faded' : '')} />
          })}
        </svg>
        {nodes.map(n => <MapNode key={n.id} n={n} ox={b.ox} oy={b.oy} {...p} />)}
      </div>
    </div>
  )
}

function MapNode({ n, ox, oy, ...p }: { n: LayoutNode; ox: number; oy: number } & MapProps) {
  const pos: CSSProperties = { left: n.x - ox, top: n.y - oy, width: n.w, height: n.h }
  const fs = n.style?.fontSize ? Math.round(n.style.fontSize * 0.86) : undefined

  if (n.type === 'vertical' || n.type === 'horizontal') {
    const dashed = n.style?.strokeDasharray && n.style.strokeDasharray !== '0'
    return <div className={`line ${n.type} ${dashed ? 'dashed' : 'solid'}`} style={pos} />
  }
  if (n.type === 'section') return <div className="sec" style={pos} />
  if (n.type === 'title') return <div className="n-title" style={{ ...pos, fontSize: fs ? fs * 1.15 : 28 }}>{n.label}</div>
  if (n.type === 'label') return <div className="n-label" style={pos}><span>{n.label}</span></div>
  if (n.type === 'paragraph') return <div className="n-para glass" style={{ ...pos, fontSize: fs }}>{n.label}</div>
  if (n.type === 'button')
    return <button className="n-button" style={pos} onClick={() => n.href && p.onLink(n.href)}>{n.label}</button>
  if (n.type === 'linksgroup')
    return (
      <div className="n-links glass" style={pos}>
        <div className="n-links-h">{n.label || 'Related Roadmaps'}</div>
        {(n.links ?? []).map(l => (
          <button key={l.id} className="n-link" onClick={() => p.onLink(l.url || l.href || '')}>
            <span className="dot-check" />{l.label}
          </button>
        ))}
      </div>
    )
  if (n.type === 'legend')
    return (
      <div className="n-legend glass" style={pos}>
        {(n.legends ?? []).map(l => (
          <div key={l.id} className="legend-row"><span className="legend-dot" style={{ background: l.color }} />{l.label}</div>
        ))}
      </div>
    )
  if (n.type !== 'topic' && n.type !== 'subtopic') return null

  const clickable = p.clickable(n.id)
  const st = p.statuses(n.id)
  const opt = p.optional(n.id)
  const cls = ['node', n.type, st ? 's-' + st : '', opt ? 'optional' : '', opt && p.hideOptional ? 'hidden-opt' : '', p.selected === n.id ? 'selected' : '', clickable ? 'clickable' : '']
  return (
    <div
      className={cls.join(' ')}
      style={{ ...pos, fontSize: fs }}
      title={n.label ?? ''}
      onClick={() => clickable && p.onOpen(n.id)}
      onContextMenu={e => { e.preventDefault(); if (clickable) p.onQuickStatus(n.id) }}
      onMouseEnter={() => p.onHover(n.id)}
      onMouseLeave={() => p.onHover(null)}
    >
      {p.hasVideo(n.id) && <span className="play" aria-label="has video">▶</span>}
      <span className="node-label">{n.label}</span>
      {st === 'done' && <span className="tick">✓</span>}
      {n.legendColor && <span className={'legend-pin ' + (n.legendPos?.startsWith('left') ? 'l' : 'r')} style={{ background: n.legendColor }} />}
    </div>
  )
}

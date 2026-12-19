import { useEffect, useRef, useState } from 'react'
import { go, nodeLink } from '../lib/router'
import { currentWeek, getState, keyOf, picksFor, statusOf, useStore, weekNodes, weekStart } from '../lib/store'
import { PickList, StatusDot } from './shared'

export default function Program() {
  useStore(s => s.version)
  const s = getState()
  const wk = currentWeek()
  const [openWeek, setOpenWeek] = useState<number>(wk.n)
  const cur = useRef<HTMLDivElement>(null)
  useEffect(() => { cur.current?.scrollIntoView({ block: 'center' }) }, [])
  const total = s.index?.totalWeeks ?? 0
  const weeks = Array.from({ length: total }, (_, i) => i + 1)
  const fmt = (d: Date) => d.toLocaleDateString(undefined, { day: 'numeric', month: 'short', year: '2-digit' })
  let lastPhase = ''

  return (
    <div className="page-scroll pad-page">
      <div className="kicker">Program</div>
      <h1 className="page-title">{total} weeks · 10 h a week</h1>
      <p className="muted">6 h main track + 2 h project + 2 h Web Design. Click a week to see its topics and picks; click a topic to open it on the map.</p>
      <div className="weeks">
        {weeks.map(n => {
          const p = picksFor(n)
          const items = weekNodes(n)
          const done = items.filter(x => statusOf(keyOf(x)) === 'done').length
          const phase = p?.phase ?? ''
          const header = phase !== lastPhase ? (lastPhase = phase, <div className="phase-head" key={'h' + n}>{phase}</div>) : null
          const isOpen = openWeek === n
          return (
            <div key={n}>
              {header}
              <div ref={n === wk.n ? cur : undefined} className={'week glass' + (n === wk.n ? ' current' : '') + (isOpen ? ' open' : '')}>
                <button className="week-row" onClick={() => setOpenWeek(isOpen ? 0 : n)}>
                  <span className="week-n">{String(n).padStart(2, '0')}</span>
                  <span className="week-dates">{fmt(weekStart(n))}</span>
                  <span className="week-sum">{p?.sprint ? 'Project sprint' : items.map(i => i.label).slice(0, 4).join(' · ')}{items.length > 4 ? ` +${items.length - 4}` : ''}</span>
                  <span className="caption">{items.length ? `${done}/${items.length}` : ''}</span>
                  {n === wk.n && <span className="badge t-official">{wk.started ? 'this week' : 'starts Monday'}</span>}
                </button>
                {isOpen && (
                  <div className="week-body">
                    <div className="week-list">
                      {items.map(i => (
                        <button key={keyOf(i)} className="week-item" onClick={() => go(nodeLink(i.track, i.id))}>
                          <StatusDot s={statusOf(keyOf(i))} /><span className="wi-label">{i.label}</span>
                          <span className="caption">{s.index?.tracks.find(t => t.slug === i.track)?.name} · {i.weeks.length > 1 ? `part ${i.weeks.indexOf(n) + 1}/${i.weeks.length}` : `${i.est} h`}</span>
                        </button>
                      ))}
                      {p?.sprint && <div className="muted">No new topics: finish and ship this phase's project.</div>}
                    </div>
                    {p && <>{p.note && <p className="muted">{p.note}</p>}<PickList picks={p} /></>}
                  </div>
                )}
              </div>
            </div>
          )
        })}
      </div>
    </div>
  )
}

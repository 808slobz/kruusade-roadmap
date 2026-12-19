import { go, nodeLink } from '../lib/router'
import { currentWeek, getState, keyOf, picksFor, statusOf, streak, trackProgress, useStore, weekNodes, weekStart } from '../lib/store'
import { StatusDot, PickList } from './shared'

function Ring({ pct, label, sub, onClick }: { pct: number; label: string; sub: string; onClick: () => void }) {
  const r = 34, c = 2 * Math.PI * r
  return (
    <button className="ring-card glass" onClick={onClick}>
      <svg width="86" height="86" viewBox="0 0 86 86">
        <circle cx="43" cy="43" r={r} className="ring-bg" />
        <circle cx="43" cy="43" r={r} className="ring-fg" strokeDasharray={`${c * pct} ${c}`} transform="rotate(-90 43 43)" />
        <text x="43" y="48" textAnchor="middle">{Math.round(pct * 100)}%</text>
      </svg>
      <div><div className="ring-label">{label}</div><div className="caption">{sub}</div></div>
    </button>
  )
}

export default function Home() {
  useStore(s => s.version)
  const s = getState()
  const wk = currentWeek()
  const items = weekNodes(wk.n)
  const picks = picksFor(wk.n)
  const next = items.find(n => !['done', 'skip'].includes(statusOf(keyOf(n))))
  const done = items.filter(n => statusOf(keyOf(n)) === 'done').length
  const st = streak()
  const start = weekStart(wk.n)
  const fmt = (d: Date) => d.toLocaleDateString(undefined, { weekday: 'short', day: 'numeric', month: 'short' })

  return (
    <div className="page-scroll pad-page">
      <div className="kicker">{wk.started ? `Week ${wk.n} of ${s.index?.totalWeeks}` : `Starts ${fmt(start)}`}</div>
      <h1 className="page-title">{picks?.phase ?? 'Your program'}</h1>

      <div className="home-grid">
        <div className="card glass span2">
          <div className="card-head"><h3>This week</h3><span className="caption">{fmt(start)} → {fmt(new Date(start.getTime() + 6 * 864e5))} · {done}/{items.length} done</span></div>
          <div className="week-list">
            {items.map(n => (
              <button key={keyOf(n)} className="week-item" onClick={() => go(nodeLink(n.track, n.id))}>
                <StatusDot s={statusOf(keyOf(n))} /><span className="wi-label">{n.label}</span>
                <span className="caption">{s.index?.tracks.find(t => t.slug === n.track)?.name} · {n.weeks.length > 1 ? `part ${n.weeks.indexOf(wk.n) + 1}/${n.weeks.length}` : `${n.est} h`}</span>
              </button>
            ))}
          </div>
        </div>

        <div className="stack-col">
          <div className="card glass next-card">
            <div className="caption">Next up</div>
            {next ? <><h3>{next.label}</h3><button className="btn primary" onClick={() => go(nodeLink(next.track, next.id))}>Open lesson ↗</button></> : <h3>Week complete ✓</h3>}
          </div>
          <div className="card glass streak-card">
            <div className="caption">Streak</div>
            <div className="streak-num">{st}<span> day{st === 1 ? '' : 's'}</span></div>
            <div className="caption">{st ? 'Keep it going today.' : 'Mark a topic Learning or Done to start one.'}</div>
          </div>
        </div>
      </div>

      <div className="rings">
        {s.index?.tracks.map(t => { const p = trackProgress(t.slug); return <Ring key={t.slug} pct={p.pct} label={t.name} sub={`${p.done} of ${p.total} done`} onClick={() => go('roadmap/' + t.slug)} /> })}
      </div>

      {picks && (
        <div className="card glass">
          <div className="card-head"><h3>This week’s picks</h3></div>
          {picks.note && <p className="muted">{picks.note}</p>}
          <PickList picks={picks} />
        </div>
      )}
    </div>
  )
}

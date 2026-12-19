import { useSyncExternalStore } from 'react'
import { backend, readJson } from './backend'
import { parseNote, setFm, setMyNotes } from './note'
import type {
  AuditEntry, Index, IndexNode, Layout, LibraryItem, Note, Project, Replacement, Resource, Status, WeekPicks,
} from './types'

const LOG = 'vault/Program/Progress Log.md'

interface State {
  ready: boolean
  error: string | null
  root: string
  index: Index | null
  notes: Map<string, Note>            // node key (track:id) -> note
  byId: Map<string, IndexNode>        // node key (track:id) -> index node. roadmap.sh reuses ids across roadmaps!
  layouts: Map<string, Layout>
  audit: Record<string, AuditEntry>
  replacements: Map<string, Replacement['replacement']>
  keptFree: Set<string>              // paywall-risk links checked and kept as free to read
  library: LibraryItem[]
  weekPicks: WeekPicks[]
  projects: Project[]
  logLines: string[]
  offline: Map<string, string> | null  // normalized url -> offline/ relative file
  version: number
}

const state: State = {
  ready: false, error: null, root: '', index: null, notes: new Map(), byId: new Map(), layouts: new Map(),
  audit: {}, replacements: new Map(), keptFree: new Set(), library: [], weekPicks: [], projects: [], logLines: [], offline: null, version: 0,
}
const listeners = new Set<() => void>()
const emit = () => { state.version++; listeners.forEach(l => l()) }
export const getState = () => state
/** roadmap.sh reuses node ids across roadmaps (21 shared by Frontend/Backend), so nodes are keyed by track + id. */
export const keyOf = (n: { track: string; id: string }) => `${n.track}:${n.id}`
/** Find a node by bare id (projects, week picks). Prefers the one scheduled in `week`, else the first track. */
export function findNode(id: string, week?: number): IndexNode | undefined {
  const all = (state.index?.nodes ?? []).filter(n => n.id === id)
  return (week ? all.find(n => n.weeks.includes(week)) : undefined) ?? all[0]
}
export function useStore<T>(sel: (s: State) => T): T {
  return useSyncExternalStore(cb => { listeners.add(cb); return () => listeners.delete(cb) }, () => sel(state))
}
/** Re-render on any change (selectors returning derived objects should key off this). */
export const useVersion = () => useStore(s => s.version)

// ---------- loading ----------
export async function loadAll() {
  try {
    state.root = await backend.rootPath()
    const index = await readJson<Index>('data/index.json')
    if (!index) throw new Error('data/index.json not found')
    state.index = index
    state.byId = new Map(index.nodes.map(n => [keyOf(n), n]))
    const raws = await backend.readMany(index.nodes.map(n => 'vault/' + n.note))
    index.nodes.forEach((n, i) => { const r = raws[i]; if (r) state.notes.set(keyOf(n), parseNote(n.note, r)) })

    const [audit, rep, lib, picks, projects, log] = await Promise.all([
      readJson<Record<string, AuditEntry>>('research/library/resource-audit.json'),
      readJson<{ items: Replacement[] }>('research/library/replacements/replacements.json'),
      readJson<{ items: LibraryItem[] }>('research/library/library.json'),
      readJson<{ items: WeekPicks[] }>('research/library/program/week-picks.json'),
      readJson<Project[]>('research/library/program/projects.json'),
      backend.read(LOG).catch(() => ''),
    ])
    state.audit = audit ?? {}
    state.replacements = new Map((rep?.items ?? []).filter(r => r.replacement?.url).map(r => [r.oldUrl, r.replacement]))
    state.keptFree = new Set((rep?.items ?? []).filter(r => !r.replacement && r.reason === 'ok-keep').map(r => r.oldUrl))
    state.library = lib?.items ?? []
    state.weekPicks = picks?.items ?? []
    state.projects = projects ?? []
    state.logLines = log.split('\n').filter(l => /^- \d{4}-\d{2}-\d{2}/.test(l))
    state.ready = true
  } catch (e) {
    state.error = String((e as Error).message ?? e)
  }
  emit()
}

export async function loadLayout(slug: string): Promise<Layout | null> {
  if (state.layouts.has(slug)) return state.layouts.get(slug)!
  const t = [...(state.index?.tracks ?? []), ...(state.index?.reference ?? [])].find(t => t.slug === slug)
  if (!t?.layout) return null
  const l = await readJson<Layout>('data/' + t.layout)
  if (l) { state.layouts.set(slug, l); emit() }
  return l
}

// ---------- progress ----------
export const statusOf = (key: string): Status => (state.notes.get(key)?.fm.status as Status) || 'not-started'
const now = () => { const d = new Date(); return { date: d.toLocaleDateString('en-CA'), time: d.toTimeString().slice(0, 5) } }

async function rewrite(key: string, fn: (raw: string) => string) {
  const n = state.byId.get(key)
  if (!n) return
  const rel = 'vault/' + n.note
  const fresh = await backend.read(rel)          // re-read: Obsidian may have changed it meanwhile
  const next = fn(fresh)
  if (next !== fresh) await backend.write(rel, next)
  state.notes.set(key, parseNote(n.note, next))
}

export async function setStatus(key: string, status: Status) {
  const n = state.byId.get(key)
  if (!n) return
  const old = statusOf(key)
  if (old === status) return
  const { date, time } = now()
  await rewrite(key, raw => {
    let r = setFm(raw, 'status', status)
    const fm = parseNote(n.note, r).fm
    if ((status === 'in-progress' || status === 'done') && !fm.started) r = setFm(r, 'started', date)
    r = setFm(r, 'finished', status === 'done' ? date : '')
    return r
  })
  const line = `- ${date} ${time} · [[${n.note.replace(/\.md$/, '')}|${n.label}]] · ${old} → ${status}`
  await backend.append(LOG, line + '\n')
  state.logLines.push(line)
  emit()
}

export async function saveMyNotes(key: string, text: string) {
  await rewrite(key, raw => setMyNotes(raw, text))
  emit()
}

export function trackProgress(slug: string, includeOptional = false) {
  const nodes = (state.index?.nodes ?? []).filter(n => n.track === slug && (includeOptional || !n.optional))
  let done = 0, learning = 0, skipped = 0
  for (const n of nodes) { const s = statusOf(keyOf(n)); if (s === 'done') done++; else if (s === 'in-progress') learning++; else if (s === 'skip') skipped++ }
  const total = nodes.length - skipped
  return { total, done, learning, skipped, pct: total ? done / total : 0 }
}

/** Consecutive days (ending today, or yesterday if nothing yet today) with at least one logged change. */
export function streak(): number {
  const days = new Set(state.logLines.map(l => l.slice(2, 12)))
  const d = new Date()
  if (!days.has(d.toLocaleDateString('en-CA'))) d.setDate(d.getDate() - 1)
  let n = 0
  while (days.has(d.toLocaleDateString('en-CA'))) { n++; d.setDate(d.getDate() - 1) }
  return n
}

// ---------- program ----------
export function weekStart(n: number): Date {
  const d = new Date((state.index?.start ?? '2026-12-21') + 'T00:00:00')
  d.setDate(d.getDate() + (n - 1) * 7)
  return d
}
export function currentWeek(): { n: number; started: boolean } {
  const start = weekStart(1)
  const days = Math.floor((Date.now() - start.getTime()) / 86400000)
  if (days < 0) return { n: 1, started: false }
  return { n: Math.min(state.index?.totalWeeks ?? 1, Math.floor(days / 7) + 1), started: true }
}
export const weekNodes = (n: number) => (state.index?.nodes ?? []).filter(x => !x.optional && x.weeks.includes(n))
export const picksFor = (n: number) => state.weekPicks.find(w => w.week === n)

// ---------- resources ----------
export interface ResolvedResource extends Resource {
  audit?: AuditEntry; replacedFrom?: string; hidden: boolean; badge?: 'unverified' | 'paywall'
}
export function resolveResource(r: Resource): ResolvedResource {
  const rep = state.replacements.get(r.url)
  if (rep) return { type: rep.type || r.type, title: rep.title, url: rep.url, replacedFrom: r.url, hidden: false, audit: state.audit[rep.url] }
  const a = state.audit[r.url]
  const hidden = !!a && (a.status === 'dead' || a.cost === 'paid')
  const badge = a?.cost === 'paywall-risk' && !state.keptFree.has(r.url) ? 'paywall' : a && a.status !== 'ok' && a.status !== 'blocked-bot' ? 'unverified' : undefined
  return { ...r, audit: a, hidden, badge }
}
export function youtubeId(url: string): string | null {
  const m = url.match(/(?:youtube\.com\/(?:watch\?v=|embed\/|shorts\/)|youtu\.be\/)([\w-]{11})/)
  return m ? m[1] : null
}
export const embedUrl = (r: { url: string; audit?: AuditEntry }) => {
  if (r.audit?.embedUrl && r.audit.embeddable !== false) return r.audit.embedUrl
  const id = youtubeId(r.url)
  return id ? `https://www.youtube-nocookie.com/embed/${id}` : null
}

// ---------- offline mirror ----------
export function normalizeUrl(url: string): string | null {
  let u: URL
  try { u = new URL(url.trim()) } catch { return null }
  const host = u.hostname.toLowerCase().replace(/^www\./, '')
  let p: string
  try { p = decodeURIComponent(u.pathname) } catch { p = u.pathname }
  p = p.replace(/\/+$/, '').toLowerCase() || '/'
  if (host === 'developer.mozilla.org' && p.startsWith('/docs/')) p = '/en-us' + p
  return host + p
}
let offlineLoading: Promise<void> | null = null
export function loadOffline() {
  if (state.offline || offlineLoading) return offlineLoading
  offlineLoading = (async () => {
    const m = await readJson<{ pages: Record<string, string> }>('offline/manifest.json')
    const idx = new Map<string, string>()
    for (const [url, file] of Object.entries(m?.pages ?? {})) { const k = normalizeUrl(url); if (k && !idx.has(k)) idx.set(k, file) }
    state.offline = idx
    emit()
  })()
  return offlineLoading
}
export const offlineFile = (url: string) => { const k = normalizeUrl(url); return (k && state.offline?.get(k)) || null }

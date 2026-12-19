// Hash router: #/home, #/roadmap/frontend?node=<id>, #/program, #/videos, #/library, #/projects, #/settings
import { useSyncExternalStore } from 'react'

export interface Route { page: string; slug?: string; params: URLSearchParams }

function parse(): Route {
  const h = window.location.hash.replace(/^#\/?/, '') || 'home'
  const [p, q = ''] = h.split('?')
  const [page, slug] = p.split('/')
  return { page, slug, params: new URLSearchParams(q) }
}
let current = parse()
const subs = new Set<() => void>()
window.addEventListener('hashchange', () => { current = parse(); subs.forEach(s => s()) })

export const useRoute = () => useSyncExternalStore(cb => { subs.add(cb); return () => subs.delete(cb) }, () => current)
export function go(path: string) { window.location.hash = '#/' + path.replace(/^#?\/?/, '') }
export function setParam(key: string, value: string | null) {
  const r = parse()
  if (value === null) r.params.delete(key); else r.params.set(key, value)
  const q = r.params.toString()
  const base = r.slug ? `${r.page}/${r.slug}` : r.page
  history.replaceState(null, '', '#/' + base + (q ? '?' + q : ''))
  current = parse(); subs.forEach(s => s())
}
export const nodeLink = (track: string, id: string) => `roadmap/${track}?node=${encodeURIComponent(id)}`

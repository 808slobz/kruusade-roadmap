// Parse and edit vault notes. Pure functions, no I/O: reusable by the future Discord bot.
import type { Note, Resource } from './types'

const TYPE_BY_HEADING: Record<string, string> = {
  'Official docs': 'official', Videos: 'video', Courses: 'course', Articles: 'article',
  Books: 'book', 'Open source': 'opensource', 'Related roadmaps': 'roadmap',
}
const PLACEHOLDER = /<!--[\s\S]*?-->/g

function splitFm(raw: string): { fmText: string; body: string } {
  const t = raw.replace(/\r\n/g, '\n')
  if (!t.startsWith('---\n')) return { fmText: '', body: t }
  const end = t.indexOf('\n---', 4)
  if (end < 0) return { fmText: '', body: t }
  return { fmText: t.slice(4, end), body: t.slice(end + 4).replace(/^\n/, '') }
}

export function parseFm(fmText: string): Record<string, any> {
  const fm: Record<string, any> = {}
  for (const line of fmText.split('\n')) {
    const m = line.match(/^([A-Za-z_][\w-]*):\s?(.*)$/)
    if (!m) continue
    const v = m[2].trim()
    try { fm[m[1]] = v === '' ? '' : JSON.parse(v) } catch { fm[m[1]] = v.replace(/^["']|["']$/g, '') }
  }
  return fm
}

function section(body: string, name: string): string {
  const re = new RegExp(`^## ${name}\\s*$`, 'm')
  const m = re.exec(body)
  if (!m) return ''
  const rest = body.slice(m.index + m[0].length)
  const next = rest.search(/^## /m)
  return (next < 0 ? rest : rest.slice(0, next)).trim()
}

export function parseNote(path: string, raw: string): Note {
  const { fmText, body } = splitFm(raw)
  const fm = parseFm(fmText)
  const title = (body.match(/^# (.+)$/m) || [])[1]?.trim() ?? path.split('/').pop()!.replace(/\.md$/, '')
  const resources: Resource[] = []
  let type = 'article'
  for (const line of section(body, 'Resources').split('\n')) {
    const h = line.match(/^### (.+)$/)
    if (h) { type = TYPE_BY_HEADING[h[1].trim()] ?? 'article'; continue }
    const r = line.match(/^- (?:\[[ xX]\] )?\[(.+?)\]\((\S+?)\)/)
    if (r) resources.push({ type, title: r[1], url: r[2] })
  }
  const myIdx = body.search(/^## My notes\s*$/m)
  const myNotes = myIdx < 0 ? '' : body.slice(myIdx).replace(/^## My notes\s*\n?/, '').replace(PLACEHOLDER, '').trim()
  return { path, raw, fm, title, summary: section(body, 'Summary'), resources, myNotes }
}

/** Set one frontmatter key (value JSON-encoded, matching the generator's format). */
export function setFm(raw: string, key: string, value: unknown): string {
  const t = raw.replace(/\r\n/g, '\n')
  const end = t.indexOf('\n---', 4)
  if (!t.startsWith('---\n') || end < 0) return raw
  const fmText = t.slice(4, end)
  const line = `${key}: ${typeof value === 'boolean' ? value : JSON.stringify(value)}`
  const re = new RegExp(`^${key}:.*$`, 'm')
  const next = re.test(fmText) ? fmText.replace(re, line) : fmText + '\n' + line
  return '---\n' + next + t.slice(end)
}

export function setMyNotes(raw: string, text: string): string {
  const t = raw.replace(/\r\n/g, '\n')
  const idx = t.search(/^## My notes\s*$/m)
  const content = text.trim() ? text.trim() + '\n' : '<!-- Your own notes. The app edits only this section; regeneration keeps it. -->\n'
  if (idx < 0) return t.replace(/\n*$/, '\n\n## My notes\n\n' + content)
  return t.slice(0, idx) + '## My notes\n\n' + content
}

/** Very small inline markdown → HTML (links, bold, code) for summaries. Escapes everything else. */
export function inlineMd(s: string): string {
  const esc = s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
  return esc
    .replace(/\[([^\]]+)\]\((https?:[^)\s]+)\)/g, '<a href="$2" data-ext="1">$1</a>')
    .replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>')
    .replace(/`([^`]+)`/g, '<code>$1</code>')
    .replace(/\n{2,}/g, '<br/><br/>')
}

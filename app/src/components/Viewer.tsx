// Shows a resource without leaving the app: YouTube embed, framed page, or offline copy.
import { useEffect, useRef, useState } from 'react'
import { marked } from 'marked'
import { backend, openExternal, openReader } from '../lib/backend'
import { getState, loadOffline, offlineFile } from '../lib/store'

export interface ViewItem { title: string; url: string; embed?: string | null; frameable?: boolean; offline?: string | null }

function stripMacros(md: string) {
  return md
    .replace(/^---\n[\s\S]*?\n---\n/, '')
    .replace(/\{\{\s*htmlelement\(\s*["']([^"']+)["'][^)]*\)\s*\}\}/gi, '`<$1>`')
    .replace(/\{\{\s*(?:cssxref|jsxref|domxref|glossary|httpheader|httpmethod|httpstatus|htmlattrxref|svgelement|svgattr)\(\s*["']([^"']+)["'](?:\s*,\s*["']([^"']*)["'])?[^)]*\)\s*\}\}/gi, (_, a, b) => '`' + (b || a) + '`')
    .replace(/\{\{\s*(?:index|indexsee)\b[^}]*\}\}/g, '')
    .replace(/\{\{[^{}]*\}\}/g, '')
}

/** javascript.info: drop [cut], ```js run -> ```js. */
const jsinfo = (md: string) => md.replace(/^\[cut\]\s*$/gm, '').replace(/^```(\w+)[^\n]*$/gm, '```$1')

/** Pro Git is AsciiDoc: minimal conversion of headings, source blocks, emphasis and links. */
function asciidocToMd(t: string) {
  const out: string[] = []
  let inCode = false
  for (const line of t.replace(/\r\n/g, '\n').split('\n')) {
    if (/^-{4,}$/.test(line) || /^\.{4,}$/.test(line)) { out.push(inCode ? '```' : '```'); inCode = !inCode; continue }
    if (inCode) { out.push(line); continue }
    if (/^\[(source|listing|literal)[^\]]*\]$/.test(line) || /^\[\[.*\]\]$/.test(line) || /^(ifdef|ifndef|endif|include|image)::/.test(line) || /^\(\(\(.*\)\)\)$/.test(line)) continue
    const h = line.match(/^(={1,6}) (.+)$/)
    if (h) { out.push('#'.repeat(h[1].length) + ' ' + h[2]); continue }
    out.push(line
      .replace(/(https?:\/\/[^\s[]+)\[([^\]]+)\]/g, '[$2]($1)')
      .replace(/<<([^,>]+),([^>]+)>>/g, '*$2*').replace(/<<([^>]+)>>/g, '*$1*')
      .replace(/\(\(\([^)]*\)\)\)/g, '')
      .replace(/(^|\W)_([^_]+)_(?=\W|$)/g, '$1*$2*')
      .replace(/(^|[^`])\+([^+\s][^+]*)\+/g, '$1`$2`'))
  }
  return out.join('\n')
}

function toMarkdown(file: string, text: string) {
  if (file.endsWith('.asc') || file.endsWith('.adoc')) return asciidocToMd(text)
  return jsinfo(stripMacros(text))
}

/** Offline mirrors are trusted-ish, but the webview has IPC access: strip anything executable. */
function sanitize(html: string) {
  const doc = new DOMParser().parseFromString(html, 'text/html')
  doc.querySelectorAll('script,iframe,object,embed,style,link,meta,form').forEach(e => e.remove())
  doc.querySelectorAll('*').forEach(el => {
    for (const a of [...el.attributes]) {
      if (/^on/i.test(a.name) || (/^(href|src|xlink:href)$/i.test(a.name) && /^\s*javascript:/i.test(a.value))) el.removeAttribute(a.name)
    }
  })
  doc.querySelectorAll('img').forEach(img => { if (!/^https?:/.test(img.getAttribute('src') || '')) img.remove() })
  return doc.body.innerHTML
}

function OfflineReader({ file, baseUrl }: { file: string; baseUrl: string }) {
  const [html, setHtml] = useState('<p class="muted">Loading offline copy…</p>')
  const [current, setCurrent] = useState({ file, baseUrl })
  const ref = useRef<HTMLDivElement>(null)
  useEffect(() => { setCurrent({ file, baseUrl }) }, [file, baseUrl])
  useEffect(() => {
    backend.read('offline/' + current.file)
      .then(md => setHtml(sanitize(marked.parse(toMarkdown(current.file, md), { async: false }) as string)))
      .catch(() => setHtml('<p class="muted">Offline file missing.</p>'))
    ref.current?.scrollTo(0, 0)
  }, [current])
  const onClick = (e: React.MouseEvent) => {
    const a = (e.target as HTMLElement).closest('a')
    if (!a) return
    e.preventDefault()
    const href = a.getAttribute('href') || ''
    let abs: string
    try { abs = new URL(href, current.baseUrl).toString() } catch { return }
    const f = offlineFile(abs)
    if (f) setCurrent({ file: f, baseUrl: abs })
    else openReader(abs, a.textContent || 'Reader')
  }
  return <div ref={ref} className="reader md" onClick={onClick} dangerouslySetInnerHTML={{ __html: html }} />
}

export default function Viewer({ item, onClose }: { item: ViewItem; onClose: () => void }) {
  const [mode, setMode] = useState<'embed' | 'frame' | 'offline' | 'none'>('none')
  const [off, setOff] = useState<string | null>(item.offline ?? null)
  useEffect(() => {
    let alive = true
    loadOffline()?.then(() => { if (alive && !item.embed) setOff(offlineFile(item.url)) })
    if (getState().offline && !item.embed) setOff(offlineFile(item.url))
    return () => { alive = false }
  }, [item])
  useEffect(() => {
    setMode(item.embed ? 'embed' : off ? 'offline' : item.frameable ? 'frame' : 'none')
  }, [item, off])

  return (
    <div className="viewer glass">
      <div className="viewer-bar">
        <div className="viewer-title" title={item.title}>{item.title}</div>
        {!item.embed && (
          <div className="seg small">
            {off && <button className={mode === 'offline' ? 'on' : ''} onClick={() => setMode('offline')}>Offline copy</button>}
            {item.frameable && <button className={mode === 'frame' ? 'on' : ''} onClick={() => setMode('frame')}>Live page</button>}
            <button onClick={() => openReader(item.url, item.title)}>App window</button>
          </div>
        )}
        <button className="icon-btn" title="Open in browser" onClick={() => openExternal(item.url)}>↗</button>
        <button className="icon-btn" title="Close" onClick={onClose}>✕</button>
      </div>
      <div className="viewer-body">
        {mode === 'embed' && (
          <iframe className="yt" src={item.embed! + '?rel=0&modestbranding=1'} title={item.title}
            referrerPolicy="strict-origin-when-cross-origin" allow="encrypted-media; picture-in-picture; fullscreen; autoplay" allowFullScreen />
        )}
        {mode === 'frame' && <iframe className="page" src={item.url} title={item.title} referrerPolicy="strict-origin-when-cross-origin" sandbox="allow-scripts allow-same-origin allow-popups allow-forms" />}
        {mode === 'offline' && off && <OfflineReader file={off} baseUrl={item.url} />}
        {mode === 'none' && (
          <div className="viewer-empty">
            <p>This site doesn't allow being shown inside another page.</p>
            <button className="btn" onClick={() => openReader(item.url, item.title)}>Open in an app window</button>
          </div>
        )}
      </div>
    </div>
  )
}

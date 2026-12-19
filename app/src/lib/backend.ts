// One interface, two transports: Tauri IPC in the desktop app, the Vite dev bridge in a browser.
import { invoke } from '@tauri-apps/api/core'

export const isTauri = typeof window !== 'undefined' && '__TAURI_INTERNALS__' in window

async function call<T>(cmd: string, args: Record<string, unknown> = {}): Promise<T> {
  if (isTauri) return invoke<T>(cmd, args)
  const r = await fetch('/__dev/' + cmd, { method: 'POST', body: JSON.stringify(args) })
  const v = await r.json()
  if (!r.ok) throw new Error(String(v))
  return v as T
}

export const backend = {
  rootPath: () => call<string>('root_path'),
  read: (rel: string) => call<string>('fs_read', { rel }),
  readMany: (rels: string[]) => call<(string | null)[]>('fs_read_many', { rels }),
  exists: (rel: string) => call<boolean>('fs_exists', { rel }),
  list: (rel: string) => call<{ name: string; dir: boolean }[]>('fs_list', { rel }),
  write: (rel: string, content: string) => call<void>('fs_write', { rel, content }),
  append: (rel: string, content: string) => call<void>('fs_append', { rel, content }),
  authStatus: () => call<boolean>('auth_status'),
  authSet: (password: string, current?: string) => call<void>('auth_set', { password, current: current ?? null }),
  authVerify: (password: string) => call<boolean>('auth_verify', { password }),
}

export async function readJson<T>(rel: string): Promise<T | null> {
  try { return JSON.parse(await backend.read(rel)) as T } catch { return null }
}

/** Open a page that can't be framed: an in-app window in Tauri, a new tab in the browser. */
export async function openReader(url: string, title = 'Reader') {
  if (isTauri) {
    const { WebviewWindow } = await import('@tauri-apps/api/webviewWindow')
    const label = 'reader-' + Math.abs([...url].reduce((h, c) => (h * 31 + c.charCodeAt(0)) | 0, 7))
    const existing = await WebviewWindow.getByLabel(label)
    if (existing) { await existing.setFocus(); return }
    new WebviewWindow(label, { url, title, width: 1100, height: 820, center: true })
  } else window.open(url, '_blank', 'noopener')
}

export async function openExternal(url: string) {
  if (isTauri) { const { openUrl } = await import('@tauri-apps/plugin-opener'); await openUrl(url) }
  else window.open(url, '_blank', 'noopener')
}

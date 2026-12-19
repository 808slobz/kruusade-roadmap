import react from '@vitejs/plugin-react'
import { defineConfig, type Plugin } from 'vite'
import fs from 'node:fs'
import path from 'node:path'
import crypto from 'node:crypto'

// Dev-only bridge so the UI can run in a normal browser (for quick checks and screenshots).
// Mirrors the Rust commands in src-tauri/src/lib.rs: same path rules, writes only to vault/*.md.
const ROOT = path.resolve(__dirname, '..')
const safe = (rel: string) => {
  if (!rel || path.isAbsolute(rel) || rel.split(/[\\/]/).some(p => p === '..' || p === '.' || p === '')) throw new Error('path not allowed: ' + rel)
  return path.join(ROOT, rel)
}
const writable = (rel: string) => {
  if (!rel.startsWith('vault/') || !rel.endsWith('.md')) throw new Error('write not allowed: ' + rel)
  return safe(rel)
}
let devHash: string | null = null // in-memory password for browser dev sessions only

function devFs(): Plugin {
  return {
    name: 'kruusade-dev-fs',
    apply: 'serve',
    configureServer(server) {
      server.middlewares.use('/__dev', (req, res) => {
        let body = ''
        req.on('data', c => (body += c))
        req.on('end', () => {
          const send = (v: unknown, code = 200) => { res.statusCode = code; res.setHeader('content-type', 'application/json'); res.end(JSON.stringify(v)) }
          try {
            const a = body ? JSON.parse(body) : {}
            const cmd = (req.url || '').replace(/^\//, '').split('?')[0]
            switch (cmd) {
              case 'root_path': return send(ROOT)
              case 'fs_read': return send(fs.readFileSync(safe(a.rel), 'utf8'))
              case 'fs_read_many': return send(a.rels.map((r: string) => { try { return fs.readFileSync(safe(r), 'utf8') } catch { return null } }))
              case 'fs_exists': return send(fs.existsSync(safe(a.rel)))
              case 'fs_list': return send(fs.readdirSync(safe(a.rel), { withFileTypes: true }).map(e => ({ name: e.name, dir: e.isDirectory() })).sort((x, y) => x.name.localeCompare(y.name)))
              case 'fs_write': { const p = writable(a.rel); fs.writeFileSync(p + '.tmp', a.content); fs.renameSync(p + '.tmp', p); return send(null) }
              case 'fs_append': fs.appendFileSync(writable(a.rel), a.content); return send(null)
              case 'auth_status': return send(devHash !== null)
              case 'auth_set': {
                if ((a.password || '').length < 8) return send('Use at least 8 characters.', 400)
                devHash = crypto.createHash('sha256').update(a.password).digest('hex'); return send(null)
              }
              case 'auth_verify': return send(devHash === crypto.createHash('sha256').update(a.password || '').digest('hex'))
              default: return send('unknown command ' + cmd, 404)
            }
          } catch (e) { send(String((e as Error).message), 500) }
        })
      })
    },
  }
}

export default defineConfig({
  plugins: [react(), devFs()],
  clearScreen: false,
  server: { port: 5173, strictPort: true },
})

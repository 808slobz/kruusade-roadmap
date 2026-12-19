// Minimal helper for the app: resolve a public URL to an offline file via manifest.json.
// Usage:  const { loadIndex, findOffline } = require('./lookup.js');
//         const idx = loadIndex(manifestObject);  findOffline(idx, url) -> 'sources/...md' | null
// Paths in the manifest are relative to the offline/ folder.

function normalizeUrl(url) {
  let u;
  try { u = new URL(url.trim()); } catch { return null; }
  let host = u.hostname.toLowerCase().replace(/^www\./, '');
  let path;
  try { path = decodeURIComponent(u.pathname); } catch { path = u.pathname; }
  path = path.replace(/\/+$/, '').toLowerCase() || '/';
  if (host === 'developer.mozilla.org' && path.startsWith('/docs/')) path = '/en-us' + path;
  return host + path; // query string and #fragment are dropped on purpose
}

function loadIndex(manifest) {
  const idx = new Map();
  for (const [url, file] of Object.entries(manifest.pages)) {
    const k = normalizeUrl(url);
    if (k && !idx.has(k)) idx.set(k, file);
  }
  return idx;
}

function findOffline(idx, url) {
  const k = normalizeUrl(url);
  return (k && idx.get(k)) || null;
}

// Very small KumaScript/directive stripper for MDN + Eloquent JS markdown.
// {{cssxref("display")}} -> `display`, {{HTMLElement("div")}} -> `<div>`, other macros removed.
function stripMacros(md) {
  return md
    .replace(/\{\{\s*htmlelement\(\s*["']([^"']+)["'][^)]*\)\s*\}\}/gi, '`<$1>`')
    .replace(/\{\{\s*(?:cssxref|jsxref|domxref|glossary|httpheader|httpmethod|httpstatus|htmlattrxref|svgelement|svgattr)\(\s*["']([^"']+)["'](?:\s*,\s*["']([^"']*)["'])?[^)]*\)\s*\}\}/gi,
      (_, a, b) => '`' + (b || a) + '`')
    .replace(/\{\{\s*(?:index|indexsee)\b[^}]*\}\}/g, '')          // Eloquent JS
    .replace(/\{\{\s*figure\s*\{[^}]*url:\s*"([^"]+)"[^}]*\}\s*\}\}/g, '![]($1)')
    .replace(/\{\{[^{}]*\}\}/g, '');                                // anything else
}

module.exports = { normalizeUrl, loadIndex, findOffline, stripMacros };

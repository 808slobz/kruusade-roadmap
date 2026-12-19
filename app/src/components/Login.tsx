// Placeholder login in Kruusade house style. To be matched to the website's login once screenshots arrive.
import { useEffect, useState } from 'react'
import { backend } from '../lib/backend'

export default function Login({ onUnlock }: { onUnlock: () => void }) {
  const [hasPw, setHasPw] = useState<boolean | null>(null)
  const [pw, setPw] = useState('')
  const [pw2, setPw2] = useState('')
  const [err, setErr] = useState('')
  const [busy, setBusy] = useState(false)
  useEffect(() => { backend.authStatus().then(setHasPw).catch(() => setHasPw(false)) }, [])

  const submit = async (e: React.FormEvent) => {
    e.preventDefault(); setErr(''); setBusy(true)
    try {
      if (hasPw) {
        if (await backend.authVerify(pw)) onUnlock(); else { setErr('That password doesn’t match.'); setPw('') }
      } else {
        if (pw.length < 8) throw new Error('Use at least 8 characters.')
        if (pw !== pw2) throw new Error('The two passwords don’t match.')
        await backend.authSet(pw); onUnlock()
      }
    } catch (x) { setErr(String((x as Error).message ?? x)) } finally { setBusy(false) }
  }

  return (
    <div className="login">
      <form className="login-card glass" onSubmit={submit}>
        <div className="wordmark">Kruusade</div>
        <div className="kicker">Learn to build.</div>
        <p className="login-sub">{hasPw === false ? 'First run: choose a password for this app. Only a hash is stored on this PC.' : 'Welcome back. Unlock your roadmap.'}</p>
        <label className="field">
          <span>Password</span>
          <input type="password" autoFocus value={pw} onChange={e => setPw(e.target.value)} autoComplete={hasPw ? 'current-password' : 'new-password'} />
        </label>
        {hasPw === false && (
          <label className="field">
            <span>Confirm password</span>
            <input type="password" value={pw2} onChange={e => setPw2(e.target.value)} autoComplete="new-password" />
          </label>
        )}
        {err && <div className="login-err">{err}</div>}
        <button className="btn primary wide" disabled={busy || hasPw === null || !pw}>{busy ? 'Checking…' : hasPw === false ? 'Set password' : 'Unlock'}</button>
        <div className="caption">Personal learning program · local only</div>
      </form>
    </div>
  )
}

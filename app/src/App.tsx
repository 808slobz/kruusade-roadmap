import { useEffect, useState } from 'react'
import Login from './components/Login'
import SideMenu from './components/SideMenu'
import Roadmap, { RoadmapsIndex } from './pages/Roadmap'
import Home from './pages/Home'
import Program from './pages/Program'
import { Library, Projects, Settings, Videos } from './pages/Media'
import { useRoute } from './lib/router'
import { loadAll, useStore } from './lib/store'

export default function App() {
  const [unlocked, setUnlocked] = useState(false)
  const [collapsed, setCollapsed] = useState(() => localStorage.getItem('menuCollapsed') === '1')
  const ready = useStore(s => s.ready)
  const error = useStore(s => s.error)
  const route = useRoute()

  useEffect(() => { document.documentElement.style.setProperty('--bg-dim', localStorage.getItem('bgDim') ?? '0.62') }, [])
  useEffect(() => { if (unlocked && !ready) loadAll() }, [unlocked])
  useEffect(() => { localStorage.setItem('menuCollapsed', collapsed ? '1' : '0') }, [collapsed])

  if (!unlocked) return <><div className="bg" /><Login onUnlock={() => setUnlocked(true)} /></>

  let page = <Home />
  if (route.page === 'roadmap') page = <Roadmap key={route.slug} />
  else if (route.page === 'roadmaps') page = <RoadmapsIndex />
  else if (route.page === 'program') page = <Program />
  else if (route.page === 'videos') page = <Videos />
  else if (route.page === 'library') page = <Library />
  else if (route.page === 'projects') page = <Projects />
  else if (route.page === 'settings') page = <Settings />

  return (
    <>
      <div className="bg" />
      <div className={'shell' + (collapsed ? ' collapsed' : '')}>
        <SideMenu onLock={() => setUnlocked(false)} collapsed={collapsed} onToggle={() => setCollapsed(c => !c)} />
        <main className="main">
          {error ? <div className="pad-page"><h2>Couldn’t load the vault</h2><p className="muted">{error}</p></div>
            : !ready ? <div className="pad-page muted">Loading 516 notes…</div>
            : page}
        </main>
      </div>
    </>
  )
}

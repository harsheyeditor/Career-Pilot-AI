import { Outlet } from 'react-router-dom'
import { Navbar } from './Navbar'
import { Sidebar } from './Sidebar'

/**
 * AppLayout — main layout wrapper.
 */
import { ErrorBoundary } from '../components/ui/ErrorBoundary'

export function AppLayout() {
  return (
    <ErrorBoundary>
      <div className="flex h-screen bg-zinc-950 text-white overflow-hidden selection:bg-brand-500/30">
        <Sidebar />
        
        <div className="flex flex-1 flex-col overflow-hidden relative">
          <div className="absolute inset-0 bg-brand-500/5 bg-[radial-gradient(ellipse_at_top,_var(--tw-gradient-stops))] from-brand-500/10 via-zinc-950 to-zinc-950 -z-10" />
          <Navbar />
          <main className="flex-1 overflow-y-auto overflow-x-hidden p-6 md:p-8">
            <Outlet />
          </main>
        </div>
      </div>
    </ErrorBoundary>
  )
}

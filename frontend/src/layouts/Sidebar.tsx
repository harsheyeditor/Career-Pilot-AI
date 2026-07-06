import { Link, useLocation } from 'react-router-dom'
import { icons } from '@/design'
import { cn } from '@/utils'

const sidebarItems = [
  { label: 'Dashboard', href: '/dashboard', icon: icons.dashboard },
  { label: 'Profile', href: '/profile', icon: icons.profile },
  { label: 'Analysis', href: '/analysis', icon: icons.analysis, disabled: true },
  { label: 'Recommendations', href: '/recommendations', icon: icons.recommendations, disabled: true },
  { label: 'Roadmap', href: '/roadmap', icon: icons.roadmap, disabled: true },
  { label: 'Reports', href: '/reports', icon: icons.reports },
  { label: 'Settings', href: '/settings', icon: icons.settings, disabled: true },
]

export function Sidebar() {
  const location = useLocation()

  return (
    <aside className="hidden w-56 shrink-0 border-r border-white/10 md:block bg-zinc-950/50 backdrop-blur-xl z-20">
      <div className="sticky top-16 flex flex-col gap-1 p-3 pt-4 h-[calc(100vh-4rem)]">
        <p className="mb-2 px-3 text-xs font-semibold uppercase tracking-widest text-white/30">
          Navigation
        </p>
        {sidebarItems.map((item) => {
          const Icon = item.icon
          const active = location.pathname === item.href

          return (
            <div key={item.href}>
              {item.disabled ? (
                <div className="flex items-center gap-3 rounded-lg px-3 py-2.5 text-sm font-medium text-white/20 cursor-not-allowed">
                  <Icon className="h-4 w-4" />
                  <span>{item.label}</span>
                  <span className="ml-auto text-[10px] font-bold tracking-wider bg-white/5 text-white/30 rounded px-1.5 py-0.5">
                    SOON
                  </span>
                </div>
              ) : (
                <Link
                  to={item.href}
                  className={cn(
                    'flex items-center gap-3 rounded-lg px-3 py-2.5 text-sm font-medium transition-all group relative overflow-hidden',
                    active
                      ? 'bg-brand-600/20 text-brand-400'
                      : 'text-white/60 hover:bg-white/5 hover:text-white'
                  )}
                >
                  {active && (
                    <div className="absolute left-0 top-0 bottom-0 w-1 bg-brand-500 rounded-r-full" />
                  )}
                  <Icon className={cn("h-4 w-4 transition-transform", active ? "" : "group-hover:scale-110")} />
                  {item.label}
                </Link>
              )}
            </div>
          )
        })}

        <div className="mt-auto pt-4 border-t border-white/10">
          <p className="px-3 text-[10px] text-white/20 font-medium tracking-wide">Release Candidate · v1.0.0-rc</p>
        </div>
      </div>
    </aside>
  )
}

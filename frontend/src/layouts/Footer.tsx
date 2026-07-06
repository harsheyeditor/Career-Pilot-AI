import { BrainCircuit } from 'lucide-react'

export function Footer() {
  return (
    <footer className="border-t border-white/10 py-6">
      <div className="mx-auto flex max-w-7xl items-center justify-between px-4 sm:px-6">
        <div className="flex items-center gap-2 text-white/40">
          <BrainCircuit className="h-4 w-4" />
          <span className="text-xs">CareerPilot AI · v0.1.0</span>
        </div>
        <p className="text-xs text-white/20">
          Explainable Career Intelligence Platform
        </p>
      </div>
    </footer>
  )
}

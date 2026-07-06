import { Link } from 'react-router-dom'
import { motion } from 'framer-motion'
import { BrainCircuit, ArrowLeft } from 'lucide-react'

export function NotFoundPage() {
  return (
    <div className="flex min-h-screen flex-col items-center justify-center bg-[hsl(222,47%,6%)] px-4 text-center">
      <motion.div
        initial={{ opacity: 0, scale: 0.95 }}
        animate={{ opacity: 1, scale: 1 }}
        transition={{ duration: 0.4 }}
        className="space-y-6"
      >
        {/* Icon */}
        <div className="mx-auto flex h-20 w-20 items-center justify-center rounded-3xl bg-brand-600/20">
          <BrainCircuit className="h-10 w-10 text-brand-400" />
        </div>

        {/* 404 */}
        <div>
          <p className="text-7xl font-bold text-brand-500/30">404</p>
          <h1 className="mt-2 text-2xl font-bold text-white">Page Not Found</h1>
          <p className="mt-2 text-sm text-white/50">
            The page you are looking for does not exist or has been moved.
          </p>
        </div>

        {/* Back home */}
        <Link
          to="/"
          className="inline-flex items-center gap-2 rounded-xl bg-brand-600 px-6 py-3 text-sm font-semibold text-white transition-all hover:bg-brand-500"
        >
          <ArrowLeft className="h-4 w-4" />
          Back to Home
        </Link>
      </motion.div>
    </div>
  )
}

import { Link } from 'react-router-dom'
import { motion } from 'framer-motion'
import { BrainCircuit, ArrowRight, Target, Route, BarChart3 } from 'lucide-react'

const features = [
  {
    icon: BarChart3,
    title: 'Career Readiness',
    description: 'Understand exactly where you stand with an AI-powered career readiness score.',
  },
  {
    icon: Target,
    title: 'Skill Gap Analysis',
    description: 'Discover the precise skills you need to reach your target role.',
  },
  {
    icon: Route,
    title: 'Learning Roadmap',
    description: 'Get a personalized, dependency-ordered roadmap to your dream career.',
  },
]

export function LandingPage() {
  return (
    <div className="min-h-screen bg-[hsl(222,47%,6%)] text-white">
      {/* Hero */}
      <section className="relative flex flex-col items-center justify-center px-4 pt-24 pb-20 text-center sm:pt-32">
        {/* Gradient orb */}
        <div className="pointer-events-none absolute inset-0 overflow-hidden">
          <div className="absolute left-1/2 top-1/4 h-[500px] w-[500px] -translate-x-1/2 rounded-full bg-brand-600/10 blur-[120px]" />
        </div>

        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6 }}
          className="relative"
        >
          {/* Badge */}
          <div className="mb-6 inline-flex items-center gap-2 rounded-full border border-brand-500/30 bg-brand-600/10 px-4 py-1.5 text-sm text-brand-400">
            <BrainCircuit className="h-3.5 w-3.5" />
            Explainable Career Intelligence
          </div>

          {/* Headline */}
          <h1 className="mx-auto max-w-3xl text-4xl font-bold leading-tight tracking-tight sm:text-5xl lg:text-6xl">
            Navigate Your Career with{' '}
            <span className="text-gradient">AI-Powered Intelligence</span>
          </h1>

          <p className="mx-auto mt-6 max-w-xl text-base text-white/60 sm:text-lg">
            CareerPilot AI analyzes your profile, identifies skill gaps, and generates a
            personalized roadmap — with full explainability at every step.
          </p>

          {/* CTAs */}
          <div className="mt-10 flex flex-col items-center gap-3 sm:flex-row sm:justify-center">
            <Link
              to="/wizard"
              className="inline-flex items-center gap-2 rounded-xl bg-brand-600 px-6 py-3 text-sm font-semibold text-white transition-all hover:bg-brand-500 hover:shadow-lg hover:shadow-brand-600/25"
            >
              Set Up Profile <ArrowRight className="h-4 w-4" />
            </Link>
            <Link
              to="/dashboard"
              className="inline-flex items-center gap-2 rounded-xl border border-white/10 px-6 py-3 text-sm font-semibold text-white/70 transition-all hover:border-white/20 hover:text-white"
            >
              Go to Dashboard
            </Link>
          </div>
        </motion.div>
      </section>

      {/* Features */}
      <section className="mx-auto max-w-5xl px-4 pb-24">
        <div className="grid gap-4 sm:grid-cols-3">
          {features.map((feature, i) => {
            const Icon = feature.icon
            return (
              <motion.div
                key={feature.title}
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: 0.2 + i * 0.1, duration: 0.5 }}
                className="glass rounded-2xl p-6 transition-all hover:border-white/20"
              >
                <div className="mb-4 flex h-10 w-10 items-center justify-center rounded-xl bg-brand-600/20">
                  <Icon className="h-5 w-5 text-brand-400" />
                </div>
                <h3 className="mb-2 text-sm font-semibold text-white">{feature.title}</h3>
                <p className="text-xs leading-relaxed text-white/50">{feature.description}</p>
              </motion.div>
            )
          })}
        </div>

        {/* Three Questions */}
        <motion.div
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ delay: 0.6 }}
          className="mt-8 glass rounded-2xl p-8 text-center"
        >
          <p className="mb-6 text-xs uppercase tracking-widest text-white/30">
            Three Questions. One Platform.
          </p>
          <div className="grid gap-4 sm:grid-cols-3">
            {[
              { q: '01', text: 'Where am I today?' },
              { q: '02', text: 'Where do I want to go?' },
              { q: '03', text: 'How do I get there?' },
            ].map((item) => (
              <div key={item.q} className="text-center">
                <p className="text-3xl font-bold text-brand-500">{item.q}</p>
                <p className="mt-2 text-sm text-white/60">{item.text}</p>
              </div>
            ))}
          </div>
        </motion.div>
      </section>
    </div>
  )
}

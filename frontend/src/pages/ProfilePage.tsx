import { motion } from 'framer-motion'
import { User, Briefcase, MapPin, DollarSign } from 'lucide-react'

const fields = [
  { icon: User, label: 'Full Name', placeholder: 'e.g. Harsh Sharma', disabled: true },
  { icon: Briefcase, label: 'Current Role', placeholder: 'e.g. Data Scientist', disabled: true },
  { icon: DollarSign, label: 'Current Salary (LPA)', placeholder: 'e.g. 8.5', disabled: true },
  { icon: MapPin, label: 'Location', placeholder: 'e.g. Bangalore, India', disabled: true },
]

export function ProfilePage() {
  return (
    <div className="space-y-6">
      {/* Header */}
      <motion.div
        initial={{ opacity: 0, y: 12 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.4 }}
      >
        <h1 className="text-2xl font-bold text-white">Career Profile</h1>
        <p className="mt-1 text-sm text-white/50">
          Your career profile powers all AI analysis — Sprint 0.1 Foundation
        </p>
      </motion.div>

      {/* Profile form placeholder */}
      <motion.div
        initial={{ opacity: 0, y: 16 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ delay: 0.1 }}
        className="glass rounded-2xl p-6"
      >
        <div className="flex items-center gap-3 mb-6">
          <div className="flex h-12 w-12 items-center justify-center rounded-2xl bg-brand-600/20">
            <User className="h-6 w-6 text-brand-400" />
          </div>
          <div>
            <p className="font-semibold text-white">Career Profile</p>
            <p className="text-xs text-white/40">Profile form — available in Sprint 1</p>
          </div>
        </div>

        <div className="grid gap-4 sm:grid-cols-2">
          {fields.map((field) => {
            const Icon = field.icon
            return (
              <div key={field.label} className="space-y-1.5">
                <label className="flex items-center gap-1.5 text-xs font-medium text-white/50">
                  <Icon className="h-3.5 w-3.5" />
                  {field.label}
                </label>
                <input
                  type="text"
                  placeholder={field.placeholder}
                  disabled={field.disabled}
                  className="w-full rounded-xl border border-white/10 bg-white/5 px-3 py-2.5 text-sm text-white/30 placeholder:text-white/20 cursor-not-allowed"
                />
              </div>
            )
          })}
        </div>

        <div className="mt-6 flex items-center justify-end">
          <button
            disabled
            className="rounded-xl bg-brand-600/30 px-5 py-2.5 text-sm font-semibold text-white/30 cursor-not-allowed"
          >
            Save Profile (Sprint 1)
          </button>
        </div>
      </motion.div>
    </div>
  )
}

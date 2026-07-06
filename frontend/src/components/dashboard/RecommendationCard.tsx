import { motion } from 'framer-motion';
import { icons } from '@/design';
import { cn } from '@/utils';

interface RecommendationCardProps {
  title: string;
  type: string;
  priority: string;
  roiScore: number;
  estimatedHours: number;
  rationale: string;
  delay?: number;
}

export function RecommendationCard({
  title,
  type,
  priority,
  roiScore,
  estimatedHours,
  rationale,
  delay = 0,
}: RecommendationCardProps) {
  // Determine semantic styling based on priority
  let priorityColor = 'text-blue-400 bg-blue-400/10 border-blue-400/20';
  let PriorityIcon = icons.info;
  
  if (priority.toUpperCase() === 'HIGH') {
    priorityColor = 'text-rose-400 bg-rose-400/10 border-rose-400/20';
    PriorityIcon = icons.warning;
  } else if (priority.toUpperCase() === 'MEDIUM') {
    priorityColor = 'text-amber-400 bg-amber-400/10 border-amber-400/20';
  } else if (priority.toUpperCase() === 'LOW') {
    priorityColor = 'text-emerald-400 bg-emerald-400/10 border-emerald-400/20';
    PriorityIcon = icons.success;
  }

  return (
    <motion.div
      initial={{ opacity: 0, y: 15 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ delay, duration: 0.4 }}
      className="group relative overflow-hidden rounded-2xl border border-white/5 bg-white/[0.02] p-5 transition-all hover:bg-white/[0.04] hover:shadow-[0_8px_32px_rgba(0,0,0,0.4)]"
    >
      <div className="flex items-start justify-between mb-3">
        <div>
          <h3 className="text-lg font-bold text-white">{title}</h3>
          <p className="text-xs font-medium text-white/40 uppercase tracking-wider mt-1">{type}</p>
        </div>
        <div className={cn('flex items-center gap-1.5 rounded-full border px-2.5 py-1 text-[10px] font-bold uppercase tracking-wider', priorityColor)}>
          <PriorityIcon className="h-3 w-3" />
          <span>{priority}</span>
        </div>
      </div>

      <p className="text-sm text-white/60 mb-5 leading-relaxed line-clamp-2 group-hover:line-clamp-none transition-all">
        {rationale}
      </p>

      <div className="grid grid-cols-2 gap-3 mb-5 border-t border-white/5 pt-4">
        <div>
          <p className="text-[10px] font-semibold text-white/40 uppercase tracking-wider">ROI Score</p>
          <div className="flex items-baseline gap-1 mt-1">
            <span className="text-xl font-bold text-brand-400">{roiScore}</span>
            <span className="text-xs text-brand-400/50">/100</span>
          </div>
        </div>
        <div>
          <p className="text-[10px] font-semibold text-white/40 uppercase tracking-wider">Time Cost</p>
          <div className="flex items-baseline gap-1 mt-1">
            <span className="text-xl font-bold text-white/80">{estimatedHours}</span>
            <span className="text-xs text-white/40">hrs</span>
          </div>
        </div>
      </div>

      <button className="w-full rounded-xl bg-white/5 py-2.5 text-sm font-medium text-white transition-all hover:bg-brand-500 hover:text-white flex items-center justify-center gap-2 group/btn">
        <span>Learn More</span>
        <icons.arrowRight className="h-4 w-4 transition-transform group-hover/btn:translate-x-1" />
      </button>
    </motion.div>
  );
}

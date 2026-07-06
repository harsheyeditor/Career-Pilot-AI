import { motion } from 'framer-motion';
import { LucideIcon } from 'lucide-react';
import { icons } from '@/design';

interface EmptyStateProps {
  icon?: LucideIcon;
  title: string;
  description: string;
  actionLabel?: string;
  onAction?: () => void;
}

export function EmptyState({ 
  icon: Icon = icons.info, 
  title, 
  description, 
  actionLabel, 
  onAction 
}: EmptyStateProps) {
  return (
    <motion.div 
      initial={{ opacity: 0, scale: 0.95 }}
      animate={{ opacity: 1, scale: 1 }}
      className="flex flex-col items-center justify-center rounded-2xl border border-white/5 bg-white/[0.02] p-12 text-center"
    >
      <div className="mb-6 flex h-16 w-16 items-center justify-center rounded-full bg-brand-600/10 text-brand-400 ring-4 ring-brand-500/10">
        <Icon className="h-8 w-8" />
      </div>
      
      <h3 className="mb-2 text-xl font-semibold text-white">{title}</h3>
      <p className="mb-8 max-w-sm text-sm text-white/50 leading-relaxed">
        {description}
      </p>
      
      {actionLabel && onAction && (
        <button
          onClick={onAction}
          className="group relative inline-flex items-center justify-center gap-2 overflow-hidden rounded-full bg-brand-500 px-6 py-2.5 text-sm font-medium text-white transition-all hover:bg-brand-400 hover:ring-4 hover:ring-brand-500/20"
        >
          <span>{actionLabel}</span>
          <icons.arrowRight className="h-4 w-4 transition-transform group-hover:translate-x-1" />
        </button>
      )}
    </motion.div>
  );
}

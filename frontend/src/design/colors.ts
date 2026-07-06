export const colors = {
  // Semantic Colors
  semantic: {
    success: 'text-emerald-400',
    successBg: 'bg-emerald-400/10',
    successBorder: 'border-emerald-400/20',
    
    info: 'text-blue-400',
    infoBg: 'bg-blue-400/10',
    infoBorder: 'border-blue-400/20',
    
    warning: 'text-amber-400',
    warningBg: 'bg-amber-400/10',
    warningBorder: 'border-amber-400/20',
    
    danger: 'text-rose-400',
    dangerBg: 'bg-rose-400/10',
    dangerBorder: 'border-rose-400/20',
    
    inactive: 'text-zinc-500',
    inactiveBg: 'bg-zinc-800/50',
    inactiveBorder: 'border-zinc-800',
  },
  
  // Brand Colors (mapped to Tailwind brand-xxx)
  brand: {
    primary: 'text-brand-400',
    primaryBg: 'bg-brand-600/20',
    primaryBorder: 'border-brand-500/30',
  },
  
  // Backgrounds
  background: {
    app: 'bg-zinc-950',
    card: 'bg-zinc-900/50',
    glass: 'bg-white/[0.02]',
  },
  
  // Text
  text: {
    primary: 'text-white',
    secondary: 'text-white/70',
    tertiary: 'text-white/50',
    muted: 'text-white/30',
  },
  
  // Borders
  border: {
    subtle: 'border-white/5',
    default: 'border-white/10',
    focus: 'border-brand-500/50',
  }
} as const;

import { motion } from 'framer-motion';

interface LoadingSpinnerProps {
  message?: string;
}

export function LoadingSpinner({ message = 'Loading...' }: LoadingSpinnerProps) {
  return (
    <div className="flex flex-col h-[80vh] items-center justify-center space-y-4" role="status" aria-label={message}>
      <div className="flex items-center justify-center space-x-2">
        <motion.div
          className="w-3 h-3 bg-indigo-500 rounded-full"
          animate={{ y: [0, -10, 0] }}
          transition={{ duration: 0.6, repeat: Infinity, ease: 'easeInOut' }}
        />
        <motion.div
          className="w-3 h-3 bg-indigo-500 rounded-full"
          animate={{ y: [0, -10, 0] }}
          transition={{ duration: 0.6, repeat: Infinity, ease: 'easeInOut', delay: 0.1 }}
        />
        <motion.div
          className="w-3 h-3 bg-indigo-500 rounded-full"
          animate={{ y: [0, -10, 0] }}
          transition={{ duration: 0.6, repeat: Infinity, ease: 'easeInOut', delay: 0.2 }}
        />
      </div>
      <p className="text-zinc-400 font-medium animate-pulse">{message}</p>
    </div>
  );
}

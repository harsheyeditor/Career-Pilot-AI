import { motion } from 'framer-motion';
import { PredictResponse } from '../../services/intelligenceApi';

interface JobMatchCardProps {
  data: PredictResponse;
}

export function JobMatchCard({ data }: JobMatchCardProps) {
  return (
    <motion.div 
      initial={{ opacity: 0, y: 10 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ delay: 0.1 }}
      className="bg-zinc-900 border border-zinc-800 rounded-xl p-6 shadow-xl relative overflow-hidden"
    >
      <div className="absolute top-0 right-0 w-32 h-32 bg-indigo-500/10 blur-3xl -mr-10 -mt-10 rounded-full" />
      
      <div className="flex items-center space-x-3 mb-4">
        <div className="p-2 bg-indigo-500/20 rounded-lg">
          <svg className="w-5 h-5 text-indigo-400" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M21 13.255A23.931 23.931 0 0112 15c-3.183 0-6.22-.62-9-1.745M16 6V4a2 2 0 00-2-2h-4a2 2 0 00-2 2v2m4 6h.01M5 20h14a2 2 0 002-2V8a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z" />
          </svg>
        </div>
        <h2 className="text-lg font-semibold text-zinc-100">Predicted Job Match</h2>
      </div>

      <div className="mb-4">
        <div className="text-2xl font-bold text-white tracking-tight leading-tight">
          {data.prediction}
        </div>
        <div className="text-sm text-indigo-400 mt-1 flex items-center">
          <span>Match Confidence: {(data.confidence * 100).toFixed(0)}%</span>
        </div>
      </div>

      <div className="bg-zinc-950/50 p-4 rounded-lg border border-zinc-800/50 text-sm text-zinc-300">
        <span className="text-zinc-500 font-medium text-xs uppercase tracking-wider block mb-1">AI Rationale</span>
        {data.explanation}
      </div>
    </motion.div>
  );
}

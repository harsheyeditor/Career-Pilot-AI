import { motion } from 'framer-motion';
import { PredictResponse } from '../../services/intelligenceApi';

interface SalaryPredictionCardProps {
  data: PredictResponse;
}

export function SalaryPredictionCard({ data }: SalaryPredictionCardProps) {
  return (
    <motion.div 
      initial={{ opacity: 0, y: 10 }}
      animate={{ opacity: 1, y: 0 }}
      className="bg-zinc-900 border border-zinc-800 rounded-xl p-6 shadow-xl relative overflow-hidden"
    >
      <div className="absolute top-0 right-0 w-32 h-32 bg-green-500/10 blur-3xl -mr-10 -mt-10 rounded-full" />
      
      <div className="flex items-center space-x-3 mb-4">
        <div className="p-2 bg-green-500/20 rounded-lg">
          <svg className="w-5 h-5 text-green-400" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 8c-1.657 0-3 .895-3 2s1.343 2 3 2 3 .895 3 2-1.343 2-3 2m0-8c1.11 0 2.08.402 2.599 1M12 8V7m0 1v8m0 0v1m0-1c-1.11 0-2.08-.402-2.599-1M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
          </svg>
        </div>
        <h2 className="text-lg font-semibold text-zinc-100">Salary Prediction</h2>
      </div>

      <div className="mb-4">
        <div className="text-3xl font-bold text-white tracking-tight">
          ₹{data.prediction} <span className="text-lg font-normal text-zinc-400">LPA</span>
        </div>
        <div className="text-sm text-green-400 mt-1 flex items-center">
          <span>Confidence Score: {(data.confidence * 100).toFixed(0)}%</span>
        </div>
      </div>

      <div className="bg-zinc-950/50 p-4 rounded-lg border border-zinc-800/50 text-sm text-zinc-300">
        <span className="text-zinc-500 font-medium text-xs uppercase tracking-wider block mb-1">AI Rationale</span>
        {data.explanation}
      </div>
    </motion.div>
  );
}

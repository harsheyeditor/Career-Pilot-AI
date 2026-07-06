import { motion } from 'framer-motion';
import { AnalyzeResponse } from '../../services/intelligenceApi';

interface ReadinessScoreCardProps {
  data: AnalyzeResponse;
}

export function ReadinessScoreCard({ data }: ReadinessScoreCardProps) {
  const score = data.readiness.readiness_score;
  const isReady = score >= 80;
  const color = isReady ? 'text-green-400 bg-green-500/20' : score >= 50 ? 'text-yellow-400 bg-yellow-500/20' : 'text-red-400 bg-red-500/20';
  const barColor = isReady ? 'bg-green-500' : score >= 50 ? 'bg-yellow-500' : 'bg-red-500';

  return (
    <motion.div 
      initial={{ opacity: 0, y: 10 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ delay: 0.2 }}
      className="bg-zinc-900 border border-zinc-800 rounded-xl p-6 shadow-xl col-span-1 lg:col-span-2 relative overflow-hidden"
    >
      <div className="absolute top-0 right-0 w-48 h-48 bg-blue-500/5 blur-3xl -mr-20 -mt-20 rounded-full" />
      
      <div className="flex items-center space-x-3 mb-6">
        <div className={`p-2 rounded-lg ${color}`}>
          <svg className="w-5 h-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
          </svg>
        </div>
        <h2 className="text-lg font-semibold text-zinc-100">Career Readiness</h2>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
        <div>
          <div className="flex justify-between items-end mb-2">
            <span className="text-4xl font-bold text-white tracking-tight">{score}</span>
            <span className="text-zinc-400 text-sm mb-1">/ 100</span>
          </div>
          <div className="w-full bg-zinc-800 rounded-full h-2.5 mb-2">
            <div className={`h-2.5 rounded-full ${barColor} transition-all duration-1000 ease-out`} style={{ width: `${score}%` }}></div>
          </div>
          <p className="text-sm text-zinc-300 mb-4">{data.readiness.readiness_level}</p>

          <div className="bg-zinc-950/50 p-4 rounded-lg border border-zinc-800/50 text-sm text-zinc-300">
            {data.explanation}
          </div>
        </div>

        <div className="space-y-4">
          <div>
            <span className="text-zinc-500 font-medium text-xs uppercase tracking-wider block mb-2">Top Strengths</span>
            <div className="flex flex-wrap gap-2">
              {data.readiness.strengths.length > 0 ? (
                data.readiness.strengths.map((s, i) => (
                  <span key={i} className="px-2.5 py-1 bg-green-500/10 border border-green-500/20 text-green-400 text-xs rounded-md">
                    {s.replace('_', ' ')}
                  </span>
                ))
              ) : (
                <span className="text-zinc-500 text-sm">No major strengths yet.</span>
              )}
            </div>
          </div>
          
          <div>
            <span className="text-zinc-500 font-medium text-xs uppercase tracking-wider block mb-2">Critical Gaps</span>
            <div className="flex flex-wrap gap-2">
              {data.skill_gap.missing_required.length > 0 ? (
                data.skill_gap.missing_required.slice(0, 5).map((s, i) => (
                  <span key={i} className="px-2.5 py-1 bg-red-500/10 border border-red-500/20 text-red-400 text-xs rounded-md">
                    {s}
                  </span>
                ))
              ) : (
                <span className="text-green-400 text-sm">No required skills missing!</span>
              )}
            </div>
          </div>
        </div>
      </div>
    </motion.div>
  );
}

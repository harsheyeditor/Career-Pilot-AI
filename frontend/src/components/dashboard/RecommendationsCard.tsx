import { motion } from 'framer-motion';
import { RecommendationResponse } from '../../services/intelligenceApi';

interface RecommendationsCardProps {
  data: RecommendationResponse;
}

export function RecommendationsCard({ data }: RecommendationsCardProps) {
  if (!data.recommendations || data.recommendations.length === 0) {
    return (
      <div className="bg-zinc-900 border border-zinc-800 rounded-xl p-6 shadow-xl flex items-center justify-center min-h-[200px]">
        <p className="text-zinc-500">You are fully prepared! No recommendations at this time.</p>
      </div>
    );
  }

  return (
    <motion.div 
      initial={{ opacity: 0, y: 10 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ delay: 0.3 }}
      className="bg-zinc-900 border border-zinc-800 rounded-xl p-6 shadow-xl h-full flex flex-col"
    >
      <div className="flex items-center space-x-3 mb-6">
        <div className="p-2 bg-yellow-500/20 rounded-lg">
          <svg className="w-5 h-5 text-yellow-400" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 10V3L4 14h7v7l9-11h-7z" />
          </svg>
        </div>
        <h2 className="text-lg font-semibold text-zinc-100">Top Recommendations (ROI)</h2>
      </div>

      <div className="space-y-4 overflow-y-auto flex-1 pr-2 pb-2 custom-scrollbar">
        {data.recommendations.map((rec, i) => (
          <div key={i} className="bg-zinc-950/50 p-4 rounded-lg border border-zinc-800/50">
            <div className="flex justify-between items-start mb-2">
              <h3 className="text-zinc-200 font-medium">{rec.title}</h3>
              <span className={`px-2 py-0.5 text-xs rounded font-medium ${
                rec.priority === 'High' ? 'bg-red-500/10 text-red-400 border border-red-500/20' : 'bg-blue-500/10 text-blue-400 border border-blue-500/20'
              }`}>
                {rec.priority} Priority
              </span>
            </div>
            <div className="flex items-center gap-4 text-xs text-zinc-400 mb-3">
              <span className="flex items-center gap-1">
                <svg className="w-3.5 h-3.5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
                </svg>
                ~{rec.estimated_hours} hrs
              </span>
              <span className="flex items-center gap-1 text-green-400">
                <svg className="w-3.5 h-3.5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 7h8m0 0v8m0-8l-8 8-4-4-6 6" />
                </svg>
                {rec.roi_score} ROI Score
              </span>
            </div>
            <p className="text-xs text-zinc-500 leading-relaxed">
              {rec.rationale}
            </p>
          </div>
        ))}
      </div>
    </motion.div>
  );
}

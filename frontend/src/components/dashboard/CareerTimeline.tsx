import { motion } from 'framer-motion';
import { RoadmapResponse } from '../../services/intelligenceApi';
import React from 'react';

interface Props {
  currentScore: number;
  roadmap: RoadmapResponse;
}

export const CareerTimeline = React.memo(({ currentScore, roadmap }: Props) => {
  // Estimate future score: roughly add a bit for each week of roadmap up to 95.
  const estimatedFutureScore = Math.min(95, currentScore + (roadmap.total_weeks * 5));

  return (
    <motion.div 
      initial={{ opacity: 0, y: 10 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ delay: 0.4 }}
      className="bg-zinc-900 border border-zinc-800 rounded-xl p-6 shadow-xl col-span-1 lg:col-span-2 relative overflow-hidden"
    >
      <div className="absolute bottom-0 left-0 w-64 h-64 bg-indigo-500/5 blur-3xl -ml-20 -mb-20 rounded-full" />
      
      <div className="flex items-center space-x-3 mb-6">
        <div className="p-2 bg-indigo-500/20 rounded-lg">
          <svg className="w-5 h-5 text-indigo-400" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 7h8m0 0v8m0-8l-8 8-4-4-6 6" />
          </svg>
        </div>
        <h2 className="text-lg font-semibold text-zinc-100">Your Career Timeline</h2>
      </div>

      <div className="relative border-l border-zinc-800 ml-4 pb-4">
        
        {/* Current State */}
        <div className="mb-8 ml-6 relative">
          <div className="absolute -left-[33px] top-1.5 w-4 h-4 rounded-full bg-zinc-800 border-2 border-zinc-600"></div>
          <h3 className="text-sm font-semibold text-zinc-300">Today</h3>
          <p className="text-xs text-zinc-500 mt-1">Current Readiness: <span className="text-indigo-400 font-bold">{currentScore}%</span></p>
        </div>

        {/* Roadmap Milestones */}
        {roadmap.roadmap.map((weekData, idx) => (
          <div key={idx} className="mb-8 ml-6 relative">
            <div className="absolute -left-[31px] top-2 w-3 h-3 rounded-full bg-indigo-500"></div>
            <h3 className="text-sm font-semibold text-zinc-200">Week {weekData.week}</h3>
            <div className="mt-2 space-y-2">
              {weekData.skills.map((skill, sIdx) => (
                <div key={sIdx} className="bg-zinc-950/60 border border-zinc-800/80 rounded-md p-3">
                  <div className="flex items-center gap-2">
                    <svg className="w-4 h-4 text-green-400" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 6v6m0 0v6m0-6h6m-6 0H6" />
                    </svg>
                    <span className="text-sm text-zinc-300 font-medium">Learn {skill}</span>
                  </div>
                </div>
              ))}
            </div>
          </div>
        ))}

        {/* Future State */}
        <div className="ml-6 relative mt-4">
          <div className="absolute -left-[34px] top-0 w-5 h-5 rounded-full bg-green-500/20 border-2 border-green-500 flex items-center justify-center">
            <div className="w-2 h-2 rounded-full bg-green-400"></div>
          </div>
          <h3 className="text-sm font-semibold text-green-400">Target Reached</h3>
          <p className="text-xs text-zinc-400 mt-1">Estimated Readiness: <span className="text-green-400 font-bold">{estimatedFutureScore}%</span></p>
        </div>

      </div>
    </motion.div>
  );
});

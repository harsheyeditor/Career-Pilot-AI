import React, { useState } from 'react';
import { motion } from 'framer-motion';
import { intelligenceApi } from '../../services/intelligenceApi';


interface SimulatorProps {
  profileId: number;
  missingSkills: string[];
}

export const CareerSimulatorCard: React.FC<SimulatorProps> = ({ profileId, missingSkills }) => {
  const [selectedSkill, setSelectedSkill] = useState('');
  const [simResult, setSimResult] = useState<any>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleSimulate = async () => {
    if (!selectedSkill) return;
    setLoading(true);
    setError('');
    try {
      const res = await intelligenceApi.simulateSkill(profileId, selectedSkill);
      setSimResult(res);
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Simulation failed.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <article 
      className="bg-zinc-900 border border-zinc-800 p-6 flex flex-col shadow-xl"
    >
      <div className="flex justify-between items-start mb-4">
        <div>
          <h2 className="text-xl font-bold text-white tracking-tight">What-If Simulator</h2>
          <p className="text-sm text-zinc-400 mt-1">See the impact of learning a new skill.</p>
        </div>
        <span className="text-2xl opacity-80" aria-hidden="true">🔮</span>
      </div>

      <div className="flex gap-2 mb-4">
        <select 
          className="flex-1 bg-zinc-950 border border-zinc-800 rounded-md p-2 text-white outline-none focus:border-indigo-500"
          value={selectedSkill}
          onChange={(e) => setSelectedSkill(e.target.value)}
        >
          <option value="">Select a missing skill...</option>
          {missingSkills.map(skill => (
            <option key={skill} value={skill}>{skill}</option>
          ))}
        </select>
        <button 
          onClick={handleSimulate}
          disabled={loading || !selectedSkill}
          className="bg-indigo-600 hover:bg-indigo-700 disabled:opacity-50 text-white px-4 py-2 rounded-md font-medium transition-colors"
        >
          {loading ? '...' : 'Simulate'}
        </button>
      </div>

      {error && <div className="text-red-400 text-sm mb-4">{error}</div>}

      {simResult && (
        <motion.div 
          initial={{ opacity: 0, y: 10 }} 
          animate={{ opacity: 1, y: 0 }}
          className="bg-zinc-950 p-4 rounded-lg border border-zinc-800 mt-auto"
        >
          <div className="flex justify-between items-center mb-2">
            <span className="text-sm text-zinc-400">Projected Readiness</span>
            <div className="flex items-center gap-2">
              <span className="text-sm text-zinc-500 line-through">{simResult.before.readiness}%</span>
              <span className="text-lg font-bold text-green-400">{simResult.after.readiness}%</span>
            </div>
          </div>
          <div className="flex justify-between items-center mb-4">
            <span className="text-sm text-zinc-400">Projected Salary</span>
            <div className="flex items-center gap-2">
              <span className="text-sm text-zinc-500 line-through">₹{simResult.before.salary_lpa}L</span>
              <span className="text-lg font-bold text-indigo-400">₹{simResult.after.salary_lpa}L</span>
            </div>
          </div>
          
          <div className="bg-indigo-500/10 border border-indigo-500/20 p-3 rounded text-sm text-indigo-300">
            <strong>Impact:</strong> {simResult.impact.career_impact}. Adding {simResult.after.skill_added} increases your salary potential by {simResult.impact.salary_increase}.
          </div>
        </motion.div>
      )}
    </article>
  );
};

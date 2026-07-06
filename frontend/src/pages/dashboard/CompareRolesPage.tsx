import { useState } from 'react';
import { api } from '../../services/api';
import { BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer, Cell } from 'recharts';
import { LoadingSpinner } from '../../components/ui/LoadingSpinner';

const ROLES = [
  { id: 'python_developer', title: 'Python Developer' },
  { id: 'data_scientist', title: 'Data Scientist' },
  { id: 'ml_engineer', title: 'Machine Learning Engineer' },
  { id: 'ai_engineer', title: 'AI Engineer' },
  { id: 'data_analyst', title: 'Data Analyst' },
  { id: 'business_analyst', title: 'Business Analyst' },
];

export default function CompareRolesPage() {
  const [roleA, setRoleA] = useState('python_developer');
  const [roleB, setRoleB] = useState('data_scientist');
  const [comparison, setComparison] = useState<any>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleCompare = async () => {
    if (roleA === roleB) {
      setError("Please select two different roles to compare.");
      return;
    }
    setError('');
    setLoading(true);
    try {
      const res = await api.get(`/intelligence/compare?role_a=${roleA}&role_b=${roleB}`);
      setComparison(res.data);
    } catch (err: any) {
      setError(err.response?.data?.detail || "Failed to compare roles.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <main className="max-w-5xl mx-auto space-y-6 pb-12" aria-label="Compare Career Paths">
      <header>
        <h1 className="text-3xl font-bold text-white mb-2">Compare Career Paths</h1>
        <p className="text-zinc-400 mb-8">Analyze the differences in salary, overlap in skills, and transition difficulty between any two roles.</p>
      </header>

      <section className="flex flex-col md:flex-row gap-4 items-end bg-zinc-900 p-6 rounded-xl border border-zinc-800 shadow-lg" aria-label="Role Selection">
        <div className="flex-1">
          <label className="block text-sm font-medium text-zinc-300 mb-2">Current / Source Role</label>
          <select 
            value={roleA} 
            onChange={(e) => setRoleA(e.target.value)}
            className="w-full bg-zinc-950 border border-zinc-800 rounded-md p-3 text-white focus:ring-2 focus:ring-indigo-500 outline-none"
          >
            {ROLES.map(r => <option key={r.id} value={r.id}>{r.title}</option>)}
          </select>
        </div>
        
        <div className="text-zinc-500 font-bold px-4 py-3">VS</div>

        <div className="flex-1">
          <label className="block text-sm font-medium text-zinc-300 mb-2">Target / Destination Role</label>
          <select 
            value={roleB} 
            onChange={(e) => setRoleB(e.target.value)}
            className="w-full bg-zinc-950 border border-zinc-800 rounded-md p-3 text-white focus:ring-2 focus:ring-indigo-500 outline-none"
          >
            {ROLES.map(r => <option key={r.id} value={r.id}>{r.title}</option>)}
          </select>
        </div>

        <button 
          onClick={handleCompare}
          disabled={loading || roleA === roleB}
          className="bg-indigo-600 hover:bg-indigo-700 text-white font-medium py-3 px-8 rounded-md transition-colors disabled:opacity-50 disabled:cursor-not-allowed h-[50px]"
          aria-label="Compare Roles"
        >
          {loading ? 'Analyzing...' : 'Compare'}
        </button>
      </section>

      {error && <div className="text-red-400 bg-red-400/10 p-4 rounded-lg border border-red-400/20" role="alert">{error}</div>}

      {loading ? (
        <div className="mt-8">
          <LoadingSpinner message="Analyzing roles and calculating skill overlaps..." />
        </div>
      ) : comparison ? (
        <section className="grid grid-cols-1 md:grid-cols-2 gap-6 mt-8" aria-label="Comparison Results">
          
          {/* Salary Comparison */}
          <article className="bg-zinc-900 p-6 rounded-xl border border-zinc-800 shadow-xl col-span-1 md:col-span-2">
            <h2 className="text-xl font-semibold text-white mb-6">Salary & Difficulty</h2>
            <div className="h-64">
              <ResponsiveContainer width="100%" height="100%">
                <BarChart data={[
                  { name: comparison.role_a.title, salary: comparison.role_a.salary_median },
                  { name: comparison.role_b.title, salary: comparison.role_b.salary_median }
                ]}>
                  <XAxis dataKey="name" stroke="#a1a1aa" />
                  <YAxis stroke="#a1a1aa" tickFormatter={(value) => `₹${value}L`} />
                  <Tooltip 
                    contentStyle={{ backgroundColor: '#18181b', borderColor: '#27272a', color: '#fff' }}
                    formatter={(value) => [`₹${value} LPA`, 'Median Salary']}
                  />
                  <Bar dataKey="salary" radius={[4, 4, 0, 0]}>
                    <Cell fill="#4f46e5" />
                    <Cell fill="#10b981" />
                  </Bar>
                </BarChart>
              </ResponsiveContainer>
            </div>
            <div className="flex justify-between items-center mt-6 p-4 bg-zinc-950 rounded-lg">
              <div className="text-center flex-1">
                <p className="text-zinc-400 text-sm">{comparison.role_a.title} Difficulty</p>
                <p className="text-lg font-bold text-indigo-400">{comparison.role_a.difficulty}</p>
              </div>
              <div className="text-center flex-1 border-l border-zinc-800">
                <p className="text-zinc-400 text-sm">Salary Difference</p>
                <p className="text-xl font-bold text-white">₹{comparison.comparison.salary_difference} LPA</p>
                <p className="text-xs text-green-400">({comparison.comparison.higher_salary} pays more)</p>
              </div>
              <div className="text-center flex-1 border-l border-zinc-800">
                <p className="text-zinc-400 text-sm">{comparison.role_b.title} Difficulty</p>
                <p className="text-lg font-bold text-green-400">{comparison.role_b.difficulty}</p>
              </div>
            </div>
          </article>

          {/* Skill Overlap */}
          <article className="bg-zinc-900 p-6 rounded-xl border border-zinc-800 shadow-xl">
            <div className="flex justify-between items-center mb-4">
              <h2 className="text-xl font-semibold text-white">Skill Overlap</h2>
              <span className="bg-indigo-500/20 text-indigo-400 px-3 py-1 rounded-full text-sm font-medium">
                {comparison.comparison.overlap_percentage}% Match
              </span>
            </div>
            <p className="text-sm text-zinc-400 mb-4">Skills required by BOTH roles. You won't need to relearn these.</p>
            <div className="flex flex-wrap gap-2">
              {comparison.comparison.skill_overlap.map((s: string) => (
                <span key={s} className="px-3 py-1 bg-zinc-800 border border-zinc-700 text-zinc-300 text-sm rounded-md">
                  {s}
                </span>
              ))}
              {comparison.comparison.skill_overlap.length === 0 && <span className="text-zinc-500 italic">No direct overlap</span>}
            </div>
          </article>

          {/* Missing Skills Transition */}
          <article className="bg-zinc-900 p-6 rounded-xl border border-zinc-800 shadow-xl">
            <h2 className="text-xl font-semibold text-white mb-2">Transition Gap</h2>
            <p className="text-sm text-zinc-400 mb-4">New skills required to transition from <strong>{comparison.role_a.title}</strong> to <strong>{comparison.role_b.title}</strong>.</p>
            <div className="flex flex-wrap gap-2">
              {comparison.comparison.to_transition_a_to_b.map((s: string) => (
                <span key={s} className="px-3 py-1 bg-red-500/10 border border-red-500/20 text-red-400 text-sm rounded-md">
                  {s}
                </span>
              ))}
              {comparison.comparison.to_transition_a_to_b.length === 0 && <span className="text-green-400 font-medium">You already have all required skills!</span>}
            </div>
          </article>

        </section>
      ) : null}
    </main>
  );
}

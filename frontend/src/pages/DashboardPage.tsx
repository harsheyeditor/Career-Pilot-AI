import { useEffect, useState } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { Link } from 'react-router-dom';
import { 
  BarChart3, 
  Target, 
  BookOpen, 
  Zap, 
  TrendingUp, 
  CheckCircle2, 
  AlertTriangle 
} from 'lucide-react';

import { useAuthStore } from '@/store/authStore';
import { intelligenceApi } from '@/services/intelligenceApi';
import { useStateMachine } from '@/hooks/useStateMachine';
import { Skeleton, SkeletonCard } from '@/components/ui/Skeleton';
import { EmptyState } from '@/components/ui/EmptyState';
import { CareerDNARadar } from '@/components/dashboard/CareerDNARadar';
import { RecommendationCard } from '@/components/dashboard/RecommendationCard';
import { icons } from '@/design';

export function DashboardPage() {
  const { user } = useAuthStore();
  const { startLoading, setSuccess, setFailure, isLoading, isSuccess, isError, error } = useStateMachine({
    initialState: 'loading'
  });

  const [report, setReport] = useState<any>(null);
  const [showDetails, setShowDetails] = useState(false);

  useEffect(() => {
    async function fetchDashboardData() {
      if (!user?.id) return;
      
      startLoading();
      try {
        const data = await intelligenceApi.generateReport(user.id);
        setReport(data);
        setSuccess();
      } catch (err: any) {
        // If 404 or profile not ready, we can consider it an empty state rather than a crash error
        if (err.response?.status === 404 || err.response?.status === 400) {
          // Let's set it to success but report is null, so empty state shows
          setReport(null);
          setSuccess();
        } else {
          setFailure(err.response?.data?.message || 'Failed to load career intelligence.');
        }
      }
    }

    fetchDashboardData();
  }, [user?.id, startLoading, setSuccess, setFailure]);

  // Loading State
  if (isLoading) {
    return (
      <div className="space-y-8">
        <div className="space-y-2">
          <Skeleton className="h-8 w-64" />
          <Skeleton className="h-4 w-96" />
        </div>
        <div className="grid gap-6 md:grid-cols-3">
          <SkeletonCard />
          <SkeletonCard />
          <SkeletonCard />
        </div>
        <div className="grid gap-6 md:grid-cols-2 h-[400px]">
          <Skeleton className="h-full w-full rounded-2xl" />
          <Skeleton className="h-full w-full rounded-2xl" />
        </div>
      </div>
    );
  }

  // Error State
  if (isError) {
    return (
      <EmptyState
        icon={icons.error}
        title="Unable to Load Dashboard"
        description={error || "An unexpected error occurred while fetching your career intelligence."}
        actionLabel="Try Again"
        onAction={() => window.location.reload()}
      />
    );
  }

  // Empty State (No profile or report generated)
  if (isSuccess && (!report || report.readiness === undefined)) {
    return (
      <EmptyState
        icon={icons.target}
        title="Welcome to CareerPilot AI"
        description="Your dashboard is currently empty. Complete your profile to run your first Career Intelligence analysis and unlock personalized recommendations."
        actionLabel="Complete Profile"
        onAction={() => window.location.href = '/profile'}
      />
    );
  }

  // Success State - Storyboard Layout
  const { predictions, readiness, skill_gap, recommendations } = report;
  const salary = predictions?.salary;
  const jobs = predictions?.job_matches;

  return (
    <div className="space-y-12 pb-12">
      {/* 1. Welcome & Narrative Header */}
      <motion.div
        initial={{ opacity: 0, y: 10 }}
        animate={{ opacity: 1, y: 0 }}
        className="space-y-2"
      >
        <h1 className="text-3xl font-bold tracking-tight text-white">
          Welcome back, {user?.full_name?.split(' ')[0] || 'Explorer'}
        </h1>
        <p className="text-white/60">
          Here is your AI-powered career trajectory based on your latest profile update.
        </p>
      </motion.div>

      {/* 2. Quick Summary (Where you are) */}
      <div className="grid gap-6 md:grid-cols-3">
        {/* Readiness Card */}
        <motion.div 
          initial={{ opacity: 0, y: 15 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: 0.1 }}
          className="glass rounded-2xl p-6 relative overflow-hidden"
        >
          <div className="absolute top-0 right-0 p-4 opacity-10">
            <Target className="w-24 h-24" />
          </div>
          <p className="text-xs font-semibold uppercase tracking-widest text-white/40 mb-4">Career Readiness</p>
          <div className="flex items-end gap-2">
            <span className="text-4xl font-bold text-white">{readiness?.readiness_score || 0}%</span>
            <span className="text-sm font-medium text-emerald-400 mb-1">{readiness?.readiness_level}</span>
          </div>
          <p className="mt-4 text-sm text-white/60 line-clamp-2">{report.readiness_explanation}</p>
        </motion.div>

        {/* Salary Card */}
        <motion.div 
          initial={{ opacity: 0, y: 15 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: 0.2 }}
          className="glass rounded-2xl p-6 relative overflow-hidden group"
        >
          <div className="absolute top-0 right-0 p-4 opacity-10">
            <TrendingUp className="w-24 h-24" />
          </div>
          <p className="text-xs font-semibold uppercase tracking-widest text-white/40 mb-4">Predicted Salary</p>
          <div className="flex items-end gap-2">
            <span className="text-4xl font-bold text-white">₹{salary?.predicted_salary_lpa}</span>
            <span className="text-sm font-medium text-white/40 mb-1">LPA</span>
          </div>
          
          <div className="mt-4 flex items-center justify-between">
            <div className="flex items-center gap-1.5 text-xs font-medium text-brand-400 bg-brand-400/10 px-2 py-1 rounded-md">
              <Zap className="w-3 h-3" />
              <span>{salary?.confidence || 85}% Confidence</span>
            </div>
          </div>
          
          {/* Top Factors - Revealed on Hover */}
          <div className="absolute inset-0 bg-zinc-900 p-6 flex flex-col justify-center translate-y-full group-hover:translate-y-0 transition-transform duration-300">
            <p className="text-xs font-semibold uppercase tracking-widest text-white/40 mb-3">Top Salary Drivers</p>
            <ul className="space-y-2">
              {salary?.top_features?.slice(0, 3).map((f: string, i: number) => (
                <li key={i} className="flex items-center gap-2 text-sm text-emerald-400">
                  <CheckCircle2 className="w-4 h-4" />
                  <span>{f.replace(/_/g, ' ')}</span>
                </li>
              ))}
            </ul>
          </div>
        </motion.div>

        {/* Job Match Card */}
        <motion.div 
          initial={{ opacity: 0, y: 15 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: 0.3 }}
          className="glass rounded-2xl p-6 relative overflow-hidden"
        >
          <div className="absolute top-0 right-0 p-4 opacity-10">
            <BookOpen className="w-24 h-24" />
          </div>
          <p className="text-xs font-semibold uppercase tracking-widest text-white/40 mb-4">Top Match</p>
          <div className="flex flex-col gap-1">
            <span className="text-2xl font-bold text-white truncate">{jobs?.top_matches?.[0]?.role?.replace(/_/g, ' ') || 'Unknown'}</span>
            <span className="text-sm font-medium text-blue-400">
              {(jobs?.top_matches?.[0]?.probability * 100).toFixed(0)}% Match
            </span>
          </div>
          <p className="mt-4 text-sm text-white/60 line-clamp-2">{jobs?.reasons}</p>
        </motion.div>
      </div>

      {/* 3. Career DNA (Signature Viz) & Skill Gaps */}
      <div className="grid gap-8 lg:grid-cols-5">
        <div className="lg:col-span-2 h-[420px]">
          {report.dna && <CareerDNARadar dna={report.dna} />}
        </div>
        
        <div className="lg:col-span-3 flex flex-col justify-center space-y-6">
          <motion.div initial={{ opacity: 0, x: 20 }} animate={{ opacity: 1, x: 0 }} transition={{ delay: 0.4 }}>
            <h3 className="text-xl font-bold text-white mb-2">Skill Gap Analysis</h3>
            <p className="text-white/60 text-sm mb-6">
              You are currently missing {skill_gap?.missing_required?.length || 0} required skills for your top matched role.
            </p>
            
            <div className="space-y-4">
              {skill_gap?.missing_required?.slice(0, 3).map((skill: string, i: number) => (
                <div key={i} className="flex items-center gap-4 bg-rose-500/5 border border-rose-500/10 rounded-xl p-4">
                  <div className="bg-rose-500/20 text-rose-400 p-2 rounded-lg">
                    <AlertTriangle className="w-5 h-5" />
                  </div>
                  <div>
                    <p className="font-semibold text-rose-200">{skill}</p>
                    <p className="text-xs text-rose-400/70">Required for {readiness?.role_title?.replace(/_/g, ' ')}</p>
                  </div>
                </div>
              ))}
            </div>

            {!showDetails && (
              <button 
                onClick={() => setShowDetails(true)}
                className="mt-6 text-sm font-medium text-brand-400 hover:text-brand-300 flex items-center gap-2"
              >
                <span>View Full Analysis & Recommendations</span>
                <icons.arrowRight className="w-4 h-4" />
              </button>
            )}
          </motion.div>
        </div>
      </div>

      {/* 4. Actionable Insights (Progressive Disclosure) */}
      <AnimatePresence>
        {showDetails && (
          <motion.div
            initial={{ opacity: 0, height: 0 }}
            animate={{ opacity: 1, height: 'auto' }}
            exit={{ opacity: 0, height: 0 }}
            className="space-y-12 overflow-hidden"
          >
            <div className="h-px w-full bg-white/5" />
            
            {/* Recommendations */}
            <div className="space-y-6">
              <div>
                <h3 className="text-2xl font-bold text-white">Recommended Actions</h3>
                <p className="text-white/50 text-sm mt-1">High-ROI steps to bridge your skill gaps and increase your salary potential.</p>
              </div>
              <div className="grid gap-6 md:grid-cols-2 lg:grid-cols-3">
                {recommendations?.map((rec: any, i: number) => (
                  <RecommendationCard
                    key={i}
                    title={rec.title}
                    type={rec.type}
                    priority={rec.priority}
                    roiScore={rec.roi_score}
                    estimatedHours={rec.estimated_hours}
                    rationale={rec.rationale}
                    delay={i * 0.1}
                  />
                ))}
              </div>
            </div>

            {/* Reports CTA */}
            <div className="rounded-2xl border border-brand-500/20 bg-brand-500/5 p-8 text-center flex flex-col items-center">
              <div className="bg-brand-500/20 p-3 rounded-full mb-4">
                <BarChart3 className="w-8 h-8 text-brand-400" />
              </div>
              <h3 className="text-xl font-bold text-white mb-2">Export Career Intelligence Report</h3>
              <p className="text-white/60 text-sm max-w-md mx-auto mb-6">
                Generate a comprehensive, shareable PDF report containing your Career DNA, salary predictions, and customized learning roadmap.
              </p>
              <Link 
                to="/reports" 
                className="bg-brand-500 text-white px-6 py-3 rounded-xl font-medium hover:bg-brand-400 transition-colors shadow-glow"
              >
                View Reports
              </Link>
            </div>
          </motion.div>
        )}
      </AnimatePresence>

    </div>
  );
}

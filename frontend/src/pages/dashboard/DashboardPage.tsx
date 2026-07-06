import { useEffect, useState } from 'react';
import { profileApi } from '../../services/profileApi';
import { intelligenceApi, PredictResponse, AnalyzeResponse, RecommendationResponse, RoadmapResponse } from '../../services/intelligenceApi';
import { FullProfile } from '../../types';
import { Link } from 'react-router-dom';
import { motion } from 'framer-motion';

import { CareerDNARadar } from '../../components/dashboard/CareerDNARadar';
import { SalaryPredictionCard } from '../../components/dashboard/SalaryPredictionCard';
import { JobMatchCard } from '../../components/dashboard/JobMatchCard';
import { ReadinessScoreCard } from '../../components/dashboard/ReadinessScoreCard';
import { RecommendationsCard } from '../../components/dashboard/RecommendationsCard';
import { CareerTimeline } from '../../components/dashboard/CareerTimeline';
import { CareerSimulatorCard } from '../../components/dashboard/CareerSimulatorCard';
import { LoadingSpinner } from '../../components/ui/LoadingSpinner';

export default function DashboardPage() {
  const [profile, setProfile] = useState<FullProfile | null>(null);
  
  // Intelligence State
  const [salaryPred, setSalaryPred] = useState<PredictResponse | null>(null);
  const [jobPred, setJobPred] = useState<PredictResponse | null>(null);
  const [analyzeData, setAnalyzeData] = useState<AnalyzeResponse | null>(null);
  const [recsData, setRecsData] = useState<RecommendationResponse | null>(null);
  const [roadmapData, setRoadmapData] = useState<RoadmapResponse | null>(null);
  
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const fetchDashboardData = async () => {
      try {
        const prof = await profileApi.getProfile();
        setProfile(prof);

        if (prof && prof.career_goal && prof.career_dna_json) {
          const dna = JSON.parse(prof.career_dna_json);
          
          // 1. Fetch Predictions
          const [sal, job] = await Promise.all([
            intelligenceApi.predictSalary(prof),
            intelligenceApi.predictJobs(prof)
          ]);
          setSalaryPred(sal);
          setJobPred(job);

          // 2. Fetch Readiness & Skill Gap
          const analysis = await intelligenceApi.analyzeProfile(
            prof, dna, prof.career_goal.dream_role ?? '', prof.skills.map(s => s.skill_name)
          );
          setAnalyzeData(analysis);

          // 3. Fetch Recommendations based on gaps
          if (analysis.skill_gap) {
            const recs = await intelligenceApi.getRecommendations(
              analysis.skill_gap.missing_required, 
              analysis.skill_gap.missing_preferred
            );
            setRecsData(recs);

            // 4. Fetch Roadmap based on required missing skills
            if (analysis.skill_gap.missing_required.length > 0) {
              const road = await intelligenceApi.getRoadmap(
                analysis.skill_gap.missing_required, 
                prof.career_goal.weekly_learning_hours
              );
              setRoadmapData(road);
            }
          }
        }
      } catch (err: any) {
        console.error('Failed to load dashboard data', err);
        setError(err.message || 'Failed to load dashboard data. Please try again.');
      } finally {
        setLoading(false);
      }
    };
    fetchDashboardData();
  }, []);

  if (loading) {
    return <LoadingSpinner message="Loading your dashboard..." />;
  }

  if (error) {
    return (
      <div className="flex flex-col items-center justify-center h-[80vh] space-y-4" role="alert">
        <div className="text-red-400 bg-red-500/10 border border-red-500/20 rounded-xl p-6 text-center max-w-md">
          <p className="font-semibold text-red-300 mb-2">Failed to Load Dashboard</p>
          <p className="text-sm text-red-400/80">{error}</p>
        </div>
        <button
          onClick={() => window.location.reload()}
          className="bg-indigo-600 hover:bg-indigo-700 text-white px-4 py-2 rounded-md text-sm transition-colors"
        >
          Retry
        </button>
      </div>
    );
  }

  if (!profile) {
    return (
      <div className="flex flex-col items-center justify-center h-[80vh] space-y-4">
        <p className="text-zinc-400">Profile data not available.</p>
        <Link to="/wizard" className="bg-indigo-600 hover:bg-indigo-700 text-white px-4 py-2 rounded-md">
          Complete Profile Wizard
        </Link>
      </div>
    );
  }

  const isProfileComplete = profile.profile_completion_pct === 100;
  const dna = profile.career_dna_json ? JSON.parse(profile.career_dna_json) : null;

  return (
    <main className="space-y-6 pb-12" aria-label="Dashboard Overview">
      <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }}>
        <h1 className="text-3xl font-bold tracking-tight text-zinc-100">
          Welcome back, {profile.full_name?.split(' ')[0] || 'Explorer'}
        </h1>
        <p className="text-zinc-400 mt-2">
          Your Career Stage: <span className="font-semibold text-indigo-400">{profile.career_stage || 'Unknown'}</span>
        </p>
      </motion.div>

      {!isProfileComplete && (
        <section className="bg-indigo-500/10 border border-indigo-500/20 p-4 rounded-lg flex items-center justify-between" aria-label="Profile Completion">
          <div>
            <h3 className="text-indigo-400 font-medium">Your profile is {profile.profile_completion_pct}% complete</h3>
            <p className="text-sm text-zinc-400 mt-1">Complete your profile to get the most accurate career predictions.</p>
          </div>
          <Link to="/wizard" aria-label="Continue setting up your profile" className="bg-indigo-600 hover:bg-indigo-700 text-white text-sm px-4 py-2 rounded-md transition-colors focus:ring-2 focus:ring-indigo-400 focus:outline-none">
            Continue Setup
          </Link>
        </section>
      )}

      {/* Row 1: DNA Radar & ML Predictions */}
      <section className="grid grid-cols-1 md:grid-cols-3 gap-6" aria-label="Key Insights">
        <div className="md:col-span-1">
          {dna ? (
            <CareerDNARadar dna={dna} />
          ) : (
            <div className="bg-zinc-900 border border-zinc-800 rounded-xl p-6 h-full flex items-center justify-center">
              <p className="text-zinc-500 text-sm">Add skills to generate DNA.</p>
            </div>
          )}
        </div>
        
        <div className="md:col-span-2 grid grid-cols-1 sm:grid-cols-2 gap-6">
          {salaryPred ? <SalaryPredictionCard data={salaryPred} /> : <div className="bg-zinc-900/50 border border-zinc-800/50 rounded-xl animate-pulse h-48" aria-hidden="true" />}
          {jobPred ? <JobMatchCard data={jobPred} /> : <div className="bg-zinc-900/50 border border-zinc-800/50 rounded-xl animate-pulse h-48" aria-hidden="true" />}
        </div>
      </section>

      {/* Row 2: Readiness Score & Recommendations & Simulator */}
      <section className="grid grid-cols-1 lg:grid-cols-3 gap-6" aria-label="Readiness and Recommendations">
        {analyzeData ? <ReadinessScoreCard data={analyzeData} /> : <div className="bg-zinc-900/50 border border-zinc-800/50 rounded-xl animate-pulse h-64 lg:col-span-1" aria-hidden="true" />}
        
        <div className="lg:col-span-1">
          {recsData ? <RecommendationsCard data={recsData} /> : <div className="bg-zinc-900/50 border border-zinc-800/50 rounded-xl animate-pulse h-64" aria-hidden="true" />}
        </div>

        <div className="lg:col-span-1">
          {analyzeData && profile ? (
            <CareerSimulatorCard 
              profileId={profile.id} 
              missingSkills={[...analyzeData.skill_gap.missing_required, ...analyzeData.skill_gap.missing_preferred]} 
            />
          ) : (
            <div className="bg-zinc-900/50 border border-zinc-800/50 rounded-xl animate-pulse h-64" aria-hidden="true" />
          )}
        </div>
      </section>

      {/* Row 3: Career Timeline */}
      <section className="grid grid-cols-1 lg:grid-cols-3 gap-6" aria-label="Career Roadmap">
        {analyzeData && roadmapData ? (
          <CareerTimeline currentScore={analyzeData.readiness.readiness_score} roadmap={roadmapData} />
        ) : (
          <div className="bg-zinc-900/50 border border-zinc-800/50 rounded-xl animate-pulse h-64 lg:col-span-2 hidden lg:block" aria-hidden="true" />
        )}
      </section>

    </main>
  );
}

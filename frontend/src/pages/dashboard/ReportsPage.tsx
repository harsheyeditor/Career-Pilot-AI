import { useEffect, useState, useRef } from 'react';
import { useParams } from 'react-router-dom';
import { api } from '../../services/api';
import { useAuthStore } from '../../store/authStore';
import html2pdf from 'html2pdf.js';

import { CareerTimeline } from '../../components/dashboard/CareerTimeline';
import { ReadinessScoreCard } from '../../components/dashboard/ReadinessScoreCard';
import { LoadingSpinner } from '../../components/ui/LoadingSpinner';

export default function ReportsPage() {
  const { id } = useParams();
  const [report, setReport] = useState<any>(null);
  const [loading, setLoading] = useState(true);
  const reportRef = useRef<HTMLDivElement>(null);
  
  // If no ID in URL, default to current user's profile ID if available
  const user = useAuthStore(state => state.user);
  const targetId = id || user?.id;

  useEffect(() => {
    const fetchReport = async () => {
      if (!targetId) {
        setLoading(false);
        return;
      }
      try {
        const res = await api.get(`/intelligence/report/${targetId}`);
        setReport(res.data);
      } catch (err) {
        console.error("Failed to load report", err);
      } finally {
        setLoading(false);
      }
    };
    fetchReport();
  }, [targetId]);

  const handleExportPDF = () => {
    if (!reportRef.current) return;
    
    const element = reportRef.current;
    const opt = {
      margin:       10,
      filename:     `Career_Intelligence_Report_${report.report_id}.pdf`,
      image:        { type: 'jpeg' as const, quality: 0.98 },
      html2canvas:  { scale: 2, useCORS: true },
      jsPDF:        { unit: 'mm', format: 'a4', orientation: 'portrait' as const }
    };

    html2pdf().set(opt).from(element).save();
  };

  if (loading) {
    return <LoadingSpinner message="Generating comprehensive report..." />;
  }

  if (!report) {
    return (
      <div className="flex h-[80vh] items-center justify-center text-zinc-400">
        No report found. Complete your profile and goal first.
      </div>
    );
  }

  return (
    <div className="space-y-6 max-w-4xl mx-auto pb-12">
      <div className="flex justify-end">
        <button 
          onClick={handleExportPDF}
          className="bg-indigo-600 hover:bg-indigo-700 text-white px-4 py-2 rounded-md text-sm transition-colors flex items-center gap-2 shadow-lg"
        >
          <svg className="w-4 h-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-4l-4 4m0 0l-4-4m4 4V4" />
          </svg>
          Export PDF
        </button>
      </div>

      <div ref={reportRef} className="bg-zinc-900 border border-zinc-800 rounded-xl p-8 shadow-xl text-zinc-100 print-container">
        
        <div className="border-b border-zinc-800 pb-6 mb-6">
          <h1 className="text-3xl font-bold text-white mb-2">{report.summary}</h1>
          <p className="text-zinc-400 text-sm">Generated for Profile ID: {report.report_id}</p>
        </div>

        <div className="space-y-8">
          
          <section>
            <h2 className="text-xl font-semibold text-indigo-400 mb-4 border-b border-zinc-800 pb-2">1. Career Readiness</h2>
            <div className="mb-4">
              <ReadinessScoreCard data={{
                readiness: report.readiness,
                skill_gap: report.skill_gap,
                explanation: report.readiness_explanation,
                next_action: ""
              } as any} />
            </div>
          </section>

          <section>
            <h2 className="text-xl font-semibold text-indigo-400 mb-4 border-b border-zinc-800 pb-2">2. Learning Roadmap & Timeline</h2>
            <CareerTimeline 
              currentScore={report.readiness.readiness_score} 
              roadmap={report.roadmap} 
            />
          </section>

          <section>
            <h2 className="text-xl font-semibold text-indigo-400 mb-4 border-b border-zinc-800 pb-2">3. Career Predictions (ML)</h2>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
              <div className="bg-zinc-950 p-4 rounded-lg border border-zinc-800">
                <h3 className="font-semibold text-zinc-300 mb-2">Estimated Salary</h3>
                <div className="text-3xl font-bold text-green-400 mb-2">
                  ₹{report.predictions.salary.predicted_salary_lpa} LPA
                </div>
                <div className="text-sm text-zinc-400">
                  <span className="font-medium text-zinc-300">Why?</span> {report.predictions.salary.reasons[0]}
                </div>
              </div>

              <div className="bg-zinc-950 p-4 rounded-lg border border-zinc-800">
                <h3 className="font-semibold text-zinc-300 mb-2">Top Job Matches</h3>
                <ul className="space-y-2">
                  {report.predictions.job_matches.top_matches.map((match: any, idx: number) => (
                    <li key={idx} className="flex justify-between text-sm">
                      <span className="text-zinc-300">{match.job_title}</span>
                      <span className="text-indigo-400 font-medium">{(match.confidence * 100).toFixed(0)}%</span>
                    </li>
                  ))}
                </ul>
              </div>
            </div>
          </section>

          <section>
            <h2 className="text-xl font-semibold text-indigo-400 mb-4 border-b border-zinc-800 pb-2">Engines Orchestrated</h2>
            <div className="flex flex-wrap gap-2">
              {report.engines_used?.map((engine: string, i: number) => (
                <span key={i} className="px-3 py-1 bg-zinc-800 border border-zinc-700 text-zinc-300 text-xs rounded-full">
                  {engine}
                </span>
              ))}
            </div>
          </section>
          
        </div>
      </div>
    </div>
  );
}

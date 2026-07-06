import React, { useEffect, useState } from 'react';
import { intelligenceApi } from '../services/intelligenceApi';
import { motion } from 'framer-motion';
import { colors, shadows, radius } from '../design';

interface AdminAnalytics {
  total_analyses: number;
  average_readiness: number;
  most_selected_role: string;
  most_recommended_skill: string;
  average_salary_prediction_lpa: number;
}

const AdminDashboard: React.FC = () => {
  const [data, setData] = useState<AdminAnalytics | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const fetchData = async () => {
      try {
        const response = await intelligenceApi.getAdminAnalytics();
        setData(response);
      } catch (err: any) {
        setError(err.message || 'Failed to fetch admin analytics');
      } finally {
        setLoading(false);
      }
    };
    fetchData();
  }, []);

  if (loading) {
    return (
      <div className="flex h-screen items-center justify-center bg-gray-50">
        <div className="text-xl text-gray-500 animate-pulse">Loading Operational Insights...</div>
      </div>
    );
  }

  if (error || !data) {
    return (
      <div className="flex h-screen items-center justify-center bg-gray-50">
        <div className="text-xl text-red-500">Error: {error}</div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50 p-8">
      <div className="max-w-6xl mx-auto">
        <div className="mb-8 border-b pb-4">
          <h1 className="text-3xl font-bold text-gray-900 tracking-tight">Admin Operations Dashboard</h1>
          <p className="text-gray-500 mt-2">Platform usage and intelligence insights.</p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          <StatCard 
            title="Total Analyses Run" 
            value={data.total_analyses.toString()} 
            icon="📊" 
            color={colors.brand.primary} 
          />
          <StatCard 
            title="Average User Readiness" 
            value={`${data.average_readiness}%`} 
            icon="⚡" 
            color={colors.semantic.success} 
          />
          <StatCard 
            title="Average Salary Prediction" 
            value={`₹${data.average_salary_prediction_lpa}L`} 
            icon="💰" 
            color={colors.semantic.info} 
          />
          <StatCard 
            title="Most Targeted Role" 
            value={data.most_selected_role} 
            icon="🎯" 
            color={colors.semantic.warning} 
          />
          <StatCard 
            title="Most Recommended Skill" 
            value={data.most_recommended_skill} 
            icon="🚀" 
            color={colors.brand.primary} 
          />
        </div>
      </div>
    </div>
  );
};

const StatCard: React.FC<{ title: string; value: string; icon: string; color: string }> = ({ title, value, icon, color }) => (
  <motion.div 
    initial={{ opacity: 0, y: 20 }}
    animate={{ opacity: 1, y: 0 }}
    className="bg-white p-6 relative overflow-hidden"
    style={{
      borderRadius: radius.lg,
      boxShadow: shadows.glass,
      borderTop: `4px solid ${color}`
    }}
  >
    <div className="flex justify-between items-start">
      <div>
        <p className="text-sm font-medium text-gray-500 uppercase tracking-wider mb-1">{title}</p>
        <h3 className="text-3xl font-bold text-gray-900">{value}</h3>
      </div>
      <div className="text-4xl opacity-80">{icon}</div>
    </div>
  </motion.div>
);

export default AdminDashboard;

import { api } from './api';
import { FullProfile } from '../types';

export interface PredictResponse {
  prediction: any;
  confidence: number;
  explanation: string;
}

export interface AnalyzeResponse {
  readiness: {
    readiness_score: number;
    readiness_level: string;
    strengths: string[];
    weaknesses: string[];
    role_title: string;
  };
  skill_gap: {
    possessed_skills: string[];
    missing_required: string[];
    missing_preferred: string[];
    gap_score_percentage: number;
  };
  explanation: string;
  next_action: string;
}

export interface RecommendationResponse {
  recommendations: Array<{
    title: string;
    type: string;
    priority: string;
    roi_score: number;
    estimated_hours: number;
    rationale: string;
  }>;
}

export interface RoadmapResponse {
  weekly_capacity: number;
  total_weeks: number;
  roadmap: Array<{
    week: number;
    skills: string[];
    total_hours: number;
  }>;
}

export const intelligenceApi = {
  predictSalary: async (profile: FullProfile): Promise<PredictResponse> => {
    const career_dna = profile.career_dna_json ? JSON.parse(profile.career_dna_json) : {};
    const res = await api.post('/predict/salary', {
      profile_dict: profile,
      career_dna,
    });
    return res.data;
  },

  predictJobs: async (profile: FullProfile): Promise<PredictResponse> => {
    const career_dna = profile.career_dna_json ? JSON.parse(profile.career_dna_json) : {};
    const res = await api.post('/predict/jobs', {
      profile_dict: profile,
      career_dna,
    });
    return res.data;
  },

  analyzeProfile: async (
    profile_dict: any, 
    career_dna: any, 
    target_role_id: string, 
    current_skills: string[]
  ): Promise<AnalyzeResponse> => {
    const res = await api.post('/intelligence/analyze', {
      profile_dict,
      career_dna,
      target_role_id,
      current_skills
    });
    return res.data;
  },

  getRecommendations: async (missing_required: string[], missing_preferred: string[]): Promise<RecommendationResponse> => {
    const res = await api.post('/intelligence/recommendations', {
      missing_required,
      missing_preferred
    });
    return res.data;
  },

  getRoadmap: async (target_skills: string[], weekly_hours: number = 10): Promise<RoadmapResponse> => {
    const res = await api.post('/intelligence/roadmap', {
      target_skills,
      weekly_hours
    });
    return res.data;
  },

  generateReport: async (profile_id: number): Promise<any> => {
    const res = await api.get(`/intelligence/report/${profile_id}`);
    return res.data;
  },

  getAdminAnalytics: async (): Promise<any> => {
    const res = await api.get('/admin/analytics');
    return res.data;
  },

  simulateSkill: async (profile_id: number, skill_to_learn: string): Promise<any> => {
    const res = await api.post('/intelligence/simulate', {
      profile_id,
      skill_to_learn
    });
    return res.data;
  }
};

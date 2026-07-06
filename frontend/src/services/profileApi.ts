import { api } from './api';
import { FullProfile, Skill, Project, Certification, CareerGoal, CareerDNA } from '../types';

export const profileApi = {
  getProfile: async (): Promise<FullProfile> => {
    const { data } = await api.get('/profile');
    return data;
  },

  updatePersonal: async (payload: any): Promise<FullProfile> => {
    const { data } = await api.put('/profile/personal', payload);
    return data;
  },

  updateAcademic: async (payload: any): Promise<FullProfile> => {
    const { data } = await api.put('/profile/academic', payload);
    return data;
  },

  updateProfessional: async (payload: any): Promise<FullProfile> => {
    const { data } = await api.put('/profile/professional', payload);
    return data;
  },

  updateSkills: async (skills: Skill[]): Promise<FullProfile> => {
    const { data } = await api.post('/profile/skills', skills);
    return data;
  },

  updateProjects: async (projects: Project[]): Promise<FullProfile> => {
    const { data } = await api.post('/profile/projects', projects);
    return data;
  },

  updateCertifications: async (certs: Certification[]): Promise<FullProfile> => {
    const { data } = await api.post('/profile/certifications', certs);
    return data;
  },

  updateGoals: async (goal: CareerGoal): Promise<FullProfile> => {
    const { data } = await api.put('/profile/goals', goal);
    return data;
  },

  getCareerDNA: async (): Promise<CareerDNA> => {
    const { data } = await api.get('/profile/career-dna');
    return data;
  }
};

export interface User {
  id: number;
  email: string;
  full_name: string | null;
  career_stage: string | null;
  profile_completion_pct: number;
}

export interface AuthState {
  token: string | null;
  user: User | null;
  isAuthenticated: boolean;
}

export interface Skill {
  id?: number;
  skill_name: string;
  category: string;
  level: 'Beginner' | 'Intermediate' | 'Advanced' | 'Expert';
}

export interface Project {
  id?: number;
  title: string;
  category: string;
  difficulty: 'Beginner' | 'Intermediate' | 'Advanced';
  duration_months?: number;
  github_url?: string;
  description?: string;
}

export interface Certification {
  id?: number;
  name: string;
  provider: string;
  issue_date?: string;
  credential_url?: string;
}

export interface CareerGoal {
  dream_role?: string;
  dream_company?: string;
  target_salary_lpa?: number;
  timeline_months?: number;
  weekly_learning_hours?: number;
}

export interface CareerDNA {
  programming: number;
  data: number;
  machine_learning: number;
  deep_learning: number;
  databases: number;
  cloud: number;
  devops: number;
  visualization: number;
  projects: number;
  experience: number;
  learning: number;
}

export interface FullProfile {
  id: number;
  user_id: number;
  full_name: string | null;
  country: string | null;
  state: string | null;
  career_stage: string | null;
  degree: string | null;
  branch: string | null;
  college: string | null;
  graduation_year: number | null;
  cgpa: number | null;
  current_role: string | null;
  experience_years: number | null;
  current_salary_lpa: number | null;
  preferred_location: string | null;
  profile_completion_pct: number;
  career_dna_json: string | null;
  skills: Skill[];
  projects: Project[];
  certifications: Certification[];
  career_goal: CareerGoal | null;
}

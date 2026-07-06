import { 
  CheckCircle2, 
  Info, 
  AlertTriangle, 
  XCircle, 
  ArrowRight,
  TrendingUp,
  Target,
  Zap,
  BookOpen,
  LayoutDashboard,
  User,
  Settings,
  BarChart3,
  Rocket
} from 'lucide-react';

export const icons = {
  // Semantic Icons
  success: CheckCircle2,
  info: Info,
  warning: AlertTriangle,
  error: XCircle,
  
  // Navigation
  arrowRight: ArrowRight,
  dashboard: LayoutDashboard,
  profile: User,
  analysis: BarChart3,
  recommendations: Zap,
  roadmap: BookOpen,
  reports: TrendingUp,
  settings: Settings,
  
  // Concepts
  target: Target,
  rocket: Rocket,
} as const;

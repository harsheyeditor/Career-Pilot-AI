import { useState } from 'react';
import { FullProfile, Project } from '../../../types';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Label } from '@/components/ui/label';

interface Props {
  profile: FullProfile;
  onNext: (payload: Project[]) => void;
  onBack: () => void;
}

const CATEGORIES = ["Machine Learning", "Web Development", "Data Analysis", "Cloud/DevOps", "Other"];
const DIFFICULTIES = ["Beginner", "Intermediate", "Advanced"] as const;

export default function Step5Projects({ profile, onNext, onBack }: Props) {
  const [projects, setProjects] = useState<Project[]>(profile.projects || []);

  const addProject = () => {
    setProjects([...projects, { title: '', category: 'Machine Learning', difficulty: 'Intermediate' }]);
  };

  const updateProject = (index: number, field: keyof Project, value: string) => {
    const newProjects = [...projects];
    newProjects[index] = { ...newProjects[index], [field]: value };
    setProjects(newProjects);
  };

  const removeProject = (index: number) => {
    setProjects(projects.filter((_, i) => i !== index));
  };

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    onNext(projects);
  };

  return (
    <form onSubmit={handleSubmit} className="space-y-6">
      <div className="space-y-4">
        <Label>Portfolio Projects</Label>
        <p className="text-sm text-zinc-400 mb-4">Add your top projects. Difficulty affects your Career DNA score.</p>

        {projects.map((project, idx) => (
          <div key={idx} className="bg-zinc-950 p-4 rounded-lg border border-zinc-800 space-y-4 relative">
            <button 
              type="button" 
              onClick={() => removeProject(idx)}
              className="absolute top-2 right-2 text-red-400 hover:text-red-300"
            >✕</button>
            
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              <div className="space-y-2">
                <Label className="text-xs text-zinc-400">Project Title</Label>
                <Input 
                  required
                  value={project.title}
                  onChange={(e) => updateProject(idx, 'title', e.target.value)}
                  className="bg-zinc-900 border-zinc-700 h-8"
                  placeholder="e.g. Resume Parser API"
                />
              </div>
              <div className="space-y-2">
                <Label className="text-xs text-zinc-400">GitHub URL (Optional)</Label>
                <Input 
                  value={project.github_url || ''}
                  onChange={(e) => updateProject(idx, 'github_url', e.target.value)}
                  className="bg-zinc-900 border-zinc-700 h-8"
                  placeholder="https://github.com/..."
                />
              </div>
            </div>

            <div className="flex gap-4">
              <div className="space-y-2 flex-1">
                <Label className="text-xs text-zinc-400">Category</Label>
                <select 
                  value={project.category}
                  onChange={(e) => updateProject(idx, 'category', e.target.value)}
                  className="w-full bg-zinc-900 text-sm text-zinc-200 border border-zinc-700 p-1.5 rounded outline-none h-8"
                >
                  {CATEGORIES.map(c => <option key={c} value={c}>{c}</option>)}
                </select>
              </div>
              <div className="space-y-2 flex-1">
                <Label className="text-xs text-zinc-400">Difficulty</Label>
                <select 
                  value={project.difficulty}
                  onChange={(e) => updateProject(idx, 'difficulty', e.target.value)}
                  className="w-full bg-zinc-900 text-sm text-zinc-200 border border-zinc-700 p-1.5 rounded outline-none h-8"
                >
                  {DIFFICULTIES.map(d => <option key={d} value={d}>{d}</option>)}
                </select>
              </div>
            </div>
          </div>
        ))}

        <Button type="button" variant="secondary" onClick={addProject} className="w-full mt-2">
          + Add Project
        </Button>
      </div>

      <div className="flex justify-between pt-4">
        <Button type="button" variant="outline" onClick={onBack}>Back</Button>
        <Button type="submit">Next Step</Button>
      </div>
    </form>
  );
}

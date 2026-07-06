import { useState } from 'react';
import { FullProfile, Skill } from '../../../types';
import { Button } from '@/components/ui/button';
import { Label } from '@/components/ui/label';

interface Props {
  profile: FullProfile;
  onNext: (payload: Skill[]) => void;
  onBack: () => void;
}

const CATEGORIES = [
  "PROGRAMMING", "DATA", "MACHINE_LEARNING", "DEEP_LEARNING", 
  "DATABASES", "CLOUD", "DEVOPS", "VISUALIZATION"
];

const LEVELS = ["Beginner", "Intermediate", "Advanced", "Expert"] as const;

export default function Step4Skills({ profile, onNext, onBack }: Props) {
  const [skills, setSkills] = useState<Skill[]>(profile.skills || []);

  const addSkill = () => {
    setSkills([...skills, { skill_name: '', category: CATEGORIES[0], level: 'Beginner' }]);
  };

  const updateSkill = (index: number, field: keyof Skill, value: string) => {
    const newSkills = [...skills];
    newSkills[index] = { ...newSkills[index], [field]: value };
    setSkills(newSkills);
  };

  const removeSkill = (index: number) => {
    setSkills(skills.filter((_, i) => i !== index));
  };

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    onNext(skills);
  };

  return (
    <form onSubmit={handleSubmit} className="space-y-6">
      <div className="space-y-4">
        <Label>Your Technical Skills</Label>
        <p className="text-sm text-zinc-400 mb-4">Add your skills to calculate your Career DNA.</p>

        {skills.map((skill, idx) => (
          <div key={idx} className="flex gap-2 items-center bg-zinc-950 p-3 rounded-lg border border-zinc-800">
            <input 
              required
              type="text" 
              placeholder="e.g. Python" 
              value={skill.skill_name}
              onChange={(e) => updateSkill(idx, 'skill_name', e.target.value)}
              className="flex-1 bg-transparent border-b border-zinc-700 p-1 text-sm text-zinc-100 focus:outline-none focus:border-indigo-500"
            />
            <select 
              value={skill.category}
              onChange={(e) => updateSkill(idx, 'category', e.target.value)}
              className="bg-zinc-800 text-sm text-zinc-200 border-none p-1 rounded outline-none"
            >
              {CATEGORIES.map(c => <option key={c} value={c}>{c}</option>)}
            </select>
            <select 
              value={skill.level}
              onChange={(e) => updateSkill(idx, 'level', e.target.value)}
              className="bg-zinc-800 text-sm text-zinc-200 border-none p-1 rounded outline-none"
            >
              {LEVELS.map(l => <option key={l} value={l}>{l}</option>)}
            </select>
            <button 
              type="button" 
              onClick={() => removeSkill(idx)}
              className="text-red-400 hover:text-red-300 px-2"
            >✕</button>
          </div>
        ))}

        <Button type="button" variant="secondary" onClick={addSkill} className="w-full mt-2">
          + Add Skill
        </Button>
      </div>

      <div className="flex justify-between pt-4">
        <Button type="button" variant="outline" onClick={onBack}>Back</Button>
        <Button type="submit">Next Step</Button>
      </div>
    </form>
  );
}

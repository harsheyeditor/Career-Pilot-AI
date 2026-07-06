import { useState, useEffect } from 'react';
import { FullProfile } from '../../../types';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Label } from '@/components/ui/label';
import { api } from '../../../services/api';

interface Props {
  profile: FullProfile;
  onNext: (payload: any) => void;
  onBack: () => void;
  isSaving: boolean;
}

export default function Step7Goals({ profile, onNext, onBack, isSaving }: Props) {
  const [dreamRole, setDreamRole] = useState(profile.career_goal?.dream_role || '');
  const [dreamCompany, setDreamCompany] = useState(profile.career_goal?.dream_company || '');
  const [targetSalary, setTargetSalary] = useState(profile.career_goal?.target_salary_lpa?.toString() || '');
  const [timeline, setTimeline] = useState(profile.career_goal?.timeline_months?.toString() || '12');
  const [learningHours, setLearningHours] = useState(profile.career_goal?.weekly_learning_hours?.toString() || '10');

  const [availableRoles, setAvailableRoles] = useState<{role_id: string, title: string}[]>([]);

  useEffect(() => {
    // Fetch available roles from Knowledge Base API
    const fetchRoles = async () => {
      try {
        const { data } = await api.get('/knowledge/roles');
        if (data && data.roles) {
          setAvailableRoles(data.roles.map((r: any) => ({ role_id: r.role_id, title: r.title })));
        }
      } catch (err) {
        console.error("Failed to load roles", err);
      }
    };
    fetchRoles();
  }, []);

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    onNext({
      dream_role: dreamRole,
      dream_company: dreamCompany,
      target_salary_lpa: targetSalary ? parseFloat(targetSalary) : null,
      timeline_months: timeline ? parseInt(timeline) : null,
      weekly_learning_hours: learningHours ? parseFloat(learningHours) : 0,
    });
  };

  return (
    <form onSubmit={handleSubmit} className="space-y-6">
      <div className="space-y-4">
        <div className="space-y-2">
          <Label>Target / Dream Role</Label>
          {availableRoles.length > 0 ? (
            <select
              required
              value={dreamRole}
              onChange={e => setDreamRole(e.target.value)}
              className="w-full bg-zinc-950 text-sm text-zinc-100 border border-zinc-800 p-2.5 rounded-md outline-none"
            >
              <option value="" disabled>Select a role...</option>
              {availableRoles.map(r => <option key={r.role_id} value={r.title}>{r.title}</option>)}
              <option value="Other">Other</option>
            </select>
          ) : (
            <Input 
              required
              value={dreamRole} 
              onChange={e => setDreamRole(e.target.value)} 
              className="bg-zinc-950" 
              placeholder="e.g. AI Engineer" 
            />
          )}
        </div>
        
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div className="space-y-2">
            <Label>Dream Company (Optional)</Label>
            <Input 
              value={dreamCompany} 
              onChange={e => setDreamCompany(e.target.value)} 
              className="bg-zinc-950" 
              placeholder="e.g. Google, OpenAI" 
            />
          </div>
          <div className="space-y-2">
            <Label>Target Salary (LPA)</Label>
            <Input 
              type="number"
              step="0.5"
              value={targetSalary} 
              onChange={e => setTargetSalary(e.target.value)} 
              className="bg-zinc-950" 
              placeholder="e.g. 24.0" 
            />
          </div>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div className="space-y-2">
            <Label>Timeline (Months)</Label>
            <Input 
              type="number"
              required
              min="1"
              value={timeline} 
              onChange={e => setTimeline(e.target.value)} 
              className="bg-zinc-950" 
              placeholder="e.g. 12" 
            />
          </div>
          <div className="space-y-2">
            <Label>Weekly Learning Commitment (Hours)</Label>
            <Input 
              type="number"
              required
              min="0"
              max="168"
              value={learningHours} 
              onChange={e => setLearningHours(e.target.value)} 
              className="bg-zinc-950" 
              placeholder="e.g. 15" 
            />
          </div>
        </div>
      </div>

      <div className="flex justify-between pt-4">
        <Button type="button" variant="outline" onClick={onBack} disabled={isSaving}>Back</Button>
        <Button type="submit" disabled={isSaving}>
          {isSaving ? 'Saving...' : 'Finish Setup'}
        </Button>
      </div>
    </form>
  );
}

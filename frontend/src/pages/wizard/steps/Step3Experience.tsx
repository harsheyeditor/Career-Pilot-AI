import { useState } from 'react';
import { FullProfile } from '../../../types';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Label } from '@/components/ui/label';

interface Props {
  profile: FullProfile;
  onNext: (payload: any) => void;
  onBack: () => void;
}

export default function Step3Experience({ profile, onNext, onBack }: Props) {
  const [currentRole, setCurrentRole] = useState(profile.current_role || '');
  const [experience, setExperience] = useState(profile.experience_years?.toString() || '');
  const [salary, setSalary] = useState(profile.current_salary_lpa?.toString() || '');
  const [location, setLocation] = useState(profile.preferred_location || '');

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    onNext({
      current_role: currentRole,
      experience_years: experience ? parseFloat(experience) : 0,
      current_salary_lpa: salary ? parseFloat(salary) : null,
      preferred_location: location,
    });
  };

  return (
    <form onSubmit={handleSubmit} className="space-y-6">
      <div className="space-y-4">
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div className="space-y-2">
            <Label>Current Role</Label>
            <Input 
              value={currentRole} 
              onChange={e => setCurrentRole(e.target.value)} 
              className="bg-zinc-950" 
              placeholder="e.g. Software Engineer (or leave blank if student)" 
            />
          </div>
          <div className="space-y-2">
            <Label>Years of Experience</Label>
            <Input 
              type="number"
              step="0.5"
              required
              value={experience} 
              onChange={e => setExperience(e.target.value)} 
              className="bg-zinc-950" 
              placeholder="0 for students/freshers" 
            />
          </div>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div className="space-y-2">
            <Label>Current Salary (LPA) - Optional</Label>
            <Input 
              type="number"
              step="0.1"
              value={salary} 
              onChange={e => setSalary(e.target.value)} 
              className="bg-zinc-950" 
              placeholder="e.g. 12.5" 
            />
          </div>
          <div className="space-y-2">
            <Label>Preferred Work Location</Label>
            <Input 
              value={location} 
              onChange={e => setLocation(e.target.value)} 
              className="bg-zinc-950" 
              placeholder="e.g. Remote, Bangalore, London" 
            />
          </div>
        </div>
      </div>

      <div className="flex justify-between pt-4">
        <Button type="button" variant="outline" onClick={onBack}>Back</Button>
        <Button type="submit">Next Step</Button>
      </div>
    </form>
  );
}

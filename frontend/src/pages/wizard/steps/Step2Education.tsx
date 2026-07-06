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

export default function Step2Education({ profile, onNext, onBack }: Props) {
  const [degree, setDegree] = useState(profile.degree || '');
  const [branch, setBranch] = useState(profile.branch || '');
  const [college, setCollege] = useState(profile.college || '');
  const [gradYear, setGradYear] = useState(profile.graduation_year?.toString() || '');
  const [cgpa, setCgpa] = useState(profile.cgpa?.toString() || '');

  const [error, setError] = useState('');

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    setError('');

    if (cgpa) {
      const parsedCgpa = parseFloat(cgpa);
      if (parsedCgpa < 0 || parsedCgpa > 10) {
        setError("CGPA must be between 0 and 10.");
        return;
      }
    }

    if (gradYear) {
      const parsedYear = parseInt(gradYear);
      if (parsedYear < 1950 || parsedYear > 2050) {
        setError("Please enter a valid graduation year.");
        return;
      }
    }

    onNext({
      degree,
      branch,
      college,
      graduation_year: gradYear ? parseInt(gradYear) : null,
      cgpa: cgpa ? parseFloat(cgpa) : null,
    });
  };

  return (
    <form onSubmit={handleSubmit} className="space-y-6">
      {error && <div className="text-red-400 text-sm bg-red-400/10 p-3 rounded border border-red-400/20">{error}</div>}
      <div className="space-y-4">
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div className="space-y-2">
            <Label>Highest Degree</Label>
            <Input 
              value={degree} 
              onChange={e => setDegree(e.target.value)} 
              className="bg-zinc-950" 
              placeholder="B.Tech, B.S., M.S." 
            />
          </div>
          <div className="space-y-2">
            <Label>Major / Branch</Label>
            <Input 
              value={branch} 
              onChange={e => setBranch(e.target.value)} 
              className="bg-zinc-950" 
              placeholder="Computer Science" 
            />
          </div>
        </div>

        <div className="space-y-2">
          <Label>University / College</Label>
          <Input 
            value={college} 
            onChange={e => setCollege(e.target.value)} 
            className="bg-zinc-950" 
            placeholder="Stanford University" 
          />
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div className="space-y-2">
            <Label>Graduation Year</Label>
            <Input 
              type="number"
              value={gradYear} 
              onChange={e => setGradYear(e.target.value)} 
              className="bg-zinc-950" 
              placeholder="2024" 
            />
          </div>
          <div className="space-y-2">
            <Label>CGPA (out of 10 or 4)</Label>
            <Input 
              type="number"
              step="0.01"
              value={cgpa} 
              onChange={e => setCgpa(e.target.value)} 
              className="bg-zinc-950" 
              placeholder="8.5" 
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

import { useState } from 'react';
import { FullProfile } from '../../../types';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Label } from '@/components/ui/label';

interface Props {
  profile: FullProfile;
  onNext: (payload: any) => void;
}

export default function Step1Personal({ profile, onNext }: Props) {
  const [fullName, setFullName] = useState(profile.full_name || '');
  const [country, setCountry] = useState(profile.country || '');
  const [state, setStateLoc] = useState(profile.state || '');

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    onNext({ full_name: fullName, country, state });
  };

  return (
    <form onSubmit={handleSubmit} className="space-y-6">
      <div className="space-y-4">
        <div className="space-y-2">
          <Label>Full Name</Label>
          <Input 
            required 
            value={fullName} 
            onChange={e => setFullName(e.target.value)} 
            className="bg-zinc-950" 
            placeholder="Jane Doe" 
          />
        </div>
        
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div className="space-y-2">
            <Label>Country</Label>
            <Input 
              value={country} 
              onChange={e => setCountry(e.target.value)} 
              className="bg-zinc-950" 
              placeholder="e.g. United States" 
            />
          </div>
          <div className="space-y-2">
            <Label>State/Region</Label>
            <Input 
              value={state} 
              onChange={e => setStateLoc(e.target.value)} 
              className="bg-zinc-950" 
              placeholder="e.g. California" 
            />
          </div>
        </div>
      </div>

      <div className="flex justify-end pt-4">
        <Button type="submit">Next Step</Button>
      </div>
    </form>
  );
}

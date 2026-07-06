import { useState } from 'react';
import { FullProfile, Certification } from '../../../types';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Label } from '@/components/ui/label';

interface Props {
  profile: FullProfile;
  onNext: (payload: Certification[]) => void;
  onBack: () => void;
}

export default function Step6Certifications({ profile, onNext, onBack }: Props) {
  const [certs, setCerts] = useState<Certification[]>(profile.certifications || []);

  const addCert = () => {
    setCerts([...certs, { name: '', provider: '' }]);
  };

  const updateCert = (index: number, field: keyof Certification, value: string) => {
    const newCerts = [...certs];
    newCerts[index] = { ...newCerts[index], [field]: value };
    setCerts(newCerts);
  };

  const removeCert = (index: number) => {
    setCerts(certs.filter((_, i) => i !== index));
  };

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    onNext(certs);
  };

  return (
    <form onSubmit={handleSubmit} className="space-y-6">
      <div className="space-y-4">
        <Label>Certifications (Optional)</Label>
        <p className="text-sm text-zinc-400 mb-4">Add your professional certifications.</p>

        {certs.map((cert, idx) => (
          <div key={idx} className="bg-zinc-950 p-4 rounded-lg border border-zinc-800 space-y-4 relative">
            <button 
              type="button" 
              onClick={() => removeCert(idx)}
              className="absolute top-2 right-2 text-red-400 hover:text-red-300"
            >✕</button>
            
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              <div className="space-y-2">
                <Label className="text-xs text-zinc-400">Certification Name</Label>
                <Input 
                  required
                  value={cert.name}
                  onChange={(e) => updateCert(idx, 'name', e.target.value)}
                  className="bg-zinc-900 border-zinc-700 h-8"
                  placeholder="e.g. AWS Solutions Architect"
                />
              </div>
              <div className="space-y-2">
                <Label className="text-xs text-zinc-400">Provider</Label>
                <Input 
                  required
                  value={cert.provider}
                  onChange={(e) => updateCert(idx, 'provider', e.target.value)}
                  className="bg-zinc-900 border-zinc-700 h-8"
                  placeholder="e.g. Amazon Web Services"
                />
              </div>
            </div>
          </div>
        ))}

        <Button type="button" variant="secondary" onClick={addCert} className="w-full mt-2">
          + Add Certification
        </Button>
      </div>

      <div className="flex justify-between pt-4">
        <Button type="button" variant="outline" onClick={onBack}>Back</Button>
        <Button type="submit">Next Step</Button>
      </div>
    </form>
  );
}

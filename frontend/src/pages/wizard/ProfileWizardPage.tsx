import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { profileApi } from '../../services/profileApi';
import { useAuthStore } from '../../store/authStore';
import { FullProfile } from '../../types';

import Step1Personal from './steps/Step1Personal';
import Step2Education from './steps/Step2Education';
import Step3Experience from './steps/Step3Experience';
import Step4Skills from './steps/Step4Skills';
import Step5Projects from './steps/Step5Projects';
import Step6Certifications from './steps/Step6Certifications';
import Step7Goals from './steps/Step7Goals';

const STEPS = [
  { id: 1, name: 'Personal', title: 'Tell us about yourself' },
  { id: 2, name: 'Education', title: 'Your academic background' },
  { id: 3, name: 'Experience', title: 'Professional experience' },
  { id: 4, name: 'Skills', title: 'What are your core skills?' },
  { id: 5, name: 'Projects', title: 'Showcase your work' },
  { id: 6, name: 'Certifications', title: 'Verified credentials' },
  { id: 7, name: 'Goals', title: 'Where do you want to go?' },
];

export const ProfileWizardPage = () => {
  const navigate = useNavigate();
  const setUser = useAuthStore((state) => state.setUser);
  const [currentStep, setCurrentStep] = useState(1);
  const [profile, setProfile] = useState<FullProfile | null>(null);
  const [isLoading, setIsLoading] = useState(true);
  const [isSaving, setIsSaving] = useState(false);

  useEffect(() => {
    const fetchProfile = async () => {
      try {
        const data = await profileApi.getProfile();
        setProfile(data);
      } catch (error) {
        console.error("Failed to load profile:", error);
      } finally {
        setIsLoading(false);
      }
    };
    fetchProfile();
  }, []);

  const handleNext = async (saveFn: () => Promise<FullProfile>) => {
    setIsSaving(true);
    try {
      const updatedProfile = await saveFn();
      setProfile(updatedProfile);
      
      if (currentStep < STEPS.length) {
        setCurrentStep((prev) => prev + 1);
      } else {
        // Final step complete
        setUser({ profile_completion_pct: updatedProfile.profile_completion_pct });
        navigate('/dashboard');
      }
    } catch (error) {
      console.error("Save failed:", error);
      alert("Failed to save changes. Please check inputs.");
    } finally {
      setIsSaving(false);
    }
  };

  const handleBack = () => {
    if (currentStep > 1) {
      setCurrentStep((prev) => prev - 1);
    }
  };

  if (isLoading || !profile) {
    return <div className="min-h-screen flex items-center justify-center bg-zinc-950 text-white">Loading profile...</div>;
  }

  const renderStep = () => {
    switch (currentStep) {
      case 1:
        return <Step1Personal profile={profile} onNext={(payload) => handleNext(() => profileApi.updatePersonal(payload))} />;
      case 2:
        return <Step2Education profile={profile} onNext={(payload) => handleNext(() => profileApi.updateAcademic(payload))} onBack={handleBack} />;
      case 3:
        return <Step3Experience profile={profile} onNext={(payload) => handleNext(() => profileApi.updateProfessional(payload))} onBack={handleBack} />;
      case 4:
        return <Step4Skills profile={profile} onNext={(payload) => handleNext(() => profileApi.updateSkills(payload))} onBack={handleBack} />;
      case 5:
        return <Step5Projects profile={profile} onNext={(payload) => handleNext(() => profileApi.updateProjects(payload))} onBack={handleBack} />;
      case 6:
        return <Step6Certifications profile={profile} onNext={(payload) => handleNext(() => profileApi.updateCertifications(payload))} onBack={handleBack} />;
      case 7:
        return <Step7Goals profile={profile} onNext={(payload) => handleNext(() => profileApi.updateGoals(payload))} onBack={handleBack} isSaving={isSaving} />;
      default:
        return null;
    }
  };

  return (
    <div className="min-h-screen bg-zinc-950 flex flex-col py-12 px-4 sm:px-6 lg:px-8">
      <div className="max-w-3xl w-full mx-auto space-y-8">
        {/* Progress Bar */}
        <div>
          <div className="mb-4 flex items-center justify-between">
            <span className="text-sm font-medium text-zinc-400">Step {currentStep} of {STEPS.length}</span>
            <span className="text-sm font-medium text-zinc-100">{STEPS[currentStep - 1].title}</span>
          </div>
          <div className="w-full bg-zinc-800 rounded-full h-2">
            <div 
              className="bg-indigo-500 h-2 rounded-full transition-all duration-300 ease-in-out" 
              style={{ width: `${(currentStep / STEPS.length) * 100}%` }}
            />
          </div>
        </div>

        {/* Step Content Container */}
        <div className="bg-zinc-900 border border-zinc-800 rounded-xl p-6 sm:p-8 shadow-xl">
          {renderStep()}
        </div>
      </div>
    </div>
  );
};

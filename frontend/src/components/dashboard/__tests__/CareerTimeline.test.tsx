import { describe, it, expect } from 'vitest';
import { render, screen } from '@testing-library/react';
import { CareerTimeline } from '../CareerTimeline';

describe('CareerTimeline', () => {
  const mockRoadmap = {
    weekly_capacity: 10,
    total_weeks: 2,
    roadmap: [
      { week: 1, skills: ['Python'], total_hours: 10 },
      { week: 2, skills: ['Machine Learning'], total_hours: 10 },
    ],
  };

  it('renders current readiness and estimates future readiness', () => {
    render(<CareerTimeline currentScore={60} roadmap={mockRoadmap} />);
    
    // Check Current Score
    expect(screen.getByText('Today')).toBeDefined();
    expect(screen.getByText('60%')).toBeDefined();

    // Check Roadmap Weeks
    expect(screen.getByText('Week 1')).toBeDefined();
    expect(screen.getByText('Learn Python')).toBeDefined();
    expect(screen.getByText('Week 2')).toBeDefined();
    expect(screen.getByText('Learn Machine Learning')).toBeDefined();

    // Check Estimated Future Score (60 + (2 weeks * 5) = 70)
    expect(screen.getByText('Target Reached')).toBeDefined();
    expect(screen.getByText('70%')).toBeDefined();
  });
});

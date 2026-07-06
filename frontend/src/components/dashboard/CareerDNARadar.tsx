import { Radar, RadarChart, PolarGrid, PolarAngleAxis, PolarRadiusAxis, ResponsiveContainer, Tooltip } from 'recharts';
import React, { useMemo } from 'react';
import { motion } from 'framer-motion';

interface CareerDNARadarProps {
  dna: Record<string, number>;
}

export const CareerDNARadar = React.memo(({ dna }: CareerDNARadarProps) => {
  const data = useMemo(() => {
    return Object.entries(dna)
      .map(([key, value]) => ({
        subject: key.replace(/_/g, ' ').toUpperCase(),
        score: value,
        fullMark: 100,
      }))
      .filter(item => item.subject !== 'LEARNING'); // Exclude learning for cleaner visualization if needed, or keep it.
  }, [dna]);

  return (
    <motion.div 
      initial={{ opacity: 0, scale: 0.95 }}
      animate={{ opacity: 1, scale: 1 }}
      transition={{ duration: 0.5, ease: "easeOut" }}
      className="glass rounded-2xl p-6 shadow-[0_8px_32px_rgba(var(--brand-500-rgb),0.1)] h-full flex flex-col relative overflow-hidden"
    >
      <div className="absolute inset-0 bg-[radial-gradient(ellipse_at_center,_var(--tw-gradient-stops))] from-brand-500/10 via-transparent to-transparent opacity-50 pointer-events-none" />
      
      <div className="relative z-10 mb-6 text-center">
        <h2 className="text-xl font-bold text-white tracking-tight">Career DNA Signature</h2>
        <p className="text-white/50 text-sm mt-1">Your multidimensional skill profile mapped against industry standards.</p>
      </div>
      
      <div className="flex-1 w-full min-h-[320px] relative z-10">
        <ResponsiveContainer width="100%" height="100%">
          <RadarChart cx="50%" cy="50%" outerRadius="75%" data={data}>
            <PolarGrid stroke="rgba(255,255,255,0.1)" />
            <PolarAngleAxis 
              dataKey="subject" 
              tick={{ fill: 'rgba(255,255,255,0.6)', fontSize: 10, fontWeight: 600, letterSpacing: '0.05em' }} 
            />
            <PolarRadiusAxis angle={30} domain={[0, 100]} tick={false} axisLine={false} />
            <Tooltip 
              cursor={{ fill: 'rgba(255,255,255,0.05)' }}
              contentStyle={{ 
                backgroundColor: 'rgba(24, 24, 27, 0.9)', 
                borderColor: 'rgba(255,255,255,0.1)', 
                color: '#fff',
                borderRadius: '12px',
                boxShadow: '0 8px 32px rgba(0,0,0,0.5)',
                backdropFilter: 'blur(12px)'
              }}
              itemStyle={{ color: '#818cf8', fontWeight: 'bold' }}
              labelStyle={{ color: 'rgba(255,255,255,0.5)', fontSize: '12px', marginBottom: '4px' }}
            />
            <Radar 
              name="DNA Score" 
              dataKey="score" 
              stroke="#818cf8" 
              strokeWidth={2}
              fill="url(#colorUv)" 
              fillOpacity={0.6} 
            />
            <defs>
              <linearGradient id="colorUv" x1="0" y1="0" x2="0" y2="1">
                <stop offset="5%" stopColor="#818cf8" stopOpacity={0.8}/>
                <stop offset="95%" stopColor="#6366f1" stopOpacity={0.2}/>
              </linearGradient>
            </defs>
          </RadarChart>
        </ResponsiveContainer>
      </div>
    </motion.div>
  );
});

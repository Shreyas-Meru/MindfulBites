import React from 'react';
import { LineChart, Line, XAxis, YAxis, Tooltip, ResponsiveContainer, CartesianGrid } from 'recharts';
import { Activity, BellRing } from 'lucide-react';

export default function Dashboard({ dashboardData, onAcceptNudge }) {
  if (!dashboardData) return null;

  const { nudge, score, history } = dashboardData;

  return (
    <div className="dashboard-container">
      {/* Predictive Nudge Banner */}
      {nudge?.active && (
        <div className="nudge-banner">
          <div className="nudge-header">
            <BellRing size={20} className="nudge-icon" />
            <strong>Proactive Nudge</strong>
          </div>
          <p>{nudge.message}</p>
          <button 
            className="nudge-btn"
            onClick={() => onAcceptNudge(nudge.suggested_craving, nudge.suggested_mood)}
          >
            Intercept My Craving
          </button>
        </div>
      )}

      {/* Behavior Score and Chart */}
      <div className="glass-card score-card">
        <div className="score-header">
          <div>
            <h3 className="score-title">Mindfulness Score</h3>
            <p className="score-subtitle">You improved your eating habits by 15% this week!</p>
          </div>
          <div className="score-circle">
            {score}
          </div>
        </div>

        <div className="chart-container" style={{ height: '150px', marginTop: '1.5rem' }}>
          <ResponsiveContainer width="100%" height="100%">
            <LineChart data={history}>
              <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.1)" vertical={false} />
              <XAxis dataKey="name" stroke="#94a3b8" fontSize={12} tickLine={false} axisLine={false} />
              <YAxis hide domain={[0, 100]} />
              <Tooltip 
                contentStyle={{ backgroundColor: '#1e293b', border: 'none', borderRadius: '8px', color: '#fff' }}
                itemStyle={{ color: '#10b981' }}
              />
              <Line 
                type="monotone" 
                dataKey="score" 
                stroke="#10b981" 
                strokeWidth={3}
                dot={{ fill: '#10b981', strokeWidth: 2, r: 4 }}
                activeDot={{ r: 6, fill: '#34d399' }}
              />
            </LineChart>
          </ResponsiveContainer>
        </div>
      </div>
    </div>
  );
}

import React from 'react';

export default function ResultCard({ result }) {
  if (!result) return null;

  const { suggestion, strategy, context, insight } = result;

  return (
    <div className="glass-card result-card">
      <h3 className="meal-name">✨ {suggestion.meal_name}</h3>
      
      <div className="stats-row">
        <div className="stat-badge">
          ⏱️ {suggestion.estimated_prep_time} min prep
        </div>
        <div className="stat-badge">
          ❤️ Health Score: {suggestion.health_score}/100
        </div>
      </div>

      <div className="reasoning">
        <p><strong>Direct Swap:</strong> {suggestion.reasoning}</p>
      </div>

      {insight && (
        <div className="insight-banner">
          💡 <strong>Behavioral Insight:</strong> {insight}
        </div>
      )}
    </div>
  );
}

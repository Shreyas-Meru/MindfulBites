import { Terminal } from 'lucide-react';

export default function ResultCard({ result }) {
  if (!result) return null;

  const { suggestion, strategy, context, insight } = result;

  return (
    <div className="glass-card result-card">
      
      {/* Visible Intelligence Terminal */}
      <div className="decision-terminal">
        <div className="terminal-header">
          <Terminal size={16} />
          <span>System.DecisionEngine</span>
        </div>
        <div>&gt; Analyzing context...</div>
        <div>&gt; Detected: [{context.mood} mood] + [{context.time_of_day}] + [{context.available_time}m avail]</div>
        <div style={{ color: '#34d399', marginTop: '0.5rem' }}>&gt; Strategy Selected: {strategy}</div>
        <div>&gt; Requesting personalized alternative...</div>
      </div>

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

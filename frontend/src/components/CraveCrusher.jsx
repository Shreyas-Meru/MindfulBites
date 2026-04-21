import React, { useState } from 'react';

const MOODS = ['Happy', 'Stressed', 'Tired', 'Sad', 'Bored', 'Anxious'];

export default function CraveCrusher({ onSubmit, isLoading }) {
  const [craving, setCraving] = useState('');
  const [mood, setMood] = useState(MOODS[0]);

  const handleSubmit = (e) => {
    e.preventDefault();
    if (!craving.trim()) return;
    onSubmit({ craving, mood });
  };

  return (
    <div className="glass-card">
      <form onSubmit={handleSubmit}>
        <div className="form-group">
          <label htmlFor="craving">What are you craving right now?</label>
          <input
            type="text"
            id="craving"
            placeholder="e.g., Chocolate cake, Pizza, Salty chips"
            value={craving}
            onChange={(e) => setCraving(e.target.value)}
            disabled={isLoading}
            required
          />
        </div>

        <div className="form-group">
          <label htmlFor="mood">How are you feeling?</label>
          <select
            id="mood"
            value={mood}
            onChange={(e) => setMood(e.target.value)}
            disabled={isLoading}
          >
            {MOODS.map(m => (
              <option key={m} value={m}>{m}</option>
            ))}
          </select>
        </div>

        <button type="submit" disabled={isLoading || !craving.trim()}>
          {isLoading ? <div className="loader"></div> : 'Analyze Craving'}
        </button>
      </form>
    </div>
  );
}

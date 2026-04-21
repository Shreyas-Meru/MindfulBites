import React, { useState } from 'react';
import CraveCrusher from './components/CraveCrusher';
import ResultCard from './components/ResultCard';
import './index.css';

function App() {
  const [result, setResult] = useState(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleAnalyze = async (data) => {
    setIsLoading(true);
    setError(null);
    setResult(null);

    try {
      // In production, configure this to point to your FastAPI server URL
      const API_URL = 'http://localhost:8000/api/recommend';
      
      const response = await fetch(API_URL, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(data),
      });

      if (!response.ok) {
        throw new Error('Failed to get recommendation from server.');
      }

      const json = await response.json();
      setResult(json);
    } catch (err) {
      console.error("API Error:", err);
      setError('Connection to the server failed. Please ensure the backend is running.');
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="app-container">
      <header>
        <h1>MindfulBites</h1>
        <p className="subtitle">Context-Aware Smart Food Assistant</p>
      </header>

      <main>
        <CraveCrusher onSubmit={handleAnalyze} isLoading={isLoading} />
        
        {error && (
          <div className="glass-card" style={{ marginTop: '1rem', borderColor: 'var(--error-color)' }}>
            <p style={{ color: 'var(--error-color)' }}>{error}</p>
          </div>
        )}

        <ResultCard result={result} />
      </main>
    </div>
  );
}

export default App;

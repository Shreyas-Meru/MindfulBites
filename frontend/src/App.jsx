import React, { useState, useEffect } from 'react';
import CraveCrusher from './components/CraveCrusher';
import ResultCard from './components/ResultCard';
import Dashboard from './components/Dashboard';
import './index.css';

function App() {
  const [result, setResult] = useState(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState(null);
  const [dashboardData, setDashboardData] = useState(null);

  // Fetch Dashboard Nudge & Score on load
  useEffect(() => {
    const fetchDashboard = async () => {
      try {
        const response = await fetch('http://localhost:8000/api/dashboard');
        if (response.ok) {
          const data = await response.json();
          setDashboardData(data);
        }
      } catch (err) {
        console.error("Dashboard fetch error:", err);
      }
    };
    fetchDashboard();
  }, []);

  const handleAcceptNudge = (craving, mood) => {
    // If the user accepts the predictive nudge, trigger the analysis
    handleAnalyze({ craving, mood });
    
    // Hide the nudge after clicking
    setDashboardData(prev => ({
      ...prev,
      nudge: { ...prev.nudge, active: false }
    }));
  };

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
        <Dashboard 
          dashboardData={dashboardData} 
          onAcceptNudge={handleAcceptNudge} 
        />
        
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

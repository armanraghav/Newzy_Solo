import React, { useState } from 'react';
import './App.css';

const NewzyApp = () => {
  const [text, setText] = useState('');
  const [category, setCategory] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleSubmit = async () => {
    if (!text.trim()) return;
    
    setLoading(true);
    setCategory(null);
    setError(null);
    
    try {
      const response = await fetch('http://localhost:8000/predict', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ text }),
      });
      
      if (!response.ok) {
        throw new Error('Failed to classify text');
      }
      
      const data = await response.json();
      setCategory(data.category);
    } catch (err) {
      setError('Failed to classify text. Please try again.');
      console.error('API error:', err);
    }
    
    setLoading(false);
  };

  return (
    <div className="app-container">
      {/* Background image container */}
      <div className="background-image">
        <img 
          src="/top-view-old-french-newspaper-pieces.jpg" 
          alt="Vintage newspaper background with scattered French newspaper pieces in sepia tones"
        />
        <div className="background-overlay"></div>
      </div>
      
      {/* Main content */}
      <div className="app-content">
        <header className="header">
          <h1 className="header-title">NEWZY</h1>
          <p className="header-subtitle">Intelligent News Classification</p>
        </header>

        <div className="input-container">
          <textarea
            className="text-input"
            placeholder="Paste your news article here..."
            value={text}
            onChange={(e) => setText(e.target.value)}
            rows={6}
          />
          
          <button
            className={`classify-button ${loading ? 'loading' : ''} ${!text.trim() ? 'disabled' : ''}`}
            onClick={handleSubmit}
            disabled={loading || !text.trim()}
          >
            {loading ? (
              <>
                <span className="spinner"></span>
                CLASSIFYING...
              </>
            ) : (
              'CLASSIFY ARTICLE'
            )}
          </button>
        </div>

        {(category || error) && (
          <div className={`result-container ${error ? 'error' : ''}`}>
            {error ? (
              <p className="error-message">{error}</p>
            ) : (
              <>
                <h3 className="result-title">Classification Result</h3>
                <p className="result-category">{category}</p>
              </>
            )}
          </div>
        )}

        <footer className="footer">
          <p>Project Created By Arman Singh Raghav</p>
        </footer>
      </div>
    </div>
  );
};

export default NewzyApp;
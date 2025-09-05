import React from 'react';
import '../styles/ResultDisplay.css';

const ResultDisplay = ({ category, error }) => {
  if (!category && !error) return null;

  return (
    <div className="result-display">
      {error ? (
        <p className="error-message">{error}</p>
      ) : (
        <p className="result-text">
          Category: <span className="result-category">{category}</span>
        </p>
      )}
    </div>
  );
};

export default ResultDisplay;
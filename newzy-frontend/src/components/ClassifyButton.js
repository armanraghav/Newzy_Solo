import React from 'react';
import '../styles/ClassifyButton.css';

const ClassifyButton = ({ onClick, loading, disabled }) => {
  return (
    <button
      className={`classify-button ${disabled ? 'disabled' : ''}`}
      onClick={onClick}
      disabled={disabled}
    >
      {loading ? 'Classifying...' : 'Classify'}
    </button>
  );
};

export default ClassifyButton;
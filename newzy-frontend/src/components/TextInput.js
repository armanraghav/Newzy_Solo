import React from 'react';
import '../styles/TextInput.css';

const TextInput = ({ value, onChange, placeholder }) => {
  return (
    <textarea
      className="text-input"
      placeholder={placeholder}
      value={value}
      onChange={(e) => onChange(e.target.value)}
      rows={8}
    />
  );
};

export default TextInput;
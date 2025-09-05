import React from 'react';
import '../styles/Header.css';

const Header = () => {
  return (
    <header className="header">
      <h1 className="header-title">Newzy</h1>
      <p className="header-subtitle">Your minimalistic news classifier</p>
    </header>
  );
};

export default Header;
// /src/components/settings/DarkModeToggle.js
import React, { useContext } from 'react';
import { DarkMode } from './DarkMode';

const DarkModeToggle = () => {
  const { isDarkMode, toggleDarkMode } = useContext(DarkMode);

  return (
    <button onClick={toggleDarkMode} style={{ padding: '10px', cursor: 'pointer' }}>
      {isDarkMode ? '☀️ Light Mode' : '🌙 Dark Mode'}
    </button>
  );
};

export default DarkModeToggle;
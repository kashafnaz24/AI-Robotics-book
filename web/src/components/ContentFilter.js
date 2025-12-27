import React, { useState } from 'react';
import './ContentFilter.css';

const ContentFilter = ({ onFilterChange }) => {
  const [selectedLevel, setSelectedLevel] = useState('all');
  const [selectedCategory, setSelectedCategory] = useState('all');
  const [searchTerm, setSearchTerm] = useState('');

  const levels = [
    { value: 'all', label: 'All Levels' },
    { value: 'foundational', label: 'Foundational' },
    { value: 'intermediate', label: 'Intermediate' },
    { value: 'advanced', label: 'Advanced' }
  ];

  const categories = [
    { value: 'all', label: 'All Categories' },
    { value: 'theory', label: 'Theory' },
    { value: 'simulation', label: 'Simulation' },
    { value: 'implementation', label: 'Implementation' },
    { value: 'ai-integration', label: 'AI Integration' }
  ];

  const handleFilterChange = () => {
    onFilterChange({
      level: selectedLevel === 'all' ? null : selectedLevel,
      category: selectedCategory === 'all' ? null : selectedCategory,
      searchTerm: searchTerm.trim() || null
    });
  };

  const handleReset = () => {
    setSelectedLevel('all');
    setSelectedCategory('all');
    setSearchTerm('');
    onFilterChange({
      level: null,
      category: null,
      searchTerm: null
    });
  };

  return (
    <div className="content-filter">
      <div className="filter-section">
        <label htmlFor="level-select">Level:</label>
        <select
          id="level-select"
          value={selectedLevel}
          onChange={(e) => setSelectedLevel(e.target.value)}
          onBlur={handleFilterChange}
        >
          {levels.map(level => (
            <option key={level.value} value={level.value}>
              {level.label}
            </option>
          ))}
        </select>
      </div>

      <div className="filter-section">
        <label htmlFor="category-select">Category:</label>
        <select
          id="category-select"
          value={selectedCategory}
          onChange={(e) => setSelectedCategory(e.target.value)}
          onBlur={handleFilterChange}
        >
          {categories.map(category => (
            <option key={category.value} value={category.value}>
              {category.label}
            </option>
          ))}
        </select>
      </div>

      <div className="filter-section">
        <label htmlFor="search-input">Search:</label>
        <input
          id="search-input"
          type="text"
          placeholder="Search content..."
          value={searchTerm}
          onChange={(e) => setSearchTerm(e.target.value)}
          onBlur={handleFilterChange}
        />
      </div>

      <button className="reset-button" onClick={handleReset}>
        Reset Filters
      </button>
    </div>
  );
};

export default ContentFilter;
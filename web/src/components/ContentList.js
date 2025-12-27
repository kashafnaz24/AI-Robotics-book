import React, { useState } from 'react';
import ContentFilter from './ContentFilter';
import ProgressTracker from './ProgressTracker';
import { mockContent } from '../data/mockContent';
import './ContentList.css';

const ContentList = () => {
  const [filteredContent, setFilteredContent] = useState(mockContent);

  const handleFilterChange = (filters) => {
    let result = mockContent;

    if (filters.level) {
      result = result.filter(item => item.level === filters.level);
    }

    if (filters.category) {
      result = result.filter(item => item.category === filters.category);
    }

    if (filters.searchTerm) {
      const term = filters.searchTerm.toLowerCase();
      result = result.filter(item =>
        item.title.toLowerCase().includes(term) ||
        item.content.toLowerCase().includes(term)
      );
    }

    setFilteredContent(result);
  };

  const getLevelColor = (level) => {
    switch (level) {
      case 'foundational':
        return '#28a745'; // green
      case 'intermediate':
        return '#ffc107'; // yellow
      case 'advanced':
        return '#dc3545'; // red
      default:
        return '#6c757d'; // gray
    }
  };

  const getCategoryLabel = (category) => {
    switch (category) {
      case 'theory':
        return 'Theory';
      case 'simulation':
        return 'Simulation';
      case 'implementation':
        return 'Implementation';
      case 'ai-integration':
        return 'AI Integration';
      default:
        return category;
    }
  };

  return (
    <div className="content-list-container">
      <h2>Robotics Textbook Content</h2>

      <div className="sidebar-layout">
        <div className="main-content">
          <ContentFilter onFilterChange={handleFilterChange} />

          <div className="content-grid">
            {filteredContent.length > 0 ? (
              filteredContent.map(item => (
                <div key={item.id} className="content-card">
                  <div className="content-header">
                    <h3>{item.title}</h3>
                    <span
                      className="level-badge"
                      style={{ backgroundColor: getLevelColor(item.level) }}
                    >
                      {item.level}
                    </span>
                  </div>

                  <div className="content-meta">
                    <span className="category-tag">
                      {getCategoryLabel(item.category)}
                    </span>
                    <span className="duration">
                      ~{item.duration_estimate} min
                    </span>
                  </div>

                  <p className="content-preview">
                    {item.content.substring(0, 150)}...
                  </p>

                  <div className="content-details">
                    <div className="learning-objectives">
                      <h4>Learning Objectives:</h4>
                      <ul>
                        {item.learning_objectives.slice(0, 2).map((obj, index) => (
                          <li key={index}>{obj}</li>
                        ))}
                      </ul>
                    </div>

                    {item.prerequisites.length > 0 && (
                      <div className="prerequisites">
                        <h4>Prerequisites:</h4>
                        <ul>
                          {item.prerequisites.slice(0, 3).map((prereq, index) => (
                            <li key={index}>Content ID: {prereq}</li>
                          ))}
                        </ul>
                      </div>
                    )}
                  </div>
                </div>
              ))
            ) : (
              <div className="no-results">
                <p>No content matches your filters. Try adjusting your criteria.</p>
              </div>
            )}
          </div>

          {filteredContent.length > 0 && (
            <div className="results-summary">
              Showing {filteredContent.length} of {mockContent.length} content items
            </div>
          )}
        </div>

        <div className="sidebar">
          <ProgressTracker />
        </div>
      </div>
    </div>
  );
};

export default ContentList;
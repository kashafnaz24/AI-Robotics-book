import React, { useState, useEffect } from 'react';
import api from '../services/api';
import './ProgressTracker.css';

const ProgressTracker = ({ userId = 'user-123' }) => {
  const [userProgress, setUserProgress] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  // Load user progress from backend
  useEffect(() => {
    const loadProgress = async () => {
      try {
        setLoading(true);
        const progress = await api.getUserProgress(userId);
        setUserProgress(progress);
        setError(null);
      } catch (err) {
        console.error('Error loading user progress:', err);
        setError('Failed to load progress data');
        // Initialize with default values on error
        setUserProgress({
          id: userId,
          user_id: userId,
          completed_content: [],
          completed_simulations: [],
          ai_interactions: [],
          current_level: 'foundational',
          progress_percentage: 0,
          last_accessed: new Date().toISOString()
        });
      } finally {
        setLoading(false);
      }
    };

    loadProgress();
  }, [userId]);

  // Update progress in backend
  const updateProgress = async (contentId) => {
    if (!userProgress || userProgress.completed_content.includes(contentId)) {
      return;
    }

    try {
      // Update progress in backend
      await api.updateUserProgress(userId, contentId, 'completed');

      // Update local state
      const updatedProgress = {
        ...userProgress,
        completed_content: [...userProgress.completed_content, contentId],
        progress_percentage: Math.min(100, userProgress.progress_percentage + 5)
      };
      setUserProgress(updatedProgress);
    } catch (err) {
      console.error('Error updating progress:', err);
      setError('Failed to update progress');
    }
  };

  // Calculate progress by level
  const getProgressByLevel = () => {
    if (!userProgress) return { foundational: 0, intermediate: 0, advanced: 0 };

    const levels = {
      foundational: 0,
      intermediate: 0,
      advanced: 0
    };

    // This would be calculated based on actual content completion
    // For this example, we'll simulate it based on completed content
    userProgress.completed_content.forEach(contentId => {
      // In a real app, we'd look up the level from the content metadata
      // For simulation, we'll assign levels based on content ID
      if (['1', '3', '7'].includes(contentId)) levels.foundational += 1;
      if (['2', '5'].includes(contentId)) levels.intermediate += 1;
      if (['4', '6', '8'].includes(contentId)) levels.advanced += 1;
    });

    // Normalize to percentage (assuming 3 foundational, 2 intermediate, 3 advanced total)
    return {
      foundational: Math.min(100, Math.round((levels.foundational / 3) * 100)),
      intermediate: Math.min(100, Math.round((levels.intermediate / 2) * 100)),
      advanced: Math.min(100, Math.round((levels.advanced / 3) * 100))
    };
  };

  const progressByLevel = getProgressByLevel();

  if (loading) {
    return (
      <div className="progress-tracker">
        <h3>Your Learning Progress</h3>
        <p>Loading progress data...</p>
      </div>
    );
  }

  return (
    <div className="progress-tracker">
      <h3>Your Learning Progress</h3>

      {error && (
        <div className="error-message">
          <p>Error: {error}</p>
        </div>
      )}

      <div className="overall-progress">
        <div className="progress-bar">
          <div
            className="progress-fill"
            style={{ width: `${userProgress?.progress_percentage || 0}%` }}
          ></div>
        </div>
        <div className="progress-text">
          Overall Progress: {userProgress?.progress_percentage || 0}%
        </div>
      </div>

      <div className="level-progress">
        <div className="level-item">
          <span className="level-label">Foundational</span>
          <div className="progress-bar small">
            <div
              className="progress-fill"
              style={{ width: `${progressByLevel.foundational}%` }}
            ></div>
          </div>
          <span className="level-percent">{progressByLevel.foundational}%</span>
        </div>

        <div className="level-item">
          <span className="level-label">Intermediate</span>
          <div className="progress-bar small">
            <div
              className="progress-fill"
              style={{ width: `${progressByLevel.intermediate}%` }}
            ></div>
          </div>
          <span className="level-percent">{progressByLevel.intermediate}%</span>
        </div>

        <div className="level-item">
          <span className="level-label">Advanced</span>
          <div className="progress-bar small">
            <div
              className="progress-fill"
              style={{ width: `${progressByLevel.advanced}%` }}
            ></div>
          </div>
          <span className="level-percent">{progressByLevel.advanced}%</span>
        </div>
      </div>

      <div className="completed-items">
        <h4>Completed Content</h4>
        {userProgress?.completed_content && userProgress.completed_content.length > 0 ? (
          <ul>
            {userProgress.completed_content.map(contentId => (
              <li key={contentId}>Content ID: {contentId}</li>
            ))}
          </ul>
        ) : (
          <p>No content completed yet. Start learning to track your progress!</p>
        )}
      </div>

      <div className="progress-actions">
        <button
          className="mark-complete-btn"
          onClick={() => updateProgress('demo-content')}
        >
          Mark Demo Content as Complete
        </button>
      </div>
    </div>
  );
};

export default ProgressTracker;
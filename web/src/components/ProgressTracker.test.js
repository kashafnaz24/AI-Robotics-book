import React from 'react';
import { render, screen } from '@testing-library/react';
import ProgressTracker from './ProgressTracker';

// Mock the API service to avoid actual network requests during testing
jest.mock('../services/api', () => ({
  getUserProgress: jest.fn(() => Promise.resolve({
    completed_content: ['1', '2'],
    completed_simulations: [],
    ai_interactions: [],
    current_level: 'foundational',
    progress_percentage: 25,
    last_accessed: new Date().toISOString()
  })),
  updateUserProgress: jest.fn(() => Promise.resolve())
}));

describe('ProgressTracker Component', () => {
  test('renders loading state initially', async () => {
    render(<ProgressTracker userId="test-user" />);

    // Initially, we should see loading text
    expect(screen.getByText(/Loading progress data/i)).toBeInTheDocument();
  });

  test('renders progress data after loading', async () => {
    render(<ProgressTracker userId="test-user" />);

    // Wait for the component to update after the mock API call resolves
    expect(await screen.findByText(/Your Learning Progress/i)).toBeInTheDocument();

    // Check for the progress percentage
    expect(screen.getByText(/Overall Progress:/i)).toBeInTheDocument();

    // Check for level progress bars
    expect(screen.getByText(/Foundational/i)).toBeInTheDocument();
    expect(screen.getByText(/Intermediate/i)).toBeInTheDocument();
    expect(screen.getByText(/Advanced/i)).toBeInTheDocument();
  });

  test('displays completed content', async () => {
    render(<ProgressTracker userId="test-user" />);

    // Wait for the component to update after the mock API call resolves
    const completedContentSection = await screen.findByText(/Completed Content/i);
    expect(completedContentSection).toBeInTheDocument();
  });
});
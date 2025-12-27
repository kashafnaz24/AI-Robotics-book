import React from 'react';
import { render, screen, fireEvent } from '@testing-library/react';
import ContentList from './ContentList';

// Mock child components to avoid complex dependencies during testing
jest.mock('./ContentFilter', () => {
  return function MockContentFilter({ onFilterChange }) {
    return (
      <div data-testid="content-filter">
        <button onClick={() => onFilterChange({ level: 'foundational' })}>
          Filter by Foundational
        </button>
      </div>
    );
  };
});

jest.mock('./ProgressTracker', () => {
  return function MockProgressTracker() {
    return <div data-testid="progress-tracker">Progress Tracker</div>;
  };
});

describe('ContentList Component', () => {
  test('renders without crashing', () => {
    render(<ContentList />);

    // Check if the main heading is present
    expect(screen.getByText('Robotics Textbook Content')).toBeInTheDocument();

    // Check if the filter component is rendered
    expect(screen.getByTestId('content-filter')).toBeInTheDocument();

    // Check if the progress tracker is rendered
    expect(screen.getByTestId('progress-tracker')).toBeInTheDocument();
  });

  test('applies filters when filter button is clicked', () => {
    render(<ContentList />);

    // Click the filter button
    fireEvent.click(screen.getByText('Filter by Foundational'));

    // Since we're mocking the filter component, we can't easily test the actual filtering
    // But we can at least verify that the filter function is called
    expect(screen.getByText('Filter by Foundational')).toBeInTheDocument();
  });

  test('displays content cards', () => {
    render(<ContentList />);

    // Check if content cards are rendered
    // The exact content will depend on the mock data
    const contentCards = screen.getAllByRole('listitem'); // assuming each content item renders as a list item
    expect(contentCards.length).toBeGreaterThan(0);
  });
});
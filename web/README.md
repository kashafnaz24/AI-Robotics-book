# AI Robotics Textbook Frontend

This is the React-based frontend for the AI Robotics Textbook, providing an interactive learning platform for robotics and AI concepts.

## Features

- Interactive content browsing with filtering by level and category
- Progress tracking for users to monitor their learning journey
- Responsive design for various screen sizes
- Integration with the backend API for content and user data
- Assessment questions and practical projects

## Project Structure

```
web/
├── public/                 # Static assets
├── src/
│   ├── components/         # React components
│   │   ├── ContentFilter.js    # Content filtering functionality
│   │   ├── ContentList.js      # Main content listing component
│   │   ├── ProgressTracker.js  # User progress tracking
│   │   └── ContentList.css     # Styling for content components
│   ├── services/           # API services
│   │   └── api.js          # API service for backend communication
│   ├── data/               # Mock data for development
│   │   └── mockContent.js  # Sample content data
│   ├── App.js              # Main application component
│   └── index.js            # Entry point
├── package.json            # Dependencies and scripts
└── README.md               # This file
```

## Setup

1. Install dependencies:
```bash
npm install
```

2. Create a `.env` file to configure the backend API URL:
```env
REACT_APP_API_URL=http://localhost:8000/api/v1
```

3. Start the development server:
```bash
npm start
```

The application will be available at `http://localhost:3000`.

## API Integration

The frontend connects to the backend API through the service in `src/services/api.js`. The main endpoints used are:

- `GET /api/v1/content` - Retrieve all content items
- `GET /api/v1/content/search?q={query}[&level={level}]` - Search content
- `GET /api/v1/users/{userId}/progress` - Get user progress
- `POST /api/v1/users/{userId}/progress` - Update user progress
- `POST /api/v1/ai/query` - Query the AI assistant

## Components

### ContentFilter
Allows users to filter content by level (foundational, intermediate, advanced), category, and search terms.

### ContentList
Displays content cards with titles, levels, categories, duration estimates, learning objectives, and prerequisites.

### ProgressTracker
Shows user's learning progress with overall completion percentage and breakdown by level.

### API Service
Handles all communication with the backend API, including error handling and request formatting.

## Development

To add new features:

1. Create new components in the `src/components/` directory
2. Add new API methods to `src/services/api.js` if needed
3. Update the main App.js component to include new functionality
4. Style components using CSS modules or the global styles

## Environment Variables

- `REACT_APP_API_URL`: The base URL for the backend API (default: `http://localhost:8000/api/v1`)

## Available Scripts

- `npm start` - Runs the app in development mode
- `npm test` - Launches the test runner
- `npm run build` - Builds the app for production
- `npm run eject` - Ejects from Create React App (irreversible)

## Testing

The application includes basic unit tests using Jest and React Testing Library. Run tests with:

```bash
npm test
```

## Building for Production

To create a production build:

```bash
npm run build
```

This will create an optimized build in the `build/` directory that can be deployed to a web server.
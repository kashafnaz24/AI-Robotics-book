# AI Robotics Textbook

A comprehensive learning platform for robotics and AI, covering topics from foundational concepts to advanced humanoid control systems.

## Project Structure

```
backend/          # FastAPI backend for AI services and content management
docs/            # Docusaurus documentation site for the textbook
unity/           # Unity project for simulation environments
ros2_packages/   # ROS 2 packages for robotics control
web/             # React frontend for interactive learning
```

## Prerequisites

- Python 3.11+
- Node.js 18+
- ROS 2 Humble Hawksbill (for robotics simulation)
- NVIDIA GPU with CUDA support (for NVIDIA Isaac)

## Setup Instructions

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
```bash
cp ../.env.example .env
# Edit .env with your actual API keys and configuration
```

5. Run the backend:
```bash
cd src
python main.py
```

### Documentation Site Setup

1. Navigate to the docs directory:
```bash
cd docs
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm start
```

### Web Frontend Setup

1. Navigate to the web directory:
```bash
cd web
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm start
```

## API Endpoints

The backend provides the following API endpoints:

- `GET /api/v1/content/{id}` - Retrieve specific textbook content
- `GET /api/v1/content/search?q={query}` - Search textbook content
- `POST /api/v1/ai/query` - Query the AI assistant about robotics topics
- `GET /api/v1/simulations` - List available simulation exercises
- `GET /api/v1/users/{user_id}/progress` - Retrieve user progress
- `GET /api/v1/vlas/{id}` - Retrieve vision-language-action system configuration

## Features

- Comprehensive robotics textbook with interactive content
- Multiple simulation environments (ROS 2, Gazebo, Unity, NVIDIA Isaac)
- AI-powered learning assistance with OpenAI integration
- Vision-Language-Action system integration
- Progress tracking and assessment
- RAG (Retrieval-Augmented Generation) for content search

## Architecture

The system follows a multi-component architecture:

- **Backend**: FastAPI application handling AI services, content management, and user progress
- **Documentation**: Docusaurus-based textbook with search and navigation
- **Frontend**: React application for interactive learning experiences
- **Simulation**: ROS 2 packages and Unity projects for practical exercises
- **AI Services**: OpenAI integration with RAG capabilities using Qdrant# AI-Robotics-book
# AI-Robotics-book
# AI-Robotics-book

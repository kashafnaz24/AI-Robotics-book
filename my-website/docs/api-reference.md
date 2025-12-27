---
sidebar_position: 50
---

# API Reference

This section provides comprehensive documentation for the AI Robotics Textbook API endpoints.

## Base URL

All API endpoints are available under the `/api/v1` path.

## Authentication

Most endpoints require authentication. Include your API key in the request headers:

```
Authorization: Bearer YOUR_API_KEY
```

## Content Endpoints

### GET /content

Retrieve all textbook content items.

**Response:**
```json
[
  {
    "id": "string",
    "title": "string",
    "content": "string",
    "level": "foundational|intermediate|advanced",
    "category": "theory|simulation|implementation|ai-integration",
    "prerequisites": ["string"],
    "related_simulations": ["string"],
    "learning_objectives": ["string"],
    "duration_estimate": "integer",
    "created_at": "datetime",
    "updated_at": "datetime"
  }
]
```

### GET /content/{id}

Retrieve a specific content item by ID.

**Parameters:**
- `id`: Content ID

**Response:**
Single content object as described above.

### GET /content/search

Search content with optional level filtering.

**Query Parameters:**
- `q`: Search query string (required)
- `level`: Optional level filter (foundational, intermediate, advanced)

**Response:**
Array of content objects matching the search criteria.

### POST /content

Create a new content item.

**Request Body:**
Content object as described above.

**Response:**
Created content object with assigned ID.

## Simulation Endpoints

### GET /simulations

List all available simulation exercises.

**Response:**
```json
[
  {
    "id": "string",
    "title": "string",
    "description": "string",
    "platform": "ros2|gazebo|unity|nvidia-isaac",
    "difficulty": "beginner|intermediate|advanced",
    "instructions": "string",
    "code_examples": [
      {
        "language": "string",
        "description": "string",
        "code": "string",
        "explanation": "string"
      }
    ],
    "expected_outcomes": ["string"],
    "prerequisites": ["string"],
    "resources": ["string"],
    "created_at": "datetime",
    "updated_at": "datetime"
  }
]
```

### POST /simulations/{id}/start

Start a simulation session.

**Parameters:**
- `id`: Simulation ID

**Response:**
```json
{
  "session_id": "string",
  "status": "running"
}
```

## User Progress Endpoints

### GET /users/{user_id}/progress

Retrieve user progress information.

**Parameters:**
- `user_id`: User identifier

**Response:**
```json
{
  "id": "string",
  "user_id": "string",
  "completed_content": ["string"],
  "completed_simulations": ["string"],
  "simulation_attempts": [
    {
      "simulation_id": "string",
      "timestamp": "datetime",
      "success": "boolean",
      "duration": "float",
      "score": "float"
    }
  ],
  "ai_interactions": ["object"],
  "current_level": "foundational|intermediate|advanced",
  "progress_percentage": "float",
  "last_accessed": "datetime",
  "created_at": "datetime"
}
```

### POST /users/{user_id}/progress

Update user progress.

**Parameters:**
- `user_id`: User identifier

**Request Body:**
```json
{
  "content_id": "string",
  "status": "completed|in_progress"
}
```

**Response:**
Updated progress object.

## AI Endpoints

### POST /ai/query

Query the AI assistant about robotics content.

**Request Body:**
```json
{
  "query": "string",
  "context": "string",
  "user_id": "string"
}
```

**Response:**
```json
{
  "response": "string",
  "sources": [
    {
      "id": "string",
      "relevance": "float"
    }
  ],
  "confidence": "float"
}
```

## Vision-Language-Action Endpoints

### GET /vlas/{id}

Retrieve a Vision-Language-Action system configuration.

**Parameters:**
- `id`: VLAS system ID

**Response:**
```json
{
  "id": "string",
  "name": "string",
  "description": "string",
  "vision_components": "object",
  "language_components": "object",
  "action_components": "object",
  "integration_points": ["object"],
  "created_at": "datetime",
  "updated_at": "datetime"
}
```

### POST /vlas/{id}/execute

Execute a VLAS system with input data.

**Parameters:**
- `id`: VLAS system ID

**Request Body:**
```json
{
  "input_data": "object",
  "action_type": "string"
}
```

**Response:**
```json
{
  "result": "object",
  "status": "completed"
}
```
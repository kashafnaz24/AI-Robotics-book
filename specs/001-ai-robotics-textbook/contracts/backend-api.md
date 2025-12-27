# Backend API Contract

## Base URL
`/api/v1`

## Endpoints

### AI Chat Interface
- **POST** `/ai/query`
  - Request: `{"query": string, "context": string, "user_id": string}`
  - Response: `{"response": string, "sources": array, "confidence": number}`
  - Purpose: Process natural language queries about robotics content

### Textbook Content
- **GET** `/content/{id}`
  - Response: `{"id": string, "title": string, "content": string, "level": string, "category": string}`
  - Purpose: Retrieve specific textbook content

- **GET** `/content/search`
  - Query: `q={search_term}&level={optional_level_filter}`
  - Response: `{"results": [{"id": string, "title": string, "relevance": number}]}`
  - Purpose: Search textbook content using RAG

### Simulation Management
- **GET** `/simulations`
  - Response: `{"simulations": [{"id": string, "title": string, "platform": string, "difficulty": string}]}`
  - Purpose: List available simulation exercises

- **POST** `/simulations/{id}/start`
  - Response: `{"session_id": string, "status": "running"}`
  - Purpose: Start a simulation session

### User Progress
- **GET** `/users/{id}/progress`
  - Response: `{"completed_content": array, "completed_simulations": array, "current_level": string, "progress_percentage": number}`
  - Purpose: Retrieve user's learning progress

- **POST** `/users/{id}/progress`
  - Request: `{"content_id": string, "status": "completed|in_progress"}`
  - Response: `{"success": boolean}`
  - Purpose: Update user's progress

### Vision-Language-Action Systems
- **GET** `/vlas/{id}`
  - Response: `{"id": string, "name": string, "components": object, "description": string}`
  - Purpose: Retrieve vision-language-action system configuration

- **POST** `/vlas/{id}/execute`
  - Request: `{"input_data": object, "action_type": string}`
  - Response: `{"result": object, "status": string}`
  - Purpose: Execute vision-language-action system with input data
# Data Model: AI Robotics Textbook

## Entities

### TextbookContent
- id: string
- title: string
- content: string (Markdown format)
- level: enum (foundational, intermediate, advanced)
- category: enum (theory, simulation, implementation, ai-integration)
- prerequisites: array of string (IDs of required content)
- related_simulations: array of string (IDs of related simulation exercises)
- created_at: datetime
- updated_at: datetime

### SimulationExercise
- id: string
- title: string
- description: string
- platform: enum (ros2, gazebo, unity, nvidia-isaac)
- difficulty: enum (beginner, intermediate, advanced)
- instructions: string (Markdown format)
- code_examples: array of string
- expected_outcomes: array of string
- created_at: datetime
- updated_at: datetime

### VisionLanguageActionSystem
- id: string
- name: string
- description: string
- vision_components: object (camera specs, detection models, etc.)
- language_components: object (NLP models, understanding capabilities, etc.)
- action_components: object (control systems, actuators, etc.)
- integration_points: array of string (how components connect)
- created_at: datetime
- updated_at: datetime

### UserProgress
- id: string
- user_id: string
- completed_content: array of string (IDs of completed content)
- completed_simulations: array of string (IDs of completed simulations)
- ai_interactions: array of object (questions asked, responses received)
- current_level: enum (foundational, intermediate, advanced)
- progress_percentage: number
- last_accessed: datetime
- created_at: datetime

### AIInteraction
- id: string
- user_query: string
- ai_response: string
- context: object (current textbook section, user progress, etc.)
- feedback: object (user rating, helpfulness, etc.)
- timestamp: datetime
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Qdrant Configuration
QDRANT_HOST = os.getenv("QDRANT_HOST", "localhost")
QDRANT_PORT = int(os.getenv("QDRANT_PORT", 6333))
QDRANT_API_KEY = os.getenv("QDRANT_API_KEY", None)
QDRANT_COLLECTION_NAME = os.getenv("QDRANT_COLLECTION_NAME", "textbook_content")

# OpenAI Configuration
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-3.5-turbo")

# Database Configuration
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./textbook.db")

# Application Configuration
DEBUG = os.getenv("DEBUG", "False").lower() == "true"
PROJECT_NAME = "AI Robotics Textbook Backend"
VERSION = "0.1.0"
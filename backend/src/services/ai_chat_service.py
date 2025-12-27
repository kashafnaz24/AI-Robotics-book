from typing import Dict, Any, List
import openai
from src.config import OPENAI_API_KEY, OPENAI_MODEL
from src.services.rag_service import RAGService


class AIChatService:
    def __init__(self):
        # Set the OpenAI API key
        openai.api_key = OPENAI_API_KEY
        self.rag_service = RAGService()

    async def query(self, user_query: str, context: str = None) -> Dict[str, Any]:
        """Process natural language queries about robotics content"""
        # First, search for relevant content using RAG
        search_results = await self.rag_service.search_content(user_query, limit=5)

        # Prepare context from search results
        context_text = ""
        sources = []
        for result in search_results:
            context_text += f"\n\n{result['content']}"
            sources.append({
                "id": result['id'],
                "relevance": result['relevance']
            })

        # Prepare the prompt for the AI
        system_message = f"""
        You are an AI assistant for the AI Robotics Textbook. Your role is to help students understand robotics concepts,
        explain complex topics, and provide guidance on robotics implementations. Use the following context from the textbook
        to answer the user's question. If the context doesn't contain the information needed to answer the question,
        acknowledge this and provide general information about robotics if possible.

        Context: {context_text}
        """

        messages = [
            {"role": "system", "content": system_message},
            {"role": "user", "content": user_query}
        ]

        if context:
            messages.append({"role": "user", "content": f"Additional context: {context}"})

        try:
            # Call the OpenAI API
            response = openai.ChatCompletion.create(
                model=OPENAI_MODEL,
                messages=messages,
                temperature=0.7,
                max_tokens=500
            )

            ai_response = response.choices[0].message.content
            confidence = min(1.0, len(search_results) * 0.2)  # Simple confidence based on number of sources

            return {
                "response": ai_response,
                "sources": sources,
                "confidence": confidence
            }
        except Exception as e:
            return {
                "response": f"Sorry, I encountered an error processing your request: {str(e)}",
                "sources": [],
                "confidence": 0.0
            }

    async def generate_explanation(self, topic: str, difficulty: str = "intermediate") -> str:
        """Generate an explanation for a specific robotics topic"""
        query = f"Explain {topic} in robotics at a {difficulty} level"
        result = await self.query(query)
        return result["response"]
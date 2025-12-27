from typing import List, Optional
from src.models.textbook_content import TextbookContent
from src.services.rag_service import RAGService


class ContentService:
    def __init__(self):
        # In a real implementation, this would connect to a database
        self.contents: List[TextbookContent] = []
        self.rag_service = RAGService()

    async def create_content(self, content: TextbookContent) -> TextbookContent:
        """Create a new textbook content entry"""
        self.contents.append(content)
        # Add content to RAG service for semantic search
        await self.rag_service.add_content(
            content_id=content.id,
            content_text=content.content,
            metadata={
                "title": content.title,
                "level": content.level,
                "category": content.category
            }
        )
        return content

    async def get_content_by_id(self, content_id: str) -> Optional[TextbookContent]:
        """Retrieve a specific content by ID"""
        for content in self.contents:
            if content.id == content_id:
                return content
        return None

    async def get_contents_by_level(self, level: str) -> List[TextbookContent]:
        """Retrieve contents by level (foundational, intermediate, advanced)"""
        return [content for content in self.contents if content.level == level]

    async def search_contents(self, query: str) -> List[TextbookContent]:
        """Search contents based on query"""
        # This would typically use a more sophisticated search in a real implementation
        results = []
        for content in self.contents:
            if query.lower() in content.title.lower() or query.lower() in content.content.lower():
                results.append(content)
        return results

    async def update_content(self, content_id: str, updated_content: TextbookContent) -> Optional[TextbookContent]:
        """Update an existing content"""
        for i, content in enumerate(self.contents):
            if content.id == content_id:
                self.contents[i] = updated_content
                return updated_content
        return None

    async def delete_content(self, content_id: str) -> bool:
        """Delete a content by ID"""
        for i, content in enumerate(self.contents):
            if content.id == content_id:
                del self.contents[i]
                # Remove content from RAG service
                await self.rag_service.delete_content(content_id)
                return True
        return False
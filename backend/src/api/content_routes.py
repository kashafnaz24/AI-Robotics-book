from fastapi import APIRouter, HTTPException, Query
from typing import List
from src.models.textbook_content import TextbookContent
from src.services.content_service import ContentService
from src.services.rag_service import RAGService

router = APIRouter()
content_service = ContentService()
rag_service = RAGService()


@router.get("/content/{id}", response_model=TextbookContent)
async def get_content(id: str):
    """Retrieve specific textbook content"""
    content = await content_service.get_content_by_id(id)
    if not content:
        raise HTTPException(status_code=404, detail="Content not found")
    return content


@router.get("/content/search", response_model=List[TextbookContent])
async def search_content(
    q: str = Query(..., description="Search query"),
    level: str = Query(None, description="Optional level filter")
):
    """Search textbook content using RAG"""
    # Use RAG service for semantic search
    rag_results = await rag_service.search_content(q)

    # Extract content IDs from RAG results
    content_ids = [result["id"] for result in rag_results]

    # Get full content objects from content service
    results = []
    for content_id in content_ids:
        content = await content_service.get_content_by_id(content_id)
        if content:
            # Apply level filter if specified
            if level and content.level != level:
                continue
            results.append(content)

    return results


@router.post("/content", response_model=TextbookContent)
async def create_content(content: TextbookContent):
    """Create new textbook content"""
    return await content_service.create_content(content)


@router.put("/content/{id}", response_model=TextbookContent)
async def update_content(id: str, content: TextbookContent):
    """Update existing textbook content"""
    updated_content = await content_service.update_content(id, content)
    if not updated_content:
        raise HTTPException(status_code=404, detail="Content not found")
    return updated_content


@router.delete("/content/{id}")
async def delete_content(id: str):
    """Delete textbook content"""
    success = await content_service.delete_content(id)
    if not success:
        raise HTTPException(status_code=404, detail="Content not found")
    return {"message": "Content deleted successfully"}
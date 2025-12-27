from typing import List, Dict, Any
from qdrant_client import QdrantClient
from qdrant_client.http import models
from src.config import QDRANT_HOST, QDRANT_PORT, QDRANT_API_KEY, QDRANT_COLLECTION_NAME
import uuid


class RAGService:
    def __init__(self):
        # Initialize Qdrant client
        if QDRANT_API_KEY:
            self.client = QdrantClient(
                host=QDRANT_HOST,
                port=QDRANT_PORT,
                api_key=QDRANT_API_KEY
            )
        else:
            self.client = QdrantClient(
                host=QDRANT_HOST,
                port=QDRANT_PORT
            )

        self.collection_name = QDRANT_COLLECTION_NAME
        self._init_collection()

    def _init_collection(self):
        """Initialize the Qdrant collection if it doesn't exist"""
        try:
            # Check if collection exists
            self.client.get_collection(self.collection_name)
        except:
            # Create collection if it doesn't exist
            self.client.create_collection(
                collection_name=self.collection_name,
                vectors_config=models.VectorParams(size=384, distance=models.Distance.COSINE)
            )

    async def add_content(self, content_id: str, content_text: str, metadata: Dict[str, Any] = None):
        """Add content to the vector store"""
        from sentence_transformers import SentenceTransformer
        import numpy as np

        # Load pre-trained sentence transformer model for embedding
        model = SentenceTransformer('all-MiniLM-L6-v2')
        embedding = model.encode([content_text])[0]

        # Upsert the content to Qdrant
        self.client.upsert(
            collection_name=self.collection_name,
            points=[
                models.PointStruct(
                    id=uuid.uuid4().int,
                    vector=embedding.tolist(),
                    payload={
                        "content_id": content_id,
                        "content_text": content_text,
                        **(metadata or {})
                    }
                )
            ]
        )

    async def search_content(self, query: str, limit: int = 10) -> List[Dict[str, Any]]:
        """Search for relevant content using vector similarity"""
        from sentence_transformers import SentenceTransformer
        import numpy as np

        # Load pre-trained sentence transformer model for embedding
        model = SentenceTransformer('all-MiniLM-L6-v2')
        query_embedding = model.encode([query])[0]

        # Search in Qdrant
        search_results = self.client.search(
            collection_name=self.collection_name,
            query_vector=query_embedding.tolist(),
            limit=limit
        )

        results = []
        for result in search_results:
            results.append({
                "id": result.payload.get("content_id"),
                "content": result.payload.get("content_text"),
                "relevance": result.score,
                "metadata": {k: v for k, v in result.payload.items() if k not in ["content_id", "content_text"]}
            })

        return results

    async def delete_content(self, content_id: str):
        """Remove content from the vector store by content_id"""
        # Get all points with the specified content_id
        points = self.client.scroll(
            collection_name=self.collection_name,
            scroll_filter=models.Filter(
                must=[
                    models.FieldCondition(
                        key="content_id",
                        match=models.MatchValue(value=content_id)
                    )
                ]
            ),
            limit=1000  # Assuming no more than 1000 points per content_id
        )

        # Extract point IDs and delete them
        point_ids = [point.id for point in points[0]]
        if point_ids:
            self.client.delete(
                collection_name=self.collection_name,
                points_selector=models.PointIdsList(
                    points=point_ids
                )
            )
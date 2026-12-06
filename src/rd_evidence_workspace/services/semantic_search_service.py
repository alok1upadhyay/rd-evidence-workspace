from sqlalchemy.ext.asyncio import AsyncSession

from rd_evidence_workspace.repositories import (
    semantic_search_repository,
)
from rd_evidence_workspace.services.embedding_service import (
    embed_texts,
)


async def search_chunks(
    db: AsyncSession,
    query: str,
    limit: int = 5,
) -> list[dict]:
    if not query or not query.strip():
        raise ValueError("Search query cannot be empty")

    if not 1 <= limit <= 100:
        raise ValueError("Limit must be between 1 and 100")

    query_embedding = embed_texts([query.strip()])[0]

    rows = await semantic_search_repository.search_similar_chunks(
        db,
        query_embedding,
        limit,
    )

    results = []

    for chunk, document_title, distance in rows:
        results.append({
            "chunk_id": chunk.id,
            "document_id": chunk.document_id,
            "document_title": document_title,
            "content": chunk.content,
            "chunk_index": chunk.chunk_index,
            "similarity": round(1.0 - float(distance), 6),
        })

    return results

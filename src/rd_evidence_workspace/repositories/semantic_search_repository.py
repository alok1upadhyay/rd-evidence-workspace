from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from rd_evidence_workspace.db.models import Document, DocumentChunk


async def search_similar_chunks(
    db: AsyncSession,
    embedding: list[float],
    limit: int = 5,
) -> list[tuple[DocumentChunk, str, float]]:
    if len(embedding) != 384:
        raise ValueError("Query embedding must contain 384 dimensions")

    if not 1 <= limit <= 100:
        raise ValueError("Limit must be between 1 and 100")

    distance = DocumentChunk.embedding.cosine_distance(
        embedding
    ).label("distance")

    statement = (
        select(DocumentChunk, Document.title, distance)
        .join(
            Document,
            Document.id == DocumentChunk.document_id,
        )
        .where(DocumentChunk.embedding.is_not(None))
        .order_by(distance.asc())
        .limit(limit)
    )

    result = await db.execute(statement)
    return list(result.all())

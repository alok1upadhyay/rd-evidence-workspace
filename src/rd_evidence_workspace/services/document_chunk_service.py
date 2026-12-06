from sqlalchemy.ext.asyncio import AsyncSession

from rd_evidence_workspace.db.models import DocumentChunk
from rd_evidence_workspace.repositories import document_chunk_repository


async def create_chunks(
    db: AsyncSession,
    document_id: int,
    chunks: list[str],
    embeddings: list[list[float]] | None = None,
) -> list[DocumentChunk]:

    return await document_chunk_repository.create_chunks(
        db,
        document_id,
        chunks,
        embeddings,
    )


async def get_chunks_by_document_id(
    db: AsyncSession,
    document_id: int,
) -> list[DocumentChunk]:

    return await document_chunk_repository.get_chunks_by_document_id(
        db,
        document_id,
    )

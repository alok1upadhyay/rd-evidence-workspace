from sqlalchemy import delete, select
from sqlalchemy.ext.asyncio import AsyncSession

from rd_evidence_workspace.db.models import DocumentChunk


async def create_chunks(
    db: AsyncSession,
    document_id: int,
    chunks: list[str],
    embeddings: list[list[float]] | None = None,
) -> list[DocumentChunk]:

    if embeddings is not None and len(embeddings) != len(chunks):
        raise ValueError("Chunks and embeddings count must match")

    db_chunks = [
        DocumentChunk(
            document_id=document_id,
            content=content,
            chunk_index=index,
            embedding=embeddings[index] if embeddings is not None else None,
        )
        for index, content in enumerate(chunks)
    ]

    db.add_all(db_chunks)
    await db.flush()

    return db_chunks


async def get_chunks_by_document_id(
    db: AsyncSession,
    document_id: int,
) -> list[DocumentChunk]:

    result = await db.execute(
        select(DocumentChunk)
        .where(DocumentChunk.document_id == document_id)
        .order_by(DocumentChunk.chunk_index)
    )

    return list(result.scalars().all())


async def delete_chunks_by_document_id(
    db: AsyncSession,
    document_id: int,
) -> None:

    await db.execute(
        delete(DocumentChunk).where(
            DocumentChunk.document_id == document_id
        )
    )

import asyncio

from sqlalchemy.ext.asyncio import AsyncSession

from rd_evidence_workspace.db.models import Document
from rd_evidence_workspace.repositories import (
    document_repository,
    document_chunk_repository,
)
from rd_evidence_workspace.services import (
    document_chunk_service,
    embedding_service,
)
from rd_evidence_workspace.services.text_chunking_service import chunk_text


async def generate_chunk_embeddings(
    chunks: list[str],
) -> list[list[float]]:

    if not chunks:
        return []

    return await asyncio.to_thread(
        embedding_service.embed_texts,
        chunks,
    )


async def ingest_document(
    db: AsyncSession,
    title: str,
    content: str,
) -> Document:

    try:
        document = await document_repository.create_document(
            db, title, content
        )

        chunks = chunk_text(content)
        embeddings = await generate_chunk_embeddings(chunks)

        await document_chunk_service.create_chunks(
            db,
            document.id,
            chunks,
            embeddings,
        )

        await db.commit()
        await db.refresh(document)

        return document

    except Exception:
        await db.rollback()
        raise


async def get_documents(db: AsyncSession) -> list[Document]:
    return await document_repository.get_documents(db)


async def get_document(
    db: AsyncSession,
    document_id: int,
) -> Document | None:

    return await document_repository.get_document(
        db, document_id
    )


async def update_document(
    db: AsyncSession,
    document_id: int,
    title: str,
    content: str,
) -> Document | None:

    try:
        document = await document_repository.update_document(
            db, document_id, title, content
        )

        if document is None:
            return None

        chunks = chunk_text(content)
        embeddings = await generate_chunk_embeddings(chunks)

        await document_chunk_repository.delete_chunks_by_document_id(
            db, document_id
        )

        await document_chunk_service.create_chunks(
            db,
            document_id,
            chunks,
            embeddings,
        )

        await db.commit()
        await db.refresh(document)

        return document

    except Exception:
        await db.rollback()
        raise


async def delete_document(
    db: AsyncSession,
    document_id: int,
) -> bool:

    try:
        deleted = await document_repository.delete_document(
            db, document_id
        )

        if not deleted:
            return False

        await db.commit()
        return True

    except Exception:
        await db.rollback()
        raise

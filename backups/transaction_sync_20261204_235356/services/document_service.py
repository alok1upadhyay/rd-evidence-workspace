
from sqlalchemy.ext.asyncio import AsyncSession

from rd_evidence_workspace.db.models import Document
from rd_evidence_workspace.repositories import document_repository
from rd_evidence_workspace.services import document_chunk_service
from rd_evidence_workspace.services.text_chunking_service import chunk_text


async def ingest_document(
    db: AsyncSession,
    title: str,
    content: str,
) -> Document:
    try:
        # 1. Create document without committing
        document = await document_repository.create_document(
            db, title, content
        )

        # 2. Split extracted text into chunks
        chunks = chunk_text(content)

        # 3. Save chunks against the generated document ID
        await document_chunk_service.create_chunks(
            db,
            document.id,
            chunks,
        )

        # 4. Commit document and chunks together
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
    return await document_repository.update_document(
        db, document_id, title, content
    )


async def delete_document(
    db: AsyncSession,
    document_id: int,
) -> bool:
    return await document_repository.delete_document(
        db, document_id
    )

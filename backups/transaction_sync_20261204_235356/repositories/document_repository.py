from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from rd_evidence_workspace.db.models import Document


async def create_document(
    db: AsyncSession,
    title: str,
    content: str,
) -> Document:
    document = Document(title=title, content=content)

    db.add(document)
    await db.flush()

    return document


async def get_documents(db: AsyncSession) -> list[Document]:
    result = await db.execute(
        select(Document).order_by(Document.created_at.desc())
    )
    return list(result.scalars().all())


async def get_document(
    db: AsyncSession,
    document_id: int,
) -> Document | None:
    result = await db.execute(
        select(Document).where(Document.id == document_id)
    )
    return result.scalar_one_or_none()

async def update_document(
    db: AsyncSession,
    document_id: int,
    title: str,
    content: str,
) -> Document | None:
    document = await db.get(Document, document_id)

    if document is None:
        return None

    document.title = title
    document.content = content

    await db.commit()
    await db.refresh(document)

    return document


async def delete_document(
    db: AsyncSession,
    document_id: int,
) -> bool:
    document = await db.get(Document, document_id)

    if document is None:
        return False

    await db.delete(document)
    await db.commit()

    return True


from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from rd_evidence_workspace.services import document_chunk_service

from rd_evidence_workspace.api.schemas import (
    DocumentCreate,
    DocumentResponse,
    DocumentUpdate,
    DocumentChunkResponse
)
from rd_evidence_workspace.db.session import get_db
from rd_evidence_workspace.services import document_service


router = APIRouter(prefix="/documents", tags=["Documents"])


@router.post(
    "",
    response_model=DocumentResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_document(
    payload: DocumentCreate,
    db: AsyncSession = Depends(get_db),
):
    return await document_service.ingest_document(
    db,
    payload.title,
    payload.content,
)


@router.get("", response_model=list[DocumentResponse])
async def get_documents(
    db: AsyncSession = Depends(get_db),
):
    return await document_service.get_documents(db)


@router.get("/{document_id}", response_model=DocumentResponse)
async def get_document(
    document_id: int,
    db: AsyncSession = Depends(get_db),
):
    document = await document_service.get_document(db, document_id)

    if document is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found",
        )

    return document


@router.put("/{document_id}", response_model=DocumentResponse)
async def update_document(
    document_id: int,
    payload: DocumentUpdate,
    db: AsyncSession = Depends(get_db),
):
    document = await document_service.update_document(
        db,
        document_id,
        payload.title,
        payload.content,
    )

    if document is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found",
        )

    return document


@router.delete("/{document_id}")
async def delete_document(
    document_id: int,
    db: AsyncSession = Depends(get_db),
):
    deleted = await document_service.delete_document(db, document_id)

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found",
        )

    return {"message": "Document deleted successfully"}


@router.get(
    "/{document_id}/chunks",
    response_model=list[DocumentChunkResponse],
)
async def get_document_chunks(
    document_id: int,
    db: AsyncSession = Depends(get_db),
):
    document = await document_service.get_document(
        db, document_id
    )

    if document is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found",
        )

    return await document_chunk_service.get_chunks_by_document_id(
        db, document_id
    )
from fastapi import APIRouter, Depends, File, UploadFile, status
from sqlalchemy.ext.asyncio import AsyncSession

from rd_evidence_workspace.api.schemas import DocumentResponse
from rd_evidence_workspace.db.session import get_db
from rd_evidence_workspace.services import document_service
from rd_evidence_workspace.services.file_extraction_service import extract_text


router = APIRouter(prefix="/upload", tags=["Upload"])


@router.post(
    "",
    response_model=DocumentResponse,
    status_code=status.HTTP_201_CREATED,
)
async def upload_document(
    file: UploadFile = File(...),
    db: AsyncSession = Depends(get_db),
):
    extracted_text = await extract_text(file)

    title = file.filename or "Untitled Document"

    document = await document_service.ingest_document(
        db,
        title,
        extracted_text,
    )

    return document
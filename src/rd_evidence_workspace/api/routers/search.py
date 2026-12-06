from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from rd_evidence_workspace.api.schemas import (
    SearchRequest,
    SearchResponse,
)
from rd_evidence_workspace.db.session import get_db
from rd_evidence_workspace.services import semantic_search_service


router = APIRouter(tags=["Semantic Search"])


@router.post(
    "/search",
    response_model=SearchResponse,
    summary="Search document chunks semantically",
)
async def semantic_search(
    payload: SearchRequest,
    db: AsyncSession = Depends(get_db),
):
    results = await semantic_search_service.search_chunks(
        db,
        payload.query,
        payload.limit,
    )

    return {
        "query": payload.query,
        "total_results": len(results),
        "results": results,
    }

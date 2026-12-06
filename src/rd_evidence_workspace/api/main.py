
from fastapi import FastAPI, HTTPException
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from rd_evidence_workspace.db.session import engine
from rd_evidence_workspace.api.routers import documents, upload, search


app = FastAPI(
    title="R&D Evidence Workspace",
    description="Enterprise research document intelligence platform",
    version="0.1.0",
)

# Register API routes
app.include_router(documents.router)
app.include_router(upload.router)
app.include_router(search.router)


@app.get("/")
async def root():
    return {
        "application": "R&D Evidence Workspace",
        "version": "0.1.0",
        "status": "running",
    }


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.get("/health/db")
async def database_health():
    try:
        async with engine.connect() as connection:
            await connection.execute(text("SELECT 1"))

        return {"database": "connected", "status": "ok"}

    except SQLAlchemyError:
        raise HTTPException(
            status_code=503,
            detail="Database connection unavailable",
        )

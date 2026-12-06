from datetime import datetime
from pydantic import BaseModel, Field, ConfigDict

class DocumentCreate(BaseModel):
    title: str = Field(min_length=3, max_length=255)
    content: str



class DocumentResponse(BaseModel):
    id: int
    title: str
    content: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)    

class DocumentUpdate(BaseModel):
    title: str = Field(min_length=3, max_length=255)
    content: str    



class DocumentChunkResponse(BaseModel):
    id: int
    document_id: int
    content: str
    chunk_index: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


# Semantic search API schemas

from pydantic import field_validator


class SearchRequest(BaseModel):
    query: str = Field(min_length=1, max_length=2000)
    limit: int = Field(default=5, ge=1, le=100)

    @field_validator("query")
    @classmethod
    def normalize_query(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("Search query cannot be blank")
        return value


class SearchResult(BaseModel):
    chunk_id: int
    document_id: int
    document_title: str
    content: str
    chunk_index: int
    similarity: float


class SearchResponse(BaseModel):
    query: str
    total_results: int
    results: list[SearchResult]

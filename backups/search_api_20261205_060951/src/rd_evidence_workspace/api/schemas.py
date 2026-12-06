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
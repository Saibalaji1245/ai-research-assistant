from pydantic import BaseModel
from datetime import datetime
from typing import Optional
from ..models.document import ProcessingStatus

class DocumentBase(BaseModel):
    name: str

class DocumentCreate(DocumentBase):
    pass

class DocumentResponse(DocumentBase):
    id: int
    upload_timestamp: datetime
    total_pages: int
    total_chunks: int
    status: ProcessingStatus
    category: Optional[str] = None

    class Config:
        from_attributes = True

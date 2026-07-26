from pydantic import BaseModel
from typing import List, Optional

class QuestionRequest(BaseModel):
    question: str
    document_ids: Optional[List[int]] = None

class AnswerResponse(BaseModel):
    answer: str
    sources: List[dict]
    retrieved_context: str

class ComparisonRequest(BaseModel):
    document_ids: List[int]
    comparison_aspects: Optional[List[str]] = None

class SummaryRequest(BaseModel):
    document_id: int

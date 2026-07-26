from fastapi import APIRouter, Depends, HTTPException
from ..schemas.ai import QuestionRequest, AnswerResponse, ComparisonRequest, SummaryRequest
from ..services.ai_service import AIService

router = APIRouter(prefix="/ai", tags=["ai"])
ai_service = AIService()

@router.post("/ask", response_model=AnswerResponse)
async def ask_question(request: QuestionRequest):
    try:
        return ai_service.ask_question(request.question, request.document_ids)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/summarize")
async def summarize_document(request: SummaryRequest):
    try:
        summary = ai_service.summarize_document(request.document_id)
        return {"summary": summary}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/compare")
async def compare_documents(request: ComparisonRequest):
    try:
        comparison = ai_service.compare_documents(request.document_ids)
        return {"comparison": comparison}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

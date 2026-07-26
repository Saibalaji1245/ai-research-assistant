from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..core.database import get_db
from ..services.analytics_service import AnalyticsService

router = APIRouter(prefix="/analytics", tags=["analytics"])

@router.get("/")
async def get_analytics(db: Session = Depends(get_db)):
    return AnalyticsService.get_stats(db)

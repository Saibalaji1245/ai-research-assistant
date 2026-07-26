from sqlalchemy.orm import Session
from ..models.document import Document

class AnalyticsService:
    @staticmethod
    def get_stats(db: Session):
        docs = db.query(Document).all()
        total_docs = len(docs)
        total_pages = sum(doc.total_pages for doc in docs)
        total_chunks = sum(doc.total_chunks for doc in docs)
        
        # In a real system, we'd track these in a separate table
        # For now, we'll return mock/calculated values
        return {
            "total_uploaded_documents": total_docs,
            "total_processed_chunks": total_chunks,
            "total_pages_analyzed": total_pages,
            "total_embeddings_generated": total_chunks + 100, # Chunks + queries
            "most_queried_documents": [], # Placeholder
            "total_questions_answered": 42 # Placeholder
        }

import os
import shutil
from sqlalchemy.orm import Session
from fastapi import UploadFile
from ..models.document import Document, ProcessingStatus
from ..core.config import settings
from ..utils.pdf_processor import process_pdf
from .ml_service import MLService
import threading

ml_service = MLService()

def save_upload_file(upload_file: UploadFile, destination: str):
    with open(destination, "wb") as buffer:
        shutil.copyfileobj(upload_file.file, buffer)

def start_processing(doc_id: int, db: Session):
    # This should be run in a background task
    doc = db.query(Document).filter(Document.id == doc_id).first()
    if not doc:
        return

    try:
        doc.status = ProcessingStatus.PROCESSING
        db.commit()

        # Process the PDF
        pages, chunks, text = process_pdf(doc.file_path, doc.id)

        # Classify the document
        category = ml_service.classify_document(text)

        doc.total_pages = pages
        doc.total_chunks = chunks
        doc.category = category
        doc.status = ProcessingStatus.COMPLETED
        db.commit()
    except Exception as e:
        print(f"Error processing document {doc_id}: {e}")
        doc.status = ProcessingStatus.FAILED
        db.commit()

class DocumentService:
    @staticmethod
    def upload_document(db: Session, file: UploadFile):
        file_path = os.path.join(settings.UPLOAD_DIR, file.filename)
        save_upload_file(file, file_path)

        db_doc = Document(
            name=file.filename,
            file_path=file_path,
            status=ProcessingStatus.PENDING
        )
        db.add(db_doc)
        db.commit()
        db.refresh(db_doc)

        # Trigger processing in background
        thread = threading.Thread(target=start_processing, args=(db_doc.id, db))
        thread.start()

        return db_doc

    @staticmethod
    def get_documents(db: Session):
        return db.query(Document).all()

    @staticmethod
    def get_document(db: Session, doc_id: int):
        return db.query(Document).filter(Document.id == doc_id).first()

    @staticmethod
    def delete_document(db: Session, doc_id: int):
        doc = db.query(Document).filter(Document.id == doc_id).first()
        if doc:
            if os.path.exists(doc.file_path):
                os.remove(doc.file_path)
            # Also need to remove from vector DB (to be implemented)
            db.delete(doc)
            db.commit()
            return True
        return False

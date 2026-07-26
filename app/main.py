from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .api import documents, ai, analytics
from .models import document
from .core.database import engine

# Initialize database
document.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI Research & Knowledge Assistant",
    description="Backend API for managing documents, RAG-based QA, and classification.",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "Welcome to the AI Research & Knowledge Assistant API"}

app.include_router(documents.router)
app.include_router(ai.router)
app.include_router(analytics.router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

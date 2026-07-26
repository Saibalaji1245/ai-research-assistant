import os
from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from ..core.config import settings

def process_pdf(file_path: str, doc_id: int):
    # 1. Text Extraction
    loader = PyPDFLoader(file_path)
    pages = loader.load()
    total_pages = len(pages)

    # 2. Text Chunking
    # Using RecursiveCharacterTextSplitter for intelligent chunking
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=100,
        length_function=len,
    )
    chunks = text_splitter.split_documents(pages)
    
    # Add metadata to chunks
    for chunk in chunks:
        chunk.metadata["doc_id"] = doc_id
        chunk.metadata["source"] = os.path.basename(file_path)

    # 3. Embedding Generation & Vector Database Indexing
    embeddings = OpenAIEmbeddings()
    vector_db = Chroma(
        persist_directory=settings.VECTOR_DB_DIR,
        embedding_function=embeddings,
        collection_name="research_assistant"
    )
    vector_db.add_documents(chunks)
    
    full_text = "\n".join([page.page_content for page in pages])
    
    return total_pages, len(chunks), full_text

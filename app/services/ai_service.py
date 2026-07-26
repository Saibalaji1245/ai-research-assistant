from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import Chroma
from langchain.chains import ConversationalRetrievalChain
from langchain.memory import ConversationBufferMemory
from langchain.prompts import PromptTemplate
from ..core.config import settings
from typing import List, Optional

class AIService:
    def __init__(self):
        self.embeddings = OpenAIEmbeddings()
        self.vector_db = Chroma(
            persist_directory=settings.VECTOR_DB_DIR,
            embedding_function=self.embeddings,
            collection_name="research_assistant"
        )
        self.llm = ChatOpenAI(model_name="gpt-4", temperature=0)
        self.memory = ConversationBufferMemory(
            memory_key="chat_history", return_messages=True, output_key="answer"
        )

    def ask_question(self, question: str, document_ids: Optional[List[int]] = None):
        search_kwargs = {}
        if document_ids:
            search_kwargs["filter"] = {"doc_id": {"$in": document_ids}}

        retriever = self.vector_db.as_retriever(search_kwargs=search_kwargs)
        
        qa_chain = ConversationalRetrievalChain.from_llm(
            llm=self.llm,
            retriever=retriever,
            memory=self.memory,
            return_source_documents=True,
            verbose=True
        )

        result = qa_chain({"question": question})
        
        sources = []
        for doc in result["source_documents"]:
            sources.append({
                "source": doc.metadata.get("source"),
                "page": doc.metadata.get("page"),
                "doc_id": doc.metadata.get("doc_id")
            })

        return {
            "answer": result["answer"],
            "sources": sources,
            "retrieved_context": "\n---\n".join([doc.page_content for doc in result["source_documents"]])
        }

    def summarize_document(self, doc_id: int):
        retriever = self.vector_db.as_retriever(search_kwargs={"filter": {"doc_id": doc_id}})
        docs = retriever.get_relevant_documents("Summarize this document") # Simple approach for now
        
        # In a real system, we might use a specific summarization chain or map-reduce
        context = "\n".join([doc.page_content for doc in docs[:5]]) # Take first few chunks for summary
        
        prompt = f"""Generate a comprehensive summary of the following technical document content:
        
        {context}
        
        Include:
        1. Executive Summary
        2. Technical Summary
        3. Key Takeaways
        """
        
        response = self.llm.invoke(prompt)
        return response.content

    def compare_documents(self, doc_ids: List[int]):
        # Retrieve context from all specified documents
        all_context = ""
        for doc_id in doc_ids:
            retriever = self.vector_db.as_retriever(search_kwargs={"filter": {"doc_id": doc_id}})
            docs = retriever.get_relevant_documents("What are the key findings and methodologies?")
            context = "\n".join([doc.page_content for doc in docs[:3]])
            all_context += f"\nDocument {doc_id} Context:\n{context}\n"

        prompt = f"""Compare the following documents based on their content:
        
        {all_context}
        
        Highlight:
        1. Similarities
        2. Differences
        3. Advantages and Disadvantages of each
        4. Conclusions
        """
        
        response = self.llm.invoke(prompt)
        return response.content

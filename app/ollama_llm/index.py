import ollama
import fitz
from sqlalchemy.orm import Session
from config.database import SessionLocal
from config.storage.local import LocalStorage
from app.document_parser.model.document_model import FileDetail, DocumentChunk
from app.ollama_llm.text_splitters import chunks_document
from config.config import chat_ollama_model
from config.logging_config import logger
from app.ollama_llm.gen_context import index_document_chunks, prompt_context

storage = LocalStorage()


def read_file(file_path):
    pdf = fitz.open(file_path)
    try:
        for page in pdf:
            text = page.get_text("text")
            if text.strip():
                yield text
    finally:
        pdf.close()


async def get_file_by_id(file_id: str, db: Session | None = None):
    if db is not None:
        file_record = db.query(FileDetail).filter(FileDetail.id == file_id).first()
        storage_key = file_record.storage_key if file_record else None
    else:
        with SessionLocal() as session:
            file_record = session.query(FileDetail).filter(FileDetail.id == file_id).first()
            storage_key = file_record.storage_key if file_record else None

    if not storage_key:
        return None

    logger.info(storage_key)
    file_path = await storage.get(storage_key)
    return file_path


def ingest_file_embeddings(file_id: str, file_path, db: Session) -> int:
    """Read a PDF, split into chunks, and store embeddings in pgvector."""
    data = read_file(file_path)
    chunks = chunks_document(data)
    return index_document_chunks(file_id, chunks, db)


async def generate_response(file_id: str, prompt: str, db: Session | None = None):
    own_session = db is None
    session = SessionLocal() if own_session else db

    try:
        file_document = await get_file_by_id(file_id, db=session)
        if file_document is None:
            return "file not found"

        has_chunks = (
            session.query(DocumentChunk.id)
            .filter(DocumentChunk.file_id == file_id)
            .first()
            is not None
        )
        if not has_chunks:
            ingest_file_embeddings(file_id, file_document, session)

        context = prompt_context(file_id, prompt, session)

        result = ollama.chat(
            model=chat_ollama_model,
            messages=[
                {
                    "role": "system",
                    "content": """
                    You are a document-based AI assistant.
                    Answer the user's question using only the provided document context.

                    Instructions:
                    - Give accurate answers based on the document.
                    - Do not make up information.
                    - If the answer is not available in the document, 
                    clearly say that the information is not available.
                    - Keep answers clear and relevant.
                    """
                },
                {
                    "role": "user",
                    "content": f"""
                    Document Context:
                    {context}

                    User Question:
                    {prompt}
                    """
                }
            ],
        )

        return result["message"]["content"]
    finally:
        if own_session:
            session.close()

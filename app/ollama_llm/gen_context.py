import ollama
from sqlalchemy.orm import Session
from app.document_parser.model.document_model import DocumentChunk
from app.ollama_llm.gen_embbedings import generate_embeddings
from config.config import embedding_ollama_model


def index_document_chunks(file_id: str, chunks, db: Session) -> int:
    """Embed document chunks in batches and store them in pgvector."""
    total_inserted = 0
    chunk_idx = 0

    for batch, vectors in generate_embeddings(chunks, 100):
        records = []
        for text_chunk, vector in zip(batch, vectors):
            records.append(
                DocumentChunk(
                    file_id=file_id,
                    chunk_index=chunk_idx,
                    content=str(text_chunk),
                    embedding=vector.tolist(),
                )
            )
            chunk_idx += 1

        if records:
            db.add_all(records)
            db.flush()
            total_inserted += len(records)

    db.commit()
    return total_inserted


def prompt_context(file_id: str, prompt: str, db: Session, top_k: int = 3) -> str:
    """Embed the query prompt and retrieve top-k matching chunks from pgvector."""
    response = ollama.embed(
        model=embedding_ollama_model,
        input=prompt,
    )
    query_vector = response["embeddings"][0]

    chunks = (
        db.query(DocumentChunk)
        .filter(DocumentChunk.file_id == file_id)
        .order_by(DocumentChunk.embedding.cosine_distance(query_vector))
        .limit(top_k)
        .all()
    )

    return "\n".join(chunk.content for chunk in chunks)

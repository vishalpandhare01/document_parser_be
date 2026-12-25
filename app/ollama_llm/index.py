import numpy as np
from config.database import SessionLocal
from config.storage.local import LocalStorage
from app.document_parser.model.document_model import FileDetail
from app.ollama_llm.gen_embbedings import generate_embeddings
from app.ollama_llm.text_splitters import chunks_document
from app.ollama_llm.store_faiss import add_to_faiss
from config.config import chat_ollama_model, embedding_ollama_model
import ollama
import fitz

storage = LocalStorage()

# read_file
def read_file(file_path):

    pdf = fitz.open(file_path)

    for page in pdf:
        text = page.get_text("text")

        if text.strip():
            yield text

    pdf.close()

# get file by id
async def get_file_by_id(file_id: str):

    with SessionLocal() as db:
        file_record = (
            db.query(FileDetail)
            .filter(FileDetail.id == file_id)
            .first()
        )

        # Check if record exists
        if not file_record:
            return None

        storage_key = file_record.storage_key
        print(storage_key)

    file_path = await storage.get(storage_key)

    if not file_path:
        return None

    return file_path


# save chunk
async def generate_response(file_id: str, prompt: str):

    # get file 
    file_document = await get_file_by_id(file_id)

    if file_document is None:
        return "file not found"


    # chunk file 

    data = read_file(file_document)
    chunk = chunks_document(data)

    # Generate embeddings and create FAISS index
    all_chunks = []
    index = None

    for batch, vectors in generate_embeddings(chunk, 100):

        all_chunks.extend(batch)

        if index is None:
            index = add_to_faiss(vectors)
        else:
            index.add(vectors)


    # Generate query embedding
    response =  ollama.embed(
        model=embedding_ollama_model,
        input=prompt
    )

    query_vector = np.array(
        response["embeddings"],
        dtype="float32"
    ).reshape(1, -1)


    # Search
    distances, indices = index.search(query_vector, k=3)


    # Retrieve matching chunks
    retrieved_chunks = []

    for idx in indices[0]:
        if 0 <= idx < len(all_chunks):
            retrieved_chunks.append(all_chunks[idx])


    # Prepare context
    context = "\n".join(
        str(chunk) for chunk in retrieved_chunks
    )


    # Generate answer
    result = ollama.chat(
        model=chat_ollama_model,
        messages=[
            {
                "role": "system",
                "content": "Answer based on the provided document context."
            },
            {
                "role": "user",
                "content": f"""
                Context:
                {context}

                Question:
                {prompt}
                """
            }
        ]
    )

    print(result)

    return result["message"]["content"]
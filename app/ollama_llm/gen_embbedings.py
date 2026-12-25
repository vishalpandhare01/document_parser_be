import ollama
import numpy as np
from config.config import chat_ollama_model, embedding_ollama_model

def generate_embeddings(chunk_data, batch_size=100):

    batch = []

    for chunk in chunk_data:
        batch.append(chunk)

        if len(batch) == batch_size:

            response = ollama.embed(
                model=embedding_ollama_model,
                input=batch
            )

            vectors = np.array(
                response["embeddings"],
                dtype="float32"
            )

            yield batch, vectors

            batch = []

    if batch:
        response = ollama.embed(
            model=embedding_ollama_model,
            input=batch
        )

        vectors = np.array(
            response["embeddings"],
            dtype="float32"
        )

        yield batch, vectors


        
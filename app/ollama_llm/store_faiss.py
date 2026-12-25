import faiss
import numpy as np

def create_faiss_index(dimension):
    return faiss.IndexFlatL2(dimension)


def add_to_faiss(vectors):


    index = create_faiss_index(vectors.shape[1])
    
    index.add(np.asarray(vectors, dtype="float32"))

    print("Total vectors:", index.ntotal)

    faiss.write_index(index, "my_faiss.index")

    return index



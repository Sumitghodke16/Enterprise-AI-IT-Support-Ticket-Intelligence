"""Vector retrieval helpers."""
import numpy as np
import faiss

def search_index(index, query_embedding, top_k=5):
    vector = np.asarray(query_embedding, dtype="float32").reshape(1, -1)
    faiss.normalize_L2(vector)
    scores, indices = index.search(vector, top_k)
    return [{"score": float(s), "index": int(i)}
            for s, i in zip(scores[0], indices[0]) if i >= 0]

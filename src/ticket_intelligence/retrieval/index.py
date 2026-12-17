"""Vector-index construction helpers."""
import faiss
import numpy as np

def build_faiss_index(embeddings: np.ndarray):
    """Build a cosine-similarity index from normalized float32 embeddings."""
    vectors = np.asarray(embeddings, dtype="float32")
    if vectors.ndim != 2 or vectors.shape[0] == 0:
        raise ValueError("embeddings must be a non-empty 2D array")
    faiss.normalize_L2(vectors)
    index = faiss.IndexFlatIP(vectors.shape[1])
    index.add(vectors)
    return index

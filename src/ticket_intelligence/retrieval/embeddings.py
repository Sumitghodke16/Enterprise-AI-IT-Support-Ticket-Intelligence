"""Sentence embedding model factory."""
def load_embedding_model(model_name: str):
    """Load a Sentence Transformers model after model choice and environment are confirmed."""
    from sentence_transformers import SentenceTransformer
    return SentenceTransformer(model_name)

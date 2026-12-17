"""Retrieval metrics to implement against a labelled query set."""

def recall_at_k(relevant_ids: set, retrieved_ids: list, k: int = 5) -> float:
    if not relevant_ids:
        return 0.0
    return len(relevant_ids.intersection(retrieved_ids[:k])) / len(relevant_ids)

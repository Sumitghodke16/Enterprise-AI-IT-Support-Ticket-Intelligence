"""RAG orchestration placeholder."""
from .generator import generate_suggestion

def answer_ticket(question: str, retrieved_context: list[dict]) -> dict:
    if not retrieved_context:
        return {
            "status": "insufficient_context",
            "draft": None,
            "source_ticket_ids": [],
            "requires_human_review": True,
        }
    return generate_suggestion(question, retrieved_context)

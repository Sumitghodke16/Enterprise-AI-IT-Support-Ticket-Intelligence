"""LLM provider integration placeholder.

Implement only after the internship mentor approves the provider, model,
data-transfer conditions, and secret-management approach.
"""
class ResponseGeneratorNotConfigured(RuntimeError):
    pass

def generate_suggestion(question: str, retrieved_context: list[dict]) -> dict:
    raise ResponseGeneratorNotConfigured(
        "Configure an approved LLM provider before enabling response generation."
    )

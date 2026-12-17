from src.ticket_intelligence.preprocessing.text import normalize_text

def test_normalize_text_lowercases_and_strips():
    assert normalize_text("  WiFi ISSUE  ") == "wifi issue"

def test_normalize_text_handles_none():
    assert normalize_text(None) == ""

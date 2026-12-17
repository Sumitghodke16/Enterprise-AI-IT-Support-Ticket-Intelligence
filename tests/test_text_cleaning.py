
import pytest

from src.ticket_intelligence.text_cleaning import clean_ticket_text


def test_email_masking():
    cleaned, audit = clean_ticket_text(
        "Contact me at test@example.com"
    )

    assert "<email>" in cleaned
    assert audit["email_replacements"] == 1


def test_ip_masking():
    cleaned, audit = clean_ticket_text(
        "My IP is 192.168.1.10"
    )

    assert "<ip>" in cleaned
    assert audit["ip_replacements"] == 1


def test_password_masking():
    cleaned, audit = clean_ticket_text(
        "My password: ABC123XYZ"
    )

    assert "<secret>" in cleaned
    assert audit["secret_replacements"] == 1


def test_api_key_masking():
    cleaned, audit = clean_ticket_text(
        "My API key: abc-123-secret"
    )

    assert "<secret>" in cleaned
    assert audit["secret_replacements"] == 1


def test_error_code_preserved():
    cleaned, audit = clean_ticket_text(
        "Error code 502 occurred"
    )

    assert "502" in cleaned


def test_long_numeric_id_normalized():
    cleaned, audit = clean_ticket_text(
        "Transaction ID 123456789"
    )

    assert "<num>" in cleaned


def test_lowercase_and_whitespace():
    cleaned, audit = clean_ticket_text(
        "HELLO     TEAM!"
    )

    assert cleaned == "hello team!"


def test_non_string_input():
    cleaned, audit = clean_ticket_text(None)

    assert cleaned == ""


def test_boilerplate_removal():
    cleaned, audit = clean_ticket_text(
        "Hello team.\nSent from my iPhone"
    )

    assert "sent from my iphone" not in cleaned
    assert audit["boilerplate_changed"] == 1

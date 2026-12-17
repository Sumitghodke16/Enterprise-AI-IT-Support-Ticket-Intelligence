
import re
import unicodedata


# ============================================================
# 1. PII DETECTION PATTERNS
# ============================================================

PII_PATTERNS = {
    "email": re.compile(
        r"\b[\w.+-]+@[\w-]+(?:\.[\w-]+)+\b",
        flags=re.IGNORECASE
    ),

    # Valid IPv4 addresses only
    "ip": re.compile(
        r"\b(?:(?:25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)\.){3}"
        r"(?:25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)\b"
    ),

    # Common credential formats
    "secret": re.compile(
        r"\b(password|passwd|pwd|token|api[\s_-]*key)"
        r"\b\s*[:=]\s*([^\s,;]+)",
        flags=re.IGNORECASE
    )
}


# ============================================================
# 2. MASK PERSONAL AND CONFIDENTIAL INFORMATION
# ============================================================

def mask_pii(text):
    """
    Mask common email addresses, IPv4 addresses and credentials.

    Returns:
        cleaned_text: Text after masking.
        counts: Number of replacements by PII type.
    """

    if not isinstance(text, str):
        text = ""

    counts = {}

    placeholders = {
        "email": "<EMAIL>",
        "ip": "<IP>",
        "secret": "<SECRET>"
    }

    for name, pattern in PII_PATTERNS.items():

        matches = list(pattern.finditer(text))
        counts[name] = len(matches)

        if name == "secret":
            # Preserve the credential label but mask its value.
            text = pattern.sub(
                lambda match: f"{match.group(1)} <SECRET>",
                text
            )
        else:
            text = pattern.sub(
                placeholders[name],
                text
            )

    return text, counts


# ============================================================
# 3. BOILERPLATE REMOVAL
# ============================================================

BOILERPLATE_PATTERNS = [

    # Common mobile email signatures
    re.compile(
        r"(?im)^[ \t]*sent from my "
        r"(?:iphone|ipad|android|phone)[^\r\n]*"
    ),

    # Email confidentiality disclaimer
    re.compile(
        r"(?is)this email and any attachments.*$"
    ),

    # Sign-off followed by a person's signature name
    re.compile(
        r"(?im)^[ \t]*(?:best regards|kind regards|"
        r"regards|sincerely),?[ \t]*\r?\n"
        r"[ \t]*[A-Z][A-Za-z .'-]{1,59}[ \t]*$"
    ),

    # Standalone closing phrases
    re.compile(
        r"(?im)^[ \t]*(?:best regards|kind regards|"
        r"regards|sincerely),?[ \t]*$"
    )
]

def remove_boilerplate(text):
    """
    Remove configured email signatures and boilerplate text.
    """

    if not isinstance(text, str):
        return ""

    for pattern in BOILERPLATE_PATTERNS:
        text = pattern.sub(" ", text)

    return text.strip()


# ============================================================
# 4. TEXT NORMALIZATION
# ============================================================

def normalize_text(text):
    """
    Normalize Unicode, quotation marks, letter case and whitespace.

    Replace long ID-like numeric sequences while preserving
    short technical codes such as HTTP error codes.
    """

    if not isinstance(text, str):
        return ""

    # Unicode normalization
    text = unicodedata.normalize("NFKC", text)

    # Normalize quotation marks
    text = (
        text.replace("“", '"')
            .replace("”", '"')
            .replace("‘", "'")
            .replace("’", "'")
    )

    # Convert to lowercase
    text = text.lower()

    # Replace long numeric sequences (6 or more digits)
    text = re.sub(r"\b\d{6,}\b", "<num>", text)

    # Normalize repeated whitespace
    text = re.sub(r"\s+", " ", text)

    return text.strip()


# ============================================================
# 5. COMPLETE TICKET PREPROCESSING PIPELINE
# ============================================================

def clean_ticket_text(text):
    """
    Apply PII masking, boilerplate removal and text normalization.

    Returns:
        cleaned_text: Processed ticket description.
        audit: Dictionary containing preprocessing counts.
    """

    if not isinstance(text, str):
        text = ""

    original = text

    # Step 1: Mask PII
    text, pii_counts = mask_pii(text)

    # Step 2: Remove boilerplate
    before_boilerplate = text

    text = remove_boilerplate(text)

    boilerplate_changed = int(
        before_boilerplate.strip() != text.strip()
    )

    # Step 3: Normalize text
    long_id_replacements = len(
    re.findall(r"\b\d{6,}\b", text)
)
    # Step 4: Normalize text
    text = normalize_text(text)

    # Step 4: Create audit information
    audit = {
        "email_replacements": pii_counts["email"],
        "ip_replacements": pii_counts["ip"],
        "secret_replacements": pii_counts["secret"],
        "long_id_replacements": long_id_replacements,
        "boilerplate_changed": boilerplate_changed,
        "text_changed": int(original != text)
    }

    return text, audit

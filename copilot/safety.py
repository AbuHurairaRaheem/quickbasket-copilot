"""Personal-data masking for store notes and later support interfaces."""

import re


def mask_pii(text: str) -> str:
    """Replace supported personal identifiers while preserving other text."""
    patterns = (
        (r"(?<![\w.+-])[\w.!#$%&'*+/=?^`{|}~-]+@[\w-]+(?:\.[\w-]+)+", "[EMAIL]"),
        (r"(?<!\w)[0-9]{5}-[0-9]{7}-[0-9](?!\w)", "[CNIC]"),
        (r"(?<!\w)(?:[0-9]{16}|[0-9]{4}(?:[ -][0-9]{4}){3})(?!\w)", "[CARD]"),
        (r"(?<![\w+])(?:\+92[ -]*3[0-9]{2}|03[0-9]{2})[ -]*[0-9]{7}(?!\w)", "[PHONE]"),
    )
    for pattern, label in patterns:
        text = re.sub(pattern, label, text)
    return text

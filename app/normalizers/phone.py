import re

def normalize_phone(s: str | None) -> str | None:
    """
    Normalize phone numbers:
    - Keep only digits
    - Return None if input is empty or too short
    """
    if not s:
        return None
    digits = re.sub(r"\D+", "", s)  # remove non-digit characters
    return digits if len(digits) >= 7 else None

import re

FORBIDDEN_PATTERNS = [
    r"\bINSERT\b",
    r"\bUPDATE\b",
    r"\bDELETE\b",
    r"\bDROP\b",
    r"\bALTER\b",
    r"\bCREATE\b",
    r"\bTRUNCATE\b",
    r"\bREPLACE\b",
    r"\bEXEC\b",
    r"\bMERGE\b",
    r"\bGRANT\b",
    r"\bREVOKE\b",
]


def validate_select_query(query: str) -> str:
    text = query.strip()
    # Remove trailing semicolon for validation, but preserve it later if present.
    text_without_semicolon = text[:-1].strip() if text.endswith(";") else text

    if not text_without_semicolon.lower().startswith("select"):
        raise ValueError("Only SELECT statements are allowed.")

    for pattern in FORBIDDEN_PATTERNS:
        if re.search(pattern, text_without_semicolon, re.IGNORECASE):
            raise ValueError("Only SELECT statements are allowed.")

    if ";" in text_without_semicolon:
        raise ValueError("Only a single SELECT statement is allowed.")

    return text_without_semicolon

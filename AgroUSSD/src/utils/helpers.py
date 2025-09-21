# src/utils/helpers.py
def short_response(text: str, limit: int = 160) -> str:
    if len(text) <= limit:
        return text
    return text[:limit-3] + "..."

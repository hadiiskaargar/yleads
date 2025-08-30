def extract_city(addr: str | None) -> str | None:
    """
    Extract city from a naive comma-separated address string.
    Example:
        "123 Main St, Berlin, Germany" -> "Berlin"
    """
    if not addr:
        return None
    parts = [p.strip() for p in addr.split(",")]
    return parts[-2] if len(parts) >= 2 else None

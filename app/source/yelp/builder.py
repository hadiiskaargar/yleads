"""
Yelp URL Builder
"""
from urllib.parse import urlencode

# Base Yelp search URL
BASE = "https://www.yelp.com/search?"

def build_search_url(term: str, location: str, start: int = 0) -> str:
    """
    Build Yelp search URL with pagination offset.

    Args:
        term (str): Search term, e.g. "dentist"
        location (str): City or area, e.g. "Berlin"
        start (int): Pagination offset (0, 10, 20, ...)

    Returns:
        str: Complete search URL
    """
    # Encode parameters to a safe query string
    qs = urlencode({"find_desc": term, "find_loc": location, "start": start})

    # Return full URL
    return f"{BASE}{qs}"

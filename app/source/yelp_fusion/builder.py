"""
Yelp Fusion API query builder.
"""
from urllib.parse import urlencode

BASE = "https://api.yelp.com/v3/businesses/search"

def build_search_url(term: str, location: str, limit: int = 20, offset: int = 0) -> str:
    """
    Build Yelp Fusion API URL with query params.
    """
    qs = urlencode({"term": term, "location": location, "limit": limit, "offset": offset})
    return f"{BASE}?{qs}"

"""
Fetch businesses from Yelp Fusion API and map to Company model.
"""
from __future__ import annotations
from typing import List
import requests

from ...config.settings import settings
from ...models.lead import Company
from ...normalizers.phone import normalize_phone
from .builder import build_search_url

def _headers() -> dict:
    """
    Build authorization headers for Yelp Fusion API.
    """
    if not settings.YELP_API_KEY:
        raise RuntimeError("YELP_API_KEY is not set. Put it into your .env")
    return {"Authorization": f"Bearer {settings.YELP_API_KEY}"}

def _map_item(b: dict) -> Company:
    """
    Map Yelp Fusion business JSON to Company model.
    """
    addr = None
    loc = b.get("location") or {}
    if "display_address" in loc and loc["display_address"]:
        addr = ", ".join(loc["display_address"])
    cats = [c["title"] for c in (b.get("categories") or []) if "title" in c]
    return Company(
        name=b.get("name"),
        phone=normalize_phone(b.get("display_phone")),
        website=None,
        address=addr,
        city=loc.get("city"),
        rating=b.get("rating"),
        reviews_count=b.get("review_count"),
        categories=cats,
        yelp_url=b.get("url"),
        source="yelp_fusion",
    )

def fetch(term: str, location: str, limit: int = 50) -> List[Company]:
    """
    Pull businesses from Yelp Fusion with pagination until 'limit' is reached.
    """
    results: List[Company] = []
    offset = 0
    while len(results) < limit:
        page_limit = min(50, limit - len(results))  # Yelp Fusion max per request
        url = build_search_url(term, location, limit=page_limit, offset=offset)
        resp = requests.get(url, headers=_headers(), timeout=20)
        if resp.status_code != 200:
            raise RuntimeError(f"Yelp API error: {resp.status_code} {resp.text}")
        data = resp.json()
        businesses = data.get("businesses", [])
        if not businesses:
            break
        results.extend(_map_item(b) for b in businesses)
        offset += len(businesses)
        if len(businesses) < page_limit:
            break
    return results[:limit]

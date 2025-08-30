from pydantic import BaseModel, AnyUrl
from typing import Optional, List
from datetime import datetime

class Company(BaseModel):
    """
    Pydantic model representing a business lead scraped from Yelp.
    """
    # Core business info
    name: str
    phone: Optional[str] = None
    website: Optional[str] = None
    address: Optional[str] = None
    city: Optional[str] = None

    # Review and rating info
    rating: Optional[float] = None
    reviews_count: Optional[int] = None

    # Categories
    categories: List[str] = []

    # Source-specific identifiers
    yelp_url: AnyUrl
    source: str = "yelp"

    # Metadata
    extracted_at: datetime = datetime.utcnow()

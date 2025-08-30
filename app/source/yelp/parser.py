"""
Yelp HTML Parser
"""
from bs4 import BeautifulSoup
from typing import List
from ...models.lead import Company
from ...normalizers.phone import normalize_phone
from ...normalizers.address import extract_city


def parse_list(html: str) -> List[Company]:
    """
    Parse Yelp search result page and return a list of Company items.

    Args:
        html (str): Raw HTML string of the Yelp search result page

    Returns:
        List[Company]: Parsed companies
    """
    soup = BeautifulSoup(html, "html.parser")

    # Select the blocks containing business names (fragile selectors)
    cards = soup.select(
        "ul li div.businessName__09f24__EYSZE, "
        "ul li div.businessNameWithIcon__09f24__GoxeB"
    )

    items: List[Company] = []

    for name_block in cards:
        # Find the parent <li> container of the card
        card = name_block.find_parent("li")
        if not card:
            continue

        # Extract business name and Yelp URL
        a = name_block.select_one("a[href^='/biz/']")
        name = a.get_text(strip=True) if a else None
        url = "https://www.yelp.com" + a["href"] if a and a.has_attr("href") else None
        if not name or not url:
            continue

        # Extract rating (from aria-label "4.5 star rating")
        rating = None
        rating_el = card.select_one("div div[aria-label*='star rating']")
        if rating_el and rating_el.has_attr("aria-label"):
            try:
                rating = float(rating_el["aria-label"].split(" ")[0])
            except Exception:
                pass

        # Extract reviews count
        reviews_count = None
        reviews_el = card.select_one("span.reviewCount__09f24__tnBk4")
        if reviews_el:
            raw = reviews_el.get_text(strip=True).replace(",", "")
            try:
                reviews_count = int(raw)
            except Exception:
                pass

        # Extract categories (links inside the card)
        cats = [c.get_text(strip=True) for c in card.select("span.css-1p9ibgf a")]

        # Extract address and derive city
        addr_el = card.select_one("address")
        address = addr_el.get_text(" ", strip=True) if addr_el else None
        city = extract_city(address)

        # Extract website if present (rare on list pages)
        website = None
        website_el = card.select_one("a[href^='http']:has(span:contains('website'))")
        if website_el and website_el.has_attr("href"):
            website = website_el["href"]

        # Extract phone number
        phone = None
        phone_el = card.select_one("p:has(svg[aria-label='Phone'])")
        if phone_el:
            phone = normalize_phone(phone_el.get_text(strip=True))

        # Create Company model instance
        items.append(
            Company(
                name=name,
                phone=phone,
                website=website,
                address=address,
                city=city,
                rating=rating,
                reviews_count=reviews_count,
                categories=cats,
                yelp_url=url,
            )
        )

    return items

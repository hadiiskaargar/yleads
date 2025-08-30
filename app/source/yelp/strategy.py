"""
Yelp scraping strategy: pagination loop with fetch + parse + dedupe + safety logs.
"""
from __future__ import annotations

import time
import random
from typing import List

from ...config.settings import settings
from ...fetcher.browser import browser_context, get_page_html
from .builder import build_search_url
from .parser import parse_list
from ...models.lead import Company
from ...utils.logger import get_logger

logger = get_logger("strategy")


def scrape(term: str, location: str, limit: int = 50) -> List[Company]:
    """
    Main loop to collect leads from Yelp:
    - Build search URL for each page
    - Fetch HTML with Playwright (with retry/storage-state)
    - Parse list cards into Company models
    - Dedupe by yelp_url
    - Stop on limit, empty page, or safety triggers
    """
    results: List[Company] = []
    seen_urls = set()

    # Use normal (non-interactive) context; bootstrap can be run separately if needed
    with browser_context() as ctx:
        start = 0
        pages = 0

        while len(results) < limit and pages < settings.MAX_PAGES:
            url = build_search_url(term, location, start=start)
            logger.info(f"Scraping page {pages + 1} | term={term} | loc={location} | start={start}")

            try:
                html = get_page_html(ctx, url)
            except RuntimeError as e:
                # e.g., "Blocked by Yelp"
                logger.error(str(e))
                break
            except Exception as e:
                logger.error(f"Failed to fetch page {pages + 1}: {e}")
                break

            items = parse_list(html)
            logger.info(f"Found {len(items)} items on page {pages + 1}")

            # Deduplicate by business URL
            fresh = [it for it in items if it.yelp_url not in seen_urls]
            for it in fresh:
                seen_urls.add(it.yelp_url)
            results.extend(fresh)
            logger.info(f"Total collected so far: {len(results)}")

            if not items:
                logger.warning("No items found. Stopping early.")
                break

            pages += 1
            start += 10  # Yelp pagination increment
            # Random jitter before next page to look human
            sleep_time = (settings.SLEEP_BETWEEN_MS / 1000.0) + random.uniform(0.2, 1.0)
            time.sleep(sleep_time)

    logger.info(f"Scraping finished. Total results: {len(results)}")
    return results[:limit]

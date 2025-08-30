"""
Playwright wrapper with storage-state, proxy, retry, and basic captcha/block awareness.
"""
from __future__ import annotations

import time
import random
from pathlib import Path
from contextlib import contextmanager
from typing import Optional

from playwright.sync_api import (
    sync_playwright,
    TimeoutError as PlaywrightTimeoutError,
    Page,
    BrowserContext,
)

from ..config.settings import settings
from ..utils.logger import get_logger

logger = get_logger("fetcher")


def _proxy_conf() -> Optional[dict]:
    """
    Build Playwright proxy configuration from settings if provided.
    """
    if not settings.PROXY_SERVER:
        return None
    conf = {"server": settings.PROXY_SERVER}
    if settings.PROXY_USERNAME and settings.PROXY_PASSWORD:
        conf["username"] = settings.PROXY_USERNAME
        conf["password"] = settings.PROXY_PASSWORD
    return conf


@contextmanager
def browser_context(interactive_bootstrap: bool = False):
    """
    Create a Chromium context with optional storage-state and proxy.
    If interactive_bootstrap=True and no storage state is present, it opens Yelp once
    so you can manually solve consent/captcha and then persists the session to disk.
    """
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=settings.HEADLESS,
            proxy=_proxy_conf(),
        )

        storage_state_path = Path(settings.STORAGE_STATE_PATH)
        storage_state = (
            str(storage_state_path)
            if (settings.USE_STORAGE_STATE and storage_state_path.exists())
            else None
        )

        context: BrowserContext = browser.new_context(
            storage_state=storage_state,
            user_agent=(
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/120.0.0.0 Safari/537.36"
            ),
            viewport={"width": 1366, "height": 768},
            locale="en-US",
        )

        try:
            if interactive_bootstrap and storage_state is None:
                # Give user a chance to solve consent/captcha once, then persist cookies
                page = context.new_page()
                logger.info("Opening Yelp for interactive bootstrap. Solve any prompts/captcha, then press ENTER.")
                page.goto("https://www.yelp.com/", wait_until="domcontentloaded", timeout=settings.TIMEOUT_MS)
                page.wait_for_timeout(1000)
                input(">> Press ENTER to save session and continue...")
                context.storage_state(path=str(storage_state_path))
                page.close()
                logger.info(f"Storage state saved to {storage_state_path}")
            yield context
        finally:
            context.close()
            browser.close()


def _looks_like_captcha(page: Page) -> bool:
    """
    Heuristic detection for captcha/verification prompts.
    """
    try:
        url = page.url.lower()
        if "captcha" in url or "/verify" in url:
            return True
        txt = page.inner_text("body", timeout=2000).lower()
        return ("captcha" in txt) or ("verify you are a human" in txt) or ("unusual traffic" in txt)
    except Exception:
        return False


def _is_block_page(page: Page) -> bool:
    """
    Detect Yelp explicit block page.
    """
    try:
        if "/blocked?" in page.url.lower():
            return True
        txt = page.inner_text("body", timeout=2000).lower()
        return "you have been blocked" in txt
    except Exception:
        return False


def get_page_html(context: BrowserContext, url: str, retries: int = 3) -> str:
    """
    Navigate to URL with retries and basic captcha/block handling.
    - Waits for at least one business link to appear.
    - If a captcha is detected, asks user to solve it manually and saves storage state.
    - If a block page is detected, raises RuntimeError immediately.
    """
    attempt = 0
    while attempt < retries:
        page = context.new_page()
        try:
            logger.info(f"[Attempt {attempt + 1}] Fetching: {url}")
            page.goto(url, wait_until="domcontentloaded", timeout=settings.TIMEOUT_MS)

            # Stop early if block page
            if _is_block_page(page):
                logger.error("Yelp block page detected. Stopping to avoid escalation.")
                raise RuntimeError("Blocked by Yelp")

            # Wait for business anchors or allow manual captcha solve
            try:
                page.wait_for_selector("a[href^='/biz/']", timeout=settings.TIMEOUT_MS)
            except PlaywrightTimeoutError:
                if _looks_like_captcha(page):
                    logger.warning("Captcha/verification detected. Solve it in the browser window.")
                    input(">> After solving captcha and page looks normal, press ENTER to continue...")
                    # Persist session for subsequent calls
                    context.storage_state(path=str(Path(settings.STORAGE_STATE_PATH)))
                else:
                    raise

            # Random jitter before extracting page content
            jitter = settings.SLEEP_BETWEEN_MS + random.randint(400, 1200)
            page.wait_for_timeout(jitter)

            html = page.content()
            page.close()
            return html

        except PlaywrightTimeoutError as e:
            logger.warning(f"Timeout on attempt {attempt + 1}: {e}")
        except RuntimeError:
            # Bubble up 'Blocked by Yelp'
            raise
        except Exception as e:
            logger.error(f"Error fetching {url}: {e}")
        finally:
            if not page.is_closed():
                page.close()

        attempt += 1
        # Gentle backoff before retry
        time.sleep(2 + random.random())

    raise RuntimeError(f"Failed to fetch {url} after {retries} attempts")

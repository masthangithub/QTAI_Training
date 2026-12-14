import re
from playwright.sync_api import Page, expect


def test_playwright_smoke_homepage(page: Page):
    """Session 1 Smoke Test: Verify headless Chromium & Playwright work."""
    page.goto("https://playwright.dev/")
    expect(page).to_have_title(re.compile("Playwright"))
    get_started = page.get_by_role("link", name="Get started")
    expect(get_started).to_be_visible()

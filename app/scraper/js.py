from playwright.async_api import async_playwright
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from app.scraper.sections import extract_sections


async def js_scrape(url: str):
    interactions = {
        "clicks": [],
        "scrolls": 0,
        "pages": []
    }

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()

        # ---- Visit initial URL safely ----
        await page.goto(url, wait_until="networkidle", timeout=30000)
        interactions["pages"].append(url)

        # ---- Click "Load more" / "Show more" if exists ----
        try:
            buttons = await page.query_selector_all("button")
            for btn in buttons:
                text = (await btn.inner_text()).lower()
                if "load more" in text or "show more" in text:
                    await btn.click()
                    interactions["clicks"].append("button:load-more")
                    await page.wait_for_timeout(1500)
                    break
        except Exception:
            pass

        # ---- Scroll depth >= 3 ----
        for _ in range(3):
            await page.mouse.wheel(0, 3000)
            interactions["scrolls"] += 1
            await page.wait_for_timeout(1200)

        # ---- Pagination (Hacker News safe) ----
        try:
            next_link = await page.query_selector("a.morelink")
            if next_link:
                href = await next_link.get_attribute("href")

                # 🚨 CRITICAL FIX: use urljoin ONLY
                next_url = urljoin(url, href)

                # Safety check
                if next_url.startswith("http"):
                    await page.goto(next_url, wait_until="networkidle", timeout=30000)
                    interactions["pages"].append(next_url)
        except Exception:
            pass

        html = await page.content()
        await browser.close()

    soup = BeautifulSoup(html, "html.parser")
    sections, text_len = extract_sections(soup, url)

    return {
        "meta": {
            "title": soup.title.string if soup.title else "",
            "description": "",
            "language": "en",
            "canonical": url,
            "textLength": text_len
        },
        "sections": sections
    }, interactions

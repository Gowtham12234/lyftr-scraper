import httpx
from bs4 import BeautifulSoup
from app.scraper.sections import extract_sections
from app.scraper.utils import absolute_url

def static_scrape(url, interactions):
    html = httpx.get(url, timeout=10).text
    soup = BeautifulSoup(html, "html.parser")

    title = soup.title.string if soup.title else ""
    desc = soup.find("meta", attrs={"name": "description"})
    desc = desc["content"] if desc else ""

    lang = soup.html.get("lang") if soup.html else ""
    canonical = soup.find("link", rel="canonical")
    canonical = canonical["href"] if canonical else None

    sections, text_len = extract_sections(soup, url)

    interactions["pages"].append(url)

    return {
        "meta": {
            "title": title,
            "description": desc,
            "language": lang or "en",
            "canonical": canonical,
            "textLength": text_len
        },
        "sections": sections
    }

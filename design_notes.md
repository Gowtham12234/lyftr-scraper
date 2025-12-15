# Design Notes

## Static vs JS Fallback
Static scraping is attempted first. If extracted text length is below 500 characters,
the scraper falls back to Playwright-based JS rendering.

## Wait Strategy for JS
- Network idle
- Short fixed waits after interactions

## Click & Scroll Strategy
- Clicks on buttons containing "Load more" or "Show more"
- Scrolls page 3 times
- Stops after fixed depth

## Section Grouping & Labels
Sections are grouped using semantic HTML tags.
Labels are derived from headings or first 6 words of text.

## Noise Filtering & Truncation
No aggressive filtering implemented.
rawHtml is truncated to 1000 characters.

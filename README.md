## Lyftr AI – Universal Website Scraper

### Run
```bash
chmod +x run.sh
./run.sh
### Tested URLs

- https://en.wikipedia.org/wiki/Artificial_intelligence  
  (Static content, semantic sections)

- https://vercel.com  
  (JS-rendered marketing site with interactions)

- https://news.ycombinator.com  
  (Non-semantic HTML, pagination, fallback section logic)

### Notes
- Static scraping is attempted first.
- JS rendering is used as a fallback when static content is insufficient.
- Pagination and scroll depth are implemented where applicable.

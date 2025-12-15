def extract_sections(soup, base_url):
    sections = []
    total_text = 0
    idx = 0

    # Primary semantic blocks
    blocks = soup.find_all(["section", "header", "footer", "nav", "main"])

    for block in blocks:
        text = block.get_text(" ", strip=True)
        if not text:
            continue

        total_text += len(text)
        label = " ".join(text.split()[:6])

        sections.append({
            "id": f"section-{idx}",
            "type": "section",
            "label": label,
            "sourceUrl": base_url,
            "content": {
                "headings": [],
                "text": text,
                "links": [],
                "images": [],
                "lists": [],
                "tables": []
            },
            "rawHtml": str(block)[:1000],
            "truncated": len(str(block)) > 1000
        })
        idx += 1

    # 🔥 FALLBACK: if no semantic sections found
    if not sections:
        body = soup.body
        if body:
            text = body.get_text(" ", strip=True)
            total_text = len(text)

            sections.append({
                "id": "fallback-0",
                "type": "list",
                "label": "Main Content",
                "sourceUrl": base_url,
                "content": {
                    "headings": [],
                    "text": text[:3000],  # limit noise
                    "links": [],
                    "images": [],
                    "lists": [],
                    "tables": []
                },
                "rawHtml": str(body)[:1000],
                "truncated": True
            })

    return sections, total_text

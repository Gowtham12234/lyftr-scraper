from urllib.parse import urlparse, urljoin

def is_valid_url(url: str) -> bool:
    try:
        parsed = urlparse(url)
        return parsed.scheme in ("http", "https")
    except Exception:
        return False


def absolute_url(base_url: str, link: str) -> str:
    """
    Convert relative URLs to absolute URLs
    """
    try:
        return urljoin(base_url, link)
    except Exception:
        return link

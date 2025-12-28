import re
from urllib.parse import urlparse

def extract_url_features(url: str):
    parsed = urlparse(url)

    return [
        len(url),                      # URL length
        url.count("."),                # number of dots
        url.count("-"),                # number of hyphens
        1 if parsed.scheme == "https" else 0,
        1 if re.search(r"\d+\.\d+\.\d+\.\d+", url) else 0,
        url.count("/")
    ]

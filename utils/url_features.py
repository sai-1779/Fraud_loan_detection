import re
from urllib.parse import urlparse

def extract_url_features(url):
    parsed = urlparse(url)
    domain = parsed.netloc.lower()

    return [
        len(url),                         # url_length
        len(domain),                      # domain_length
        int(bool(re.search(r"\d+\.\d+\.\d+\.\d+", domain))),  # has_ip
        int("-" in domain),               # has_hyphen
        int(any(c.isdigit() for c in domain)),  # has_numbers
        int(url.startswith("https")),     # has_https
        int(any(w in url.lower() for w in ["free", "loan", "cash", "instant", "win"]))
    ]

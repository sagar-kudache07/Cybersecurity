import re
from urllib.parse import urlparse

def is_valid_url(url):
    """Check if the URL is valid and starts with http or https."""
    if not url.startswith(('http://', 'https://')):
        return False
    try:
        result = urlparse(url)
        return all([result.scheme, result.netloc])
    except:
        return False

def extract_domain(url):
    """Extract the domain from the URL."""
    parsed = urlparse(url)
    return parsed.netloc

def is_ip_address(domain):
    """Check if the domain is an IP address."""
    return re.match(r'^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}$', domain) is not None

def has_suspicious_chars(url):
    """Check for unusual characters in URL."""
    suspicious = ['@', '%']
    return any(char in url for char in suspicious)

def is_shortener(domain):
    """Check if it's a URL shortener."""
    shorteners = ['bit.ly', 'tinyurl.com', 'goo.gl', 't.co', 'ow.ly']
    return domain in shorteners
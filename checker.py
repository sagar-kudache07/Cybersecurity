from utils import is_valid_url, extract_domain, is_ip_address, has_suspicious_chars, is_shortener

def check_url_safety(url):
    """Analyze the URL and return safety score, classification, and reasons."""
    if not is_valid_url(url):
        return {
            'score': 0,
            'classification': 'Invalid URL',
            'reasons': ['URL must start with http:// or https:// and be properly formatted.']
        }

    score = 100
    reasons = []

    # Check HTTPS
    if not url.startswith('https://'):
        score -= 30
        reasons.append('Uses HTTP instead of HTTPS (high risk).')

    domain = extract_domain(url)

    # Domain length
    if len(domain) > 50:
        score -= 10
        reasons.append('Domain is unusually long.')

    # Suspicious keywords
    suspicious_keywords = ['login', 'verify', 'bank', 'password', 'secure', 'account', 'update']
    if any(keyword in url.lower() for keyword in suspicious_keywords):
        score -= 15
        reasons.append('Contains suspicious keywords.')

    # Suspicious TLDs
    suspicious_tlds = ['.xyz', '.tk', '.ml', '.top', '.ga', '.cf']
    if any(domain.endswith(tld) for tld in suspicious_tlds):
        score -= 20
        reasons.append('Uses suspicious top-level domain.')

    # Too many subdomains
    subdomains = domain.split('.')
    if len(subdomains) > 3:
        score -= 10
        reasons.append('Too many subdomains.')

    # IP address
    if is_ip_address(domain):
        score -= 25
        reasons.append('Uses IP address instead of domain name.')

    # Unusual characters
    if has_suspicious_chars(url):
        score -= 10
        reasons.append('Contains unusual characters.')

    # URL shorteners
    if is_shortener(domain):
        score -= 15
        reasons.append('Uses URL shortener service.')

    # Classification
    if url.startswith('http://'):
        classification = 'Suspicious'  # Never Safe if HTTP
    elif score >= 80:
        classification = 'Safe'
    elif score >= 50:
        classification = 'Suspicious'
    else:
        classification = 'High Risk'

    return {
        'score': max(0, score),
        'classification': classification,
        'reasons': reasons if reasons else ['No issues detected.']
    }
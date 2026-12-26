
import re
import ipaddress
from urllib.parse import urlparse

# Extract URLs from email text
def extract_urls(text):

    pattern = r'https?://[^\s<>"\']+|www\.[^\s<>"\']+'

    urls = re.findall(pattern, text)

    return list(set(urls))


# Analyze individual URL
def analyze_url(url):

    result = {
        "url": url,
        "https": False,
        "ip_address": False,
        "shortened": False,
        "suspicious": False,
        "warnings": []
    }

    # Add scheme for parsing www links
    parsed = urlparse(
        url if "://" in url else "http://" + url
    )

    hostname = parsed.hostname or ""

    # HTTPS check
    if parsed.scheme == "https":
        result["https"] = True
    else:
        result["warnings"].append("Not using HTTPS")

    # IP address check
    try:
        ipaddress.ip_address(hostname)
        result["ip_address"] = True
        result["warnings"].append(
            "URL uses an IP address instead of a domain"
        )
    except ValueError:
        pass

    # Shortened URL check
    shorteners = [
        "bit.ly",
        "tinyurl.com",
        "t.co",
        "is.gd",
        "cutt.ly",
        "rb.gy"
    ]

    if hostname.lower() in shorteners:
        result["shortened"] = True
        result["warnings"].append(
            "Shortened URL detected"
        )

    # Suspicious URL patterns
    suspicious_patterns = [
        r"@",
        r"login",
        r"verify",
        r"account",
        r"password",
        r"free",
        r"gift",
        r"update"
    ]

    for pattern in suspicious_patterns:
        if re.search(pattern, url, re.IGNORECASE):
            result["warnings"].append(
                f"Suspicious pattern detected: {pattern}"
            )

    result["suspicious"] = len(result["warnings"]) > 0

    return result


# Analyze all URLs in an email
def analyze_email_urls(email_text):

    urls = extract_urls(email_text)

    results = []

    for url in urls:
        results.append(analyze_url(url))

    return results

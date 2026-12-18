import httpx


def check_headers(url: str) -> dict:
    """
    Check the security headers of a website.

    Args:
        url: Website URL to check.

    Returns:
        dict: Security headers and their results.
    """
    
    security_headers = {
        "strict-transport-security": "HSTS",
        "content-security-policy": "CSP",
        "x-content-type-options": "MIME protection",
        "x-frame-options": "Clickjacking protection",
        "referrer-policy": "Referrer protection",
        "permissions-policy": "Browser permissions"}

    response = httpx.get(url, timeout=5, follow_redirects=True)
    results = {}
    

    for headers, description in security_headers.items():
        if headers in response.headers:
            results[headers] = {
                "name": description,
                "present": True,
                "value": response.headers[headers]
            }
        else:
            results[headers] = {
                "name": description,
                "present": False,
                "value": None
            }
            
            
    return {
        "url": str(response.url),
        "status_code": response.status_code,
        "headers": results
    }
            
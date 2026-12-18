from urllib.parse import urlparse

from server.security.url_validator import validate_url
from server.security.tls_checker import check_tls
from server.security.headers_checker import check_headers


def audit_website(url: str) -> dict:
    """
    Perform a basic security audit of an HTTPS website.

    Checks:
        - URL validity
        - TLS certificate
        - HTTP security headers

    Args:
        url: The website URL to audit.

    Returns:
        dict: A report containing all security checks.
    """

    validated_url = validate_url(url)
    hostname = urlparse(validated_url).hostname
    tls_result = check_tls(hostname)
    headers_result = check_headers(validated_url)

    return {
        "url": headers_result["url"],
        "tls": tls_result,
        "headers": headers_result
    }
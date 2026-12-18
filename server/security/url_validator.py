from urllib.parse import urlparse
from ipaddress import ip_address
import socket


def validate_url(url: str) -> str:
    """Validate a public HTTPS website URL.

    Args:
        url (str): ``url`` to validate.

    Returns:
        str: Validated URL.
    """
    if not url:
        raise ValueError("URL cannot be empty.")
    
    parsed = urlparse(url)
    if parsed.scheme != "https":
        raise ValueError("Only HTTPS URLs are allowed.")
    
    hostname = parsed.hostname
    if not hostname:
        raise ValueError("URL must have a valid hostname.")
    
    hostname = hostname.lower().rstrip(".")
    
    
    try:
         port = parsed.port
    except ValueError:
        raise ValueError("Invalid port.")
    
    if port not in (None, 443):
        raise ValueError("Only port 443 is allowed.")
    
    
     # Reject localhost
    if hostname == "localhost" or hostname.endswith(".localhost"):
        raise ValueError("Localhost is not allowed.")


    try:
        ip_address(hostname)
        
    except ValueError:    
        pass  # Not an IP address, so good.
    else:
        raise ValueError("IP addresses are not allowed.")
    
    try:
        ip = ip_address(socket.gethostbyname(hostname))
    
    except socket.gaierror:
        raise ValueError("Could not resolve hostname.")

    if not ip.is_global:
        raise ValueError("Non-public IP addresses are not allowed.")

    return url



# Attribute	        Value	                    Meaning
# parsed.scheme	    https	                    Protocol
# parsed.netloc	    user:pass@example.com:443	Full network location
# parsed.hostname	example.com	                Hostname only
# parsed.port	    443                         Port number
# parsed.username	user	                    Username
# parsed.password	pass	                    Password
# parsed.path	    /products               	URL path
# parsed.query	    id=10	                    Query parameters
# parsed.fragment	reviews	                    Fragment after #


# https://example.com:443/products?id=10#reviews
#   |         |       |    |        |
#  scheme   hostname port path    fragment
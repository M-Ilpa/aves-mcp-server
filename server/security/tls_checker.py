import ssl
import socket
from datetime import datetime, timezone


def check_tls(hostname: str) -> dict:
    """
    Check the TLS certificate of a given hostname.

    Args:
        hostname (str): The hostname to check.

    Returns:
        dict: A dictionary containing certificate details.
    """
    
    context = ssl.create_default_context()
    
    try:
        with socket.create_connection((hostname, 443), timeout=5) as sock:
            with context.wrap_socket(sock, server_hostname=hostname) as tls:

                certificate = tls.getpeercert()
                
                expiry_date = certificate.get("notAfter")
                expiry_date = datetime.strptime(expiry_date, "%b %d %H:%M:%S %Y %Z")
                time_now = datetime.now(timezone.utc)
                days_remaining = (expiry_date.replace(tzinfo=timezone.utc) - time_now).days
                
                issuer = certificate.get("issuer")
                organization = issuer[1][0][1]

                return {
                    "hostname": hostname,
                    "valid": True,
                    "issuer": organization,
                    "expires_in_days": days_remaining,
                    "status": "Valid"
                }

    except socket.timeout:
        raise ValueError("Connection timed out.")
    
    except ssl.SSLCertVerificationError:
        raise ValueError("TLS certificate verification failed.")
    
    except ssl.SSLError:
        raise ValueError("TLS connection failed.")
            
            
            
if __name__ == "__main__":
    result = check_tls("google.com")
    print(result)
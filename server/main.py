import logging
from mcp.server import MCPServer
from server.tools.website_audit import audit_website


logging.basicConfig(level=logging.INFO)

mcp = MCPServer("AVES Security Auditor")


@mcp.tool()
def website_security_audit(url: str) -> dict:
    """
    Audit a public HTTPS website.

    Checks its TLS certificate and HTTP security headers.
    """
    return audit_website(url)


if __name__ == "__main__":
    logging.info("Starting AVES Security Auditor...")
    mcp.run()
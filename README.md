# AVES Security Auditor

An MCP server that audits a public HTTPS website's TLS certificate and HTTP security
headers. It exposes one tool, `website_security_audit`, so an MCP client such as Hermes
can audit a URL in a single call.

## What it checks

- **TLS certificate** — chain validation, issuer, and days remaining until expiry
  (connects to port 443 with a 5-second timeout).
- **HTTP security headers** — on the final response after redirects:
  - Strict-Transport-Security
  - Content-Security-Policy
  - X-Content-Type-Options
  - X-Frame-Options
  - Referrer-Policy
  - Permissions-Policy

## Requirements

- Python 3.14+
- uv

## Setup

```sh
uv sync
```

Run the server over stdio:

```sh
uv run python -m server.main
```

## Hermes configuration

Add this to `~/.hermes/config.yaml` (replace the path):

```yaml
mcp_servers:
  aves:
    command: uv
    args:
      - run
      - --directory
      - /path/to/aves-mcp-server
      - python
      - -m
      - server.main
    enabled: true
```

Verify with `hermes mcp get aves --probe`. The tool is then available as
`aves:website_security_audit`.

## Usage

Call the tool with one argument:

```json
{"url": "https://example.com"}
```

It returns JSON shaped like:

```json
{
  "url": "https://example.com/",
  "tls": {
    "hostname": "example.com",
    "valid": true,
    "issuer": "Let's Encrypt",
    "expires_in_days": 45,
    "status": "Valid"
  },
  "headers": {
    "url": "https://example.com/",
    "status_code": 200,
    "headers": {
      "strict-transport-security": {
        "name": "HSTS",
        "present": true,
        "value": "max-age=63072000"
      }
    }
  }
}
```

Each header entry has `name`, `present`, and `value` (`null` when absent).

## Limits

- Only public HTTPS hostnames on port 443. Plain HTTP, non-standard ports, localhost,
  IP addresses, and non-public addresses are rejected.
- One request per audit; redirects are followed. No JavaScript rendering, crawling,
  login, or per-page testing.
- TLS coverage is certificate validation and expiry only. It does not test protocol
  versions, cipher suites, or full TLS configuration.
- Six headers are checked; a missing header is not proof of a vulnerability.
- 5-second timeouts for the connection and HTTP request.

Use it only on sites you own or have permission to test.

## Development

The tests are smoke scripts, not pytest:

```sh
uv run python tests/test_url_validator.py
uv run python tests/test_headers.py
```

Layout:

- `server/main.py` — MCP server and tool definition
- `server/tools/website_audit.py` — orchestration
- `server/security/` — URL validation, TLS check, header check
- `tests/` — smoke scripts

Part of the Aves training program (Week 4: build an MCP tool Hermes can call).
from server.security.url_validator import validate_url


test_urls = [
    "https://google.com",
    "http://google.com",
    "https://localhost",
    "https://192.168.1.1",
    "https://google.com:8080",
]

for url in test_urls:
    try:
        result = validate_url(url)
        print(f"[PASS] {result}")

    except ValueError as error:
        print(f"[REJECTED] {url} -> {error}")
import requests

urls = [
    "https://google.com",
    "https://github.com",
    "https://example.com",
    "https://invalid-url-test.com"
]

for url in urls:
    try:
        response = requests.get(url, timeout=5)
        print(f"[+] {url} -> {response.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"[-] {url} -> ERROR: {e}")

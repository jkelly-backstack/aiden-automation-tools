#!/usr/bin/env python3
"""Simple URL status checker."""

import sys
try:
    import requests
except ImportError:
    print("Install requests: pip install requests")
    sys.exit(1)

def check_url(url: str) -> int:
    """Check URL and return status code."""
    try:
        r = requests.get(url, timeout=10)
        return r.status_code
    except:
        return 0

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python url_status.py <url>")
    else:
        status = check_url(sys.argv[1])
        print(f"{sys.argv[1]}: {status}")

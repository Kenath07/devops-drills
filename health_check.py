#!/usr/bin/env python3
"""Usage: python3 health_check.py [url]
Exit 0 if the URL returns HTTP 200, exit 1 otherwise."""
import sys
import time
import urllib.request
import urllib.error

url = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8765/"
start = time.time()
try:
    with urllib.request.urlopen(url, timeout=5) as response:
        elapsed_ms = int((time.time() - start) * 1000)
        if response.status == 200:
            print(f"OK 200 {url} {elapsed_ms}ms")
            sys.exit(0)
        print(f"FAIL {url} status={response.status}")
        sys.exit(1)
except Exception as error:
    print(f"FAIL {url} {error}")
    sys.exit(1)

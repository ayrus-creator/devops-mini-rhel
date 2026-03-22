#!/usr/bin/env python3
"""
healthcheck.py
Checks if a URL is healthy by sending an HTTP GET request.
"""

import argparse
import sys
import time
from urllib import request, error

def check(url, timeout):
    start_time = time.time()
    try:
        with request.urlopen(url, timeout=timeout) as resp:
            status_code = resp.getcode()
            latency_ms = int((time.time() - start_time) * 1000)
            is_healthy = (200 <= status_code < 300)
            return is_healthy, status_code, latency_ms
    except error.URLError as e:
        latency_ms = int((time.time() - start_time) * 1000)
        return False, getattr(e, 'code', 0), latency_ms

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Simple HTTP healthcheck script")
    parser.add_argument("--url", required=True)
    parser.add_argument("--timeout", type=float, default=3.0)
    args = parser.parse_args()

    ok, status, latency = check(args.url, args.timeout)
    print(f"HEALTHCHECK url={args.url} status={status} latency_ms={latency} ok={ok}")
    sys.exit(0 if ok else 2)


        

#!/usr/bin/env python3
"""
log_scan.py
Scans a log file for ERRORs or higher severity within the last N seconds.
"""

import argparse
import time
import sys
import re

# Valid severity levels in increasing order
LEVELS = ["DEBUG", "INFO", "WARN", "ERROR", "CRITICAL"]

# Regex to match log line format: "timestamp - LEVEL - message"
LOG_PATTERN = re.compile(r"^(?P<ts>\d+\.\d+)\s+-\s+(?P<level>[A-Z]+)\s+-\s+(?P<msg>.*)$")

def scan_logs(path, min_level, window_seconds):
    """
    Reads the log file line by line, parses each entry, and counts matching errors.
    """
    now = time.time()
    cutoff = now - window_seconds
    error_count = 0

    try:
        with open(path, "r", errors="ignore") as f:
            for line in f:
                line = line.strip()
                match = LOG_PATTERN.match(line)
                if not match:
                    continue

                # Extract parts from regex groups
                ts = float(match.group("ts"))
                level = match.group("level")
                msg = match.group("msg")

                # Skip old logs outside the time window
                if ts < cutoff:
                    continue

                # Compare severity levels
                if LEVELS.index(level) >= LEVELS.index(min_level):
                    error_count += 1

    except FileNotFoundError:
        print(f"ERROR: Log file '{path}' not found.")
        sys.exit(1)

    # Final summary output
    print(f"LOG_SCAN file={path} level>={min_level} window={window_seconds}s errors={error_count}")

    # Exit codes used in monitoring/CI systems
    # 0 = OK (no issues)
    # 3 = CRITICAL (issues found)
    sys.exit(0 if error_count == 0 else 3)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Scan logs for errors within time window.")
    parser.add_argument("--file", required=True, help="Path to log file")
    parser.add_argument("--error-level", default="ERROR", choices=LEVELS)
    parser.add_argument("--window", type=int, default=300, help="Seconds to look back")

    args = parser.parse_args()
    scan_logs(args.file, args.error_level, args.window)

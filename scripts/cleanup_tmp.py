#!/usr/bin/env python3
"""
cleanup_tmp.py
Deletes temporary or log files older than N days.
"""

import argparse
import os
import time
import fnmatch

def should_delete(filename, patterns):
    """Return True if filename matches any suffix pattern."""
    return any(fnmatch.fnmatch(filename, f"*{p}") for p in patterns)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Delete old temporary/log files by pattern and age.")
    parser.add_argument("--paths", required=True, help="Comma-separated list of directories")
    parser.add_argument("--pattern", default=".tmp,.log", help="Comma-separated list of file suffixes")
    parser.add_argument("--older-than", type=int, default=7, help="Age in days")

    args = parser.parse_args()

    # Convert flags into lists
    paths = args.paths.split(",")
    patterns = [p.strip() for p in args.pattern.split(",") if p.strip()]
    cutoff = time.time() - (args.older_than * 86400)

    scanned = 0
    deleted = 0

    for root in paths:
        for dirpath, _, files in os.walk(root):
            for fname in files:
                scanned += 1
                fullpath = os.path.join(dirpath, fname)

                try:
                    stat = os.stat(fullpath)
                except FileNotFoundError:
                    continue

                # If file is older than cutoff AND matches suffix
                if stat.st_mtime < cutoff and should_delete(fname, patterns):
                    try:
                        os.remove(fullpath)
                        deleted += 1
                    except PermissionError:
                        pass

    print(f"CLEANUP paths={paths} patterns={patterns} older_than_days={args.older_than} "
          f"scanned={scanned} deleted={deleted}")

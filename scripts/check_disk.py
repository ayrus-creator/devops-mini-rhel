#!/usr/bin/env python3
"""
check_disk.py
Monitors disk usage and alerts if usage exceeds a threshold.
"""

import argparse
import shutil
import sys

def human(pct):
    """Format percentage with one decimal place."""
    return f"{pct:.1f}%"

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Check disk usage for mount points.")
    parser.add_argument("--mounts", default="/", help="Comma-separated list of mount points")
    parser.add_argument("--threshold", type=float, default=85.0, help="Threshold percentage")
    parser.add_argument("--prom", action="store_true", help="Print Prometheus-style metrics")

    args = parser.parse_args()
    mounts = args.mounts.split(",")

    bad_count = 0

    for mount in mounts:
        usage = shutil.disk_usage(mount)
        pct_used = (usage.used / usage.total) * 100

        if args.prom:
            # Prometheus metric naming rules: replace "/" with "_"
            mount_label = mount.replace("/", "_") or "root"
            print(f'check_disk_usage{{mount="{mount}"}} {pct_used:.2f}')
        else:
            print(f"DISK mount={mount} used={human(pct_used)}")

        if pct_used >= args.threshold:
            bad_count += 1

    # Exit code: 0 = OK, 4 = critical (disk usage high)
    sys.exit(0 if bad_count == 0 else 4)

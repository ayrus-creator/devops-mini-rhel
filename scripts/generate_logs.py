#!/usr/bin/env python3
"""
generate_logs.py
Continuously prints random log messages with timestamps and severity.
Use: python3 generate_logs.py >> app.log
"""

import time
import random

LEVELS = ["DEBUG", "INFO", "WARN", "ERROR", "CRITICAL"]

MESSAGES = [
    "User login attempt",
    "Database query took too long",
    "Cache miss occurred",
    "Payment API returned 500",
    "Disk usage high",
    "Configuration loaded",
    "Background task executed",
    "Unexpected input received",
]

while True:
    
    ts = time.time()   

    level = random.choice(LEVELS)

    msg = random.choice(MESSAGES)

    print(f"{ts} - {level} - {msg}")

    time.sleep(0.2)

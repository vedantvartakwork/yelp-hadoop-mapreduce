#!/usr/bin/env python3
"""
Mapper for Hadoop Streaming: Yelp Monthly Trends
Reads JSON lines from stdin, extracts month (YYYY-MM) and stars, outputs: month \t stars
Skips malformed JSON or missing fields.
"""

import sys
import json

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    try:
        review = json.loads(line)
        date_str = review.get("date")
        stars = review.get("stars")
        if not date_str or stars is None:
            continue
        # Extract month: YYYY-MM
        month = date_str[:7]
        print("{}\t{}".format(month, stars))
    except (json.JSONDecodeError, ValueError, TypeError):
        continue
#!/usr/bin/env python3
"""
Reducer for Hadoop Streaming: Yelp Monthly Trends
Reads sorted input (month \t stars), aggregates per month, outputs: month \t review_count \t avg_stars
"""

import sys

current_month = None
count = 0
total_stars = 0.0

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    try:
        month, stars = line.split('\t', 1)
        stars = float(stars)
    except ValueError:
        continue
    
    if current_month == month:
        count += 1
        total_stars += stars
    else:
        if current_month is not None:
            avg_stars = round(total_stars / count, 4) if count > 0 else 0.0
            print("{}\t{}\t{}".format(current_month, count, avg_stars))
        current_month = month
        count = 1
        total_stars = stars

# Don't forget the last group
if current_month is not None:
    avg_stars = round(total_stars / count, 4) if count > 0 else 0.0
    print("{}\t{}\t{}".format(current_month, count, avg_stars))
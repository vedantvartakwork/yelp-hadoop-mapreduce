#!/usr/bin/env python3
"""
Yelp Review Trend Analyzer (MapReduce using mrjob)

Input:
- Yelp Academic Dataset reviews file (JSON Lines)
- Each line is a JSON object that includes:
  - "date": "YYYY-MM-DD HH:MM:SS"
  - "stars": numeric rating

Output:
- For each month (YYYY-MM), compute:
  - review_count (total number of reviews in that month)
  - avg_stars (average rating in that month)

MapReduce Design:
- Mapper:
    Parse JSON -> extract month (YYYY-MM) -> emit:
      key = month
      value = (count=1, stars)
- Reducer:
    For each month, sum counts and sum stars -> compute avg -> emit result
"""

import json
from mrjob.job import MRJob
from mrjob.step import MRStep


class YelpMonthlyTrends(MRJob):
    """mrjob MapReduce job to compute monthly review volume and avg rating."""

    def steps(self):
        return [
            MRStep(
                mapper=self.mapper_extract_month,
                reducer=self.reducer_count_and_avg
            )
        ]

    def mapper_extract_month(self, _, line):
        """Parse each review JSON line and emit (month, (1, stars))."""
        try:
            review = json.loads(line)
        except Exception:
            # Skip malformed JSON
            return

        date_str = review.get("date")
        stars = review.get("stars")

        if not date_str or stars is None:
            # Skip records missing required fields
            return

        # Yelp date format usually: "YYYY-MM-DD HH:MM:SS"
        month = str(date_str)[:7]  # YYYY-MM

        try:
            yield month, (1, float(stars))
        except Exception:
            return

    def reducer_count_and_avg(self, month, values):
        """Aggregate count and average stars for each month."""
        total_count = 0
        total_stars = 0.0

        for count, stars in values:
            total_count += int(count)
            total_stars += float(stars)

        avg_stars = (total_stars / total_count) if total_count else 0.0

        yield month, {
            "review_count": total_count,
            "avg_stars": round(avg_stars, 4)
        }


if __name__ == "__main__":
    YelpMonthlyTrends.run()

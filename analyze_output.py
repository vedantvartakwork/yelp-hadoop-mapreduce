import json
import sys

def main():
    """
    Reads mrjob JSON output (lines of key\tvalue) from stdin or file.
    Prints top 5 months by review_count (desc), top 5 by avg_stars (desc), and total months.
    """
    data = []
    
    # Read from stdin (or file if provided)
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            # Split on tab - handle both JSON format (mrjob) and tab-separated (streaming)
            parts = line.split('\t')
            if len(parts) == 3:  # Streaming format: month\tcount\tavg
                month = parts[0]
                count = int(parts[1])
                avg = float(parts[2])
                value = {"review_count": count, "avg_stars": avg}
                data.append((month, value))
            elif len(parts) == 2:  # mrjob format: "key"\t{"review_count":..., "avg_stars":...}
                key = json.loads(parts[0])  # key is string, but json.loads to handle quotes
                value = json.loads(parts[1])
                data.append((key, value))
            else:
                continue
        except (json.JSONDecodeError, ValueError, IndexError):
            continue  # Skip malformed lines
    
    if not data:
        print("No valid data found.")
        return
    
    # Sort for top 5 by review_count (descending)
    top_count = sorted(data, key=lambda x: x[1]['review_count'], reverse=True)[:5]
    
    # Sort for top 5 by avg_stars (descending)
    top_stars = sorted(data, key=lambda x: x[1]['avg_stars'], reverse=True)[:5]
    
    # Total months
    total_months = len(data)
    
    # Print results
    print("Top 5 months by review_count (descending):")
    for month, stats in top_count:
        print(f"  {month}: {stats['review_count']} reviews")
    
    print("\nTop 5 months by avg_stars (descending):")
    for month, stats in top_stars:
        print(f"  {month}: {stats['avg_stars']} avg stars")
    
    print(f"\nTotal months processed: {total_months}")

if __name__ == '__main__':
    main()

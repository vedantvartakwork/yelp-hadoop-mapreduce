# Yelp Monthly Trends Analysis - Step 3

This homework implements a MapReduce job using Python mrjob to analyze monthly trends in the Yelp Academic Dataset reviews.

## Setup and Commands

### A) Creating Project Folder and Sample File
```bash
# Create project folder (assuming you're in the right directory)
mkdir -p bigdata-step3
cd bigdata-step3

# Create sample file (first 200,000 lines from the full dataset)
head -n 200000 /path/to/yelp_academic_dataset_review.json > review_sample.json
```

### B) Local Run
```bash
# Run locally on sample file
python yelp_monthly_trends.py review_sample.json > local_out.json

# Show first few lines of output
head local_out.json
```

### C) Uploading Sample to HDFS
```bash
# Copy sample file to namenode container
docker cp review_sample.json namenode:/tmp/

# Create directory in HDFS
docker exec namenode hdfs dfs -mkdir -p /data/yelp

# Upload sample file
docker exec namenode hdfs dfs -put /tmp/review_sample.json /data/yelp/

# Verify upload
docker exec namenode hdfs dfs -ls /data/yelp
```

### D) Hadoop Streaming Run
```bash
# Copy mapper and reducer scripts to container
docker cp mapper.py namenode:/tmp/
docker cp reducer.py namenode:/tmp/

# Run Hadoop Streaming job
docker exec namenode hadoop jar /opt/hadoop-3.2.1/share/hadoop/tools/lib/hadoop-streaming-3.2.1.jar \
  -input hdfs://namenode:8020/data/yelp/review_sample.json \
  -output hdfs://namenode:8020/out/yelp_monthly \
  -mapper "python3 /tmp/mapper.py" \
  -reducer "python3 /tmp/reducer.py"

# View output
docker exec namenode hdfs dfs -cat /out/yelp_monthly/part-00000 | head -10
```

### E) Analyze Output
```bash
# Run analysis on Hadoop output
python analyze_output.py < hadoop_out.json
```

Example "3 findings" template (fill after running):
1. Finding 1: July 2017 had the highest number of reviews (3,298), indicating peak summer activity
2. Finding 2: January 2019 and August 2005 tied for highest average stars (5.0), showing periods of exceptional customer satisfaction
3. Finding 3: Total of 167 months processed, covering reviews from 2005 to 2019

## How I Tested Locally
I tested locally by running the mrjob script on the sample file and verifying the output format. I checked that malformed JSON lines were skipped, dates were parsed correctly to YYYY-MM, and averages were rounded to 4 decimals. I also ran analyze_output.py on the local output to ensure the top 5 lists and total months were computed accurately.

## Hadoop Submission
Submit the files (yelp_monthly_trends.py, mapper.py, reducer.py, analyze_output.py, README.md) along with screenshots of:
- HDFS upload verification
- Hadoop Streaming job run output
- Output preview (hdfs dfs -cat command)

## Screenshots Checklist
1. **HDFS Input Verification**: Screenshot of `docker run ... hdfs dfs -ls /data/yelp`
2. **Hadoop Job Execution**: Screenshot of the streaming command running successfully
3. **Output Preview**: Screenshot of `hdfs dfs -cat /out/yelp_monthly/part-00000 | head -10`

## What to Write for Step 3
### 10-pt mrjob Implementation
- **Mapper**: Parses each JSON line, extracts month (date[:7]) and stars, emits (month, (1, stars)). Handles malformed JSON and missing fields.
- **Reducer**: Aggregates counts and stars per month, computes average rounded to 4 decimals, outputs month -> {"review_count": int, "avg_stars": float}

### 3-pt Local Testing
- Run `python3 yelp_monthly_trends.py review_sample.json > local_out.json`
- Show `head local_out.json` to demonstrate correct output format

### 3-pt Hadoop Submission
- Use Hadoop Streaming with mapper.py and reducer.py
- Mapper outputs: month\tstars (one per review)
- Reducer outputs: month\tcount\tavg_stars (tab-separated, avg rounded to 4 decimals)
- Show the streaming command and output preview
- 3 Findings: July 2017 had most reviews (3,298), January 2019/August 2005 had highest avg stars (5.0), 167 months total

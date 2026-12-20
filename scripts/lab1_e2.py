"""Nhu cầu thuê xe trung bình theo giờ vào ngày làm việc."""
import csv
import json
import math
from collections import defaultdict
from pyspark.sql import functions as F
from common import ROOT, spark_session

source = ROOT / 'data/raw/hour.csv'
spark = spark_session('Lab1-E2')
try:
    df = spark.read.csv(str(source), header=True, inferSchema=True)
    query = (df.filter(F.col('workingday') == 1).groupBy('hr')
             .agg(F.avg('cnt').alias('avg_cnt'), F.count('*').alias('n'))
             .orderBy('hr'))
    query.show(24, truncate=False)
    result = [row.asDict() for row in query.collect()]
finally:
    spark.stop()

# Đối chiếu hai giờ bằng thư viện csv của Python, độc lập với Spark.
groups = defaultdict(list)
with source.open(encoding='utf-8', newline='') as f:
    for row in csv.DictReader(f):
        if row['workingday'] == '1':
            groups[int(row['hr'])].append(int(row['cnt']))

checks = []
for hour in (8, 17):
    counts = groups[hour]
    mean = sum(counts) / len(counts)
    row = next(row for row in result if row['hr'] == hour)
    assert row['n'] == len(counts)
    assert math.isclose(row['avg_cnt'], mean, rel_tol=1e-12)
    checks.append({'hr': hour, 'sum': sum(counts), 'n': len(counts), 'python_mean': mean,
                   'spark_mean': row['avg_cnt'], 'pass': True})

out = ROOT / 'reports/lab1/e2_hourly.json'
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps({'groups': result, 'checks': checks}, indent=2), encoding='utf-8')
print(json.dumps(checks, indent=2))

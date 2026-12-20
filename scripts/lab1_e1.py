"""So sánh thời gian xử lý của local[1] và local[2]."""
import json
import os
import statistics
import sys
from time import perf_counter
from pyspark.sql import SparkSession, functions as F
from common import ROOT

os.environ.setdefault('SPARK_LOCAL_IP', '127.0.0.1')
os.environ['PYSPARK_PYTHON'] = sys.executable
os.environ['PYSPARK_DRIVER_PYTHON'] = sys.executable


def workload(spark):
    data = spark.range(1_000_000, numPartitions=2)
    return (data.withColumn('grp', F.col('id') % 10)
            .groupBy('grp').agg(F.count('*').alias('n'), F.sum('id').alias('total'))
            .orderBy('grp').collect())


results = []
for master in ('local[1]', 'local[2]'):
    spark = (SparkSession.builder.appName('Lab1-E1')
             .master(master)
             .config('spark.sql.shuffle.partitions', '4')
             .config('spark.default.parallelism', '2')
             .config('spark.driver.memory', '2g')
             .config('spark.sql.session.timeZone', 'UTC')
             .getOrCreate())
    try:
        expected = workload(spark)
        partitions = spark.range(1_000_000, numPartitions=2).rdd.getNumPartitions()
        timings = []
        for _ in range(3):
            start = perf_counter()
            actual = workload(spark)
            timings.append(perf_counter() - start)
            assert actual == expected
        assert sum(row.n for row in expected) == 1_000_000
        results.append({'master': spark.sparkContext.master, 'rows': 1_000_000,
                        'partitions': partitions, 'seconds': timings,
                        'median_seconds': statistics.median(timings)})
    finally:
        spark.stop()

out = ROOT / 'reports/lab1/e1_parallelism.json'
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(results, indent=2), encoding='utf-8')
print(json.dumps(results, indent=2))

from pyspark.sql import SparkSession

REQUIRED = {"title", "authors", "publication_year", "domain", "venue",
            "keywords"}


def create_spark():
    return (SparkSession.builder
            .appName("ResearchPublicationTrendAnalyzer")
            .config("spark.sql.shuffle.partitions", "8")
            .getOrCreate())


def load_data(spark, path):
    if path.endswith(".csv"):
        df = spark.read.csv(path, header=True, inferSchema=True)
    elif path.endswith((".xlsx", ".xls")):
        import pandas as pd
        df = spark.createDataFrame(pd.read_excel(path))
    else:
        raise ValueError("Unsupported file type")
    missing = REQUIRED - set(df.columns)
    if missing:
        raise ValueError(f"Missing columns: {missing}")
    return df

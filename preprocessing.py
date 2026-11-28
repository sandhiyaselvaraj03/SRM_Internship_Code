from pyspark.sql import functions as F


def preprocess(df):
    df = df.dropDuplicates(["title", "publication_year"])
    df = df.dropna(subset=["title", "publication_year"])
    df = df.fillna({"domain": "Unknown", "venue": "Unknown"})
    df = df.withColumn("publication_year",
                       F.col("publication_year").cast("int"))
    df = df.withColumn("authors",
                       F.initcap(F.regexp_replace(F.trim(F.col("authors")),
                                                  r"\s+", " ")))
    df = df.withColumn("keywords", F.lower(F.trim(F.col("keywords"))))
    return df.cache()

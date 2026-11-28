from pyspark.sql import functions as F


def keyword_analysis(df, top_n=20):
    kw = df.withColumn("keyword",
                       F.trim(F.explode(F.split("keywords", ","))))
    top = (kw.groupBy("keyword").count()
           .orderBy(F.desc("count")).limit(top_n))
    by_year = kw.groupBy("keyword", "publication_year").count()
    latest = df.agg(F.max("publication_year")).collect()[0][0]
    recent = (by_year.filter(F.col("publication_year") >= latest - 2)
              .groupBy("keyword")
              .agg(F.sum("count").alias("recent_count"))
              .orderBy(F.desc("recent_count")).limit(top_n))
    return top, recent

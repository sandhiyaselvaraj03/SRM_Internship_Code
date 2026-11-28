from pyspark.sql import functions as F


def author_analysis(df, top_n=10):
    authors = df.withColumn("author",
                            F.trim(F.explode(F.split("authors", ","))))
    ranking = (authors.groupBy("author").count()
               .orderBy(F.desc("count")).limit(top_n))
    collab = (df.withColumn("num_authors",
                            F.size(F.split("authors", ",")))
              .groupBy("publication_year")
              .agg(F.round(F.avg("num_authors"), 2)
                   .alias("avg_authors"))
              .orderBy("publication_year"))
    return ranking, collab

from pyspark.sql import functions as F
from pyspark.sql.window import Window


def trend_analysis(df):
    yearly = (df.groupBy("publication_year").count()
              .orderBy("publication_year"))
    w = Window.orderBy("publication_year")
    return (yearly
            .withColumn("prev", F.lag("count").over(w))
            .withColumn("growth_rate",
                        F.round((F.col("count") - F.col("prev"))
                                / F.col("prev") * 100, 2))
            .withColumn("trend",
                        F.when(F.col("growth_rate").isNull(), "N/A")
                         .when(F.col("growth_rate") > 0, "Increasing")
                         .when(F.col("growth_rate") < 0, "Decreasing")
                         .otherwise("Stable")))

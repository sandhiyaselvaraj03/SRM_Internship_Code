from pyspark.sql import functions as F


def domain_analysis(df):
    domain_counts = (df.groupBy("domain").count()
                     .orderBy(F.desc("count")))
    domain_year = (df.groupBy("domain", "publication_year").count()
                   .orderBy("domain", "publication_year"))
    return domain_counts, domain_year

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

from config import DATA_PATH
from data_collection import create_spark, load_data
from preprocessing import preprocess
from trend_analysis import trend_analysis
from domain_analysis import domain_analysis
from author_analysis import author_analysis
from keyword_analysis import keyword_analysis
import visualization as viz


def main(path=DATA_PATH):
    os.makedirs("output/reports", exist_ok=True)
    spark = create_spark()
    df = preprocess(load_data(spark, path))

    yearly = trend_analysis(df)
    domain_counts, domain_year = domain_analysis(df)
    authors, collab = author_analysis(df)
    top_kw, emerging = keyword_analysis(df)

    viz.plot_yearly(yearly)
    viz.plot_domains(domain_counts)
    viz.plot_domain_pie(domain_counts)
    viz.plot_keywords(top_kw)

    yearly.toPandas().to_csv("output/reports/yearly.csv", index=False)
    domain_counts.toPandas().to_csv("output/reports/domains.csv",
                                    index=False)
    authors.toPandas().to_csv("output/reports/top_authors.csv",
                              index=False)
    top_kw.toPandas().to_csv("output/reports/top_keywords.csv",
                             index=False)
    emerging.toPandas().to_csv("output/reports/emerging_keywords.csv",
                               index=False)

    print("Total publications analyzed:", df.count())
    yearly.show()
    authors.show()
    top_kw.show()


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else DATA_PATH)

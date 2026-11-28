import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from pyspark.sql import SparkSession
from preprocessing import preprocess
from trend_analysis import trend_analysis

COLS = ["title", "authors", "publication_year", "domain", "venue",
        "keywords"]


class TestAnalyzer(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.spark = SparkSession.builder.master("local[1]").getOrCreate()

    def test_duplicates_removed(self):
        data = [("P1", "A", 2020, "ML", "V", "ml"),
                ("P1", "A", 2020, "ML", "V", "ml")]
        df = self.spark.createDataFrame(data, COLS)
        self.assertEqual(preprocess(df).count(), 1)

    def test_growth_rate(self):
        data = [("P1", "A", 2020, "ML", "V", "ml"),
                ("P2", "A", 2021, "ML", "V", "ml"),
                ("P3", "A", 2021, "ML", "V", "ml")]
        df = preprocess(self.spark.createDataFrame(data, COLS))
        rows = trend_analysis(df).collect()
        self.assertEqual(rows[1]["growth_rate"], 100.0)


if __name__ == "__main__":
    unittest.main()

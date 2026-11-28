# Research Publication Trend Analyzer Using Python and PySpark

Reads a publication dataset (CSV/Excel) and finds yearly trends, active
domains, top authors and frequent/emerging keywords. Charts are saved to
`output/charts/` and CSV reports to `output/reports/`.

## Requirements
- Python 3.x
- Java JDK 8 / 11 / 17 (needed by Spark)

## Run
```
pip install -r requirements.txt
python main.py                      # uses data/publications.csv
python main.py data/your_file.csv   # or your own dataset
python tests/test_analyzer.py       # unit tests
```

## Required columns
title, authors, publication_year, domain, venue, keywords

## Structure
- `src/data_collection.py`  Module 1: load and validate
- `src/preprocessing.py`    Module 2: clean
- `src/trend_analysis.py`   Module 3: yearly count, growth rate
- `src/domain_analysis.py`  Module 4: domain counts
- `src/author_analysis.py`  Module 5: author ranking, collaboration
- `src/keyword_analysis.py` Module 6: frequent and emerging keywords
- `src/visualization.py`    Module 7: charts
- `main.py`                 runs the full pipeline

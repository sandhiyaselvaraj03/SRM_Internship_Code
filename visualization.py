import os

import matplotlib
matplotlib.use("Agg")  # save charts to files without opening a window
import matplotlib.pyplot as plt
import plotly.express as px

CHART_DIR = "output/charts"


def _ensure_dir():
    os.makedirs(CHART_DIR, exist_ok=True)


def plot_yearly(yearly_df):
    _ensure_dir()
    pdf = yearly_df.toPandas()
    plt.figure(figsize=(8, 4))
    plt.plot(pdf["publication_year"], pdf["count"], marker="o")
    plt.title("Yearly Publication Trend")
    plt.xlabel("Year"); plt.ylabel("Number of Publications")
    plt.grid(True)
    plt.savefig(f"{CHART_DIR}/yearly_trend.png", dpi=150)
    plt.close()


def plot_domain_pie(domain_df):
    _ensure_dir()
    pdf = domain_df.toPandas()
    plt.figure(figsize=(6, 6))
    plt.pie(pdf["count"], labels=pdf["domain"], autopct="%1.1f%%")
    plt.title("Domain-wise Share of Publications")
    plt.savefig(f"{CHART_DIR}/domain_pie.png", dpi=150)
    plt.close()


def plot_domains(domain_df):
    _ensure_dir()
    pdf = domain_df.toPandas()
    fig = px.bar(pdf, x="domain", y="count",
                 title="Publications by Domain")
    fig.write_html(f"{CHART_DIR}/domains.html")


def plot_keywords(keyword_df):
    _ensure_dir()
    pdf = keyword_df.toPandas()
    plt.figure(figsize=(8, 5))
    plt.barh(pdf["keyword"], pdf["count"])
    plt.title("Top Keywords")
    plt.tight_layout()
    plt.savefig(f"{CHART_DIR}/keywords.png", dpi=150)
    plt.close()

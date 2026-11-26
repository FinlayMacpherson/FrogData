import matplotlib.pyplot as plt
import pandas as pd
from pygbif import occurrences

MONTH_LABELS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
                "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

"This Function sends a search request to GBIF using pygbif - result is then stored"
def count_records(**extra_filters):
    result = occurrences.search(
        scientificName="Pelophylax lessonae",
        country="GB",
        year="2010,2025",
        hasCoordinate=True,
        basisOfRecord="HUMAN_OBSERVATION",
        limit=0,
        **extra_filters,
    )
    return result["count"]

"count_records is looped 12 times here to create the table rows "
"and pandas is used to create a table from the associated dictionary"
def fetch_month_counts():
    rows = []
    for month in range(1, 13):
        n = count_records(month=month)
        rows.append({"month": month, "label": MONTH_LABELS[month - 1], "records": n})
        print(f"{MONTH_LABELS[month - 1]}: {n} records")
    return pd.DataFrame(rows)

"Defines a function to check how many records do not have a valid month"
"I think this works I've not checked it with deliberately bad data"
def check_quality(counts):
    total = count_records()
    with_month = int(counts["records"].sum())
    missing = total - with_month
    print(f"Total records: {total}")
    print(f"Records with a valid month: {with_month}")
    print(f"Records with a missing month: {missing} ({missing / total:.1%})")

"Draw a bar chart using matplotlib and all the coordinates"
def plot_by_month(counts):
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.bar(counts["label"], counts["records"], color="green")
    ax.set_title("Pond frog records by month, UK, 2010-2025")
    ax.set_xlabel("Month")
    ax.set_ylabel("Number of records")
    fig.text(0.01, 0.01, "Source - GBIF (human observations)", fontsize=8)
    fig.tight_layout()
    fig.savefig("frog_seasonality.png", dpi=150)
    print(f"Saved chart to {"frog_seasonality.png"}")


def main():
    counts = fetch_month_counts()
    check_quality(counts)
    counts.to_csv("month_counts.csv", index=False)
    plot_by_month(counts)


if __name__ == "__main__":
    main()

"Could also add a function to let someone running the script select from a list of species"
"And add more data options for the data table"
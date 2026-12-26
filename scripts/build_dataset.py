"""Build the project dataset from the raw Kaggle file."""

import csv
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data" / "raw" / "apartments_pl_2024_06.csv"
TARGET = ROOT / "data" / "processed" / "apartments.csv"

# Columns of the new dataset, in order (a new "id" column is added first)
COLUMNS = [
    "city",
    "squareMeters",
    "rooms",
    "floor",
    "floorCount",
    "buildYear",
    "ownership",
    "centreDistance",
    "poiCount",
    "pharmacyDistance",
    "hasParkingSpace",
    "hasElevator",
    "price",
]

# Ownership types to keep (the third type has only 3 rows)
OWNERSHIP_TYPES = {"condominium", "cooperative"}

# Number of most frequent cities to keep
N_CITIES = 5


def main() -> None:
    with SOURCE.open(newline="", encoding="utf-8") as f:
        raw_rows = list(csv.DictReader(f))

    city_counts = Counter(row["city"] for row in raw_rows)
    top_cities = {city for city, _ in city_counts.most_common(N_CITIES)}
    rows = [
        row
        for row in raw_rows
        if row["city"] in top_cities and row["ownership"] in OWNERSHIP_TYPES
    ]

    TARGET.parent.mkdir(parents=True, exist_ok=True)
    with TARGET.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["id", *COLUMNS])
        for new_id, row in enumerate(rows, start=1):
            writer.writerow([new_id, *(row[column] for column in COLUMNS)])

    print(
        f"Saved: {TARGET.relative_to(ROOT)} "
        f"({len(rows)} rows, {len(COLUMNS) + 1} columns)"
    )
    print(f"Rows kept: {len(rows) / len(raw_rows):.1%} of the original dataset")


if __name__ == "__main__":
    main()

"""Print the mean seedling count per occupied plot for each species."""

import csv
from collections import defaultdict
from pathlib import Path
from statistics import mean

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "seedling_counts.csv"


def load_counts(path):
    """Return a mapping of species to its list of seedling counts.

    An empty count is a missing observation: it is skipped, never read as zero.
    """
    counts = defaultdict(list)
    with open(path, newline="") as handle:
        for row in csv.DictReader(handle):
            if row["seedling_count"].strip():
                counts[row["species"]].append(int(row["seedling_count"]))
    return counts


def main():
    counts = load_counts(DATA_FILE)
    print(f"{'species':<12} {'plots':>5} {'mean':>7}")
    for species in sorted(counts):
        values = [value for value in counts[species] if value > 0]
        print(f"{species:<12} {len(values):>5} {mean(values):>7.1f}")


if __name__ == "__main__":
    main()

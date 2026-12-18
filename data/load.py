"""Run python data/load.py to check local CSVs, or import batches to read one table."""
# /// script
# dependencies = ["pandas>=2.2"]
# ///
from pathlib import Path

import pandas as pd

DATA = Path(__file__).resolve().parent


def batches(table, rows=50_000):
    """Yield pandas DataFrames for a CSV named without its extension."""
    with pd.read_csv(DATA / f"{table}.csv", chunksize=rows, low_memory=False) as reader:
        yield from reader


if __name__ == "__main__":
    files = sorted(DATA.glob("*.csv"))
    if not files:
        raise SystemExit("Place your competition CSVs in data/ first.")
    for path in files:
        count = sum(len(frame) for frame in batches(path.stem))
        print(f"{path.name}: {count:,} rows")

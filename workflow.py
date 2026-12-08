"""Run the GEE-Research-Toolkit workflow on a local input file."""

import argparse
import csv
import json
from pathlib import Path

from datetime import date
from demo import date_window


def summarize(rows):
    windows = {}
    for row in rows:
        label = row["label"].strip()
        if not label or label in windows:
            raise ValueError("Window labels must be nonempty and unique")
        start, end = date_window(row["start"], row["end"])
        windows[label] = {
            "label": label,
            "start": start,
            "end_exclusive": end,
            "duration_days": (date.fromisoformat(end) - date.fromisoformat(start)).days,
        }
    return list(windows.values())


SAMPLE = Path(__file__).parent / "examples" / "date_windows.csv"


REQUIRED_COLUMNS = ('label', 'start', 'end')


def load_input(path):
    with path.open(encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        missing = set(REQUIRED_COLUMNS).difference(reader.fieldnames or [])
        if missing:
            raise ValueError("Missing columns: " + ", ".join(sorted(missing)))
        rows = list(reader)
        if any(None in row or any(row[column] is None for column in REQUIRED_COLUMNS) for row in rows):
            raise ValueError("Row does not match the CSV header")
        return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, nargs="?", default=SAMPLE)
    args = parser.parse_args()
    try:
        result = summarize(load_input(args.input))
        print(json.dumps(result, indent=2, allow_nan=False))
    except (OSError, ValueError) as error:
        parser.exit(2, f"Input error: {error}\n")


if __name__ == "__main__":
    raise SystemExit(main())

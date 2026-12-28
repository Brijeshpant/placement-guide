"""Create your private trackers in my/, which Git ignores.

    python3 tools/start.py --start 2027-01-04

Existing files in my/ are never overwritten.
"""
import argparse
import csv
import shutil
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def next_monday(today):
    return today + timedelta(days=(7 - today.weekday()) % 7)


def main():
    parser = argparse.ArgumentParser(description="Set up your private trackers.")
    parser.add_argument("--start", type=date.fromisoformat, default=next_monday(date.today()),
                        help="first day of week 1, as YYYY-MM-DD (default: next Monday)")
    start = parser.parse_args().start
    target = ROOT / "my"
    target.mkdir(exist_ok=True)

    for source in sorted((ROOT / "templates").glob("*")):
        copy = target / source.name
        if copy.exists():
            print("kept   ", copy.relative_to(ROOT))
            continue
        if source.name == "weekly-progress.csv":
            with open(source, newline="", encoding="utf-8") as f:
                rows = list(csv.reader(f))
            for i, row in enumerate(rows[1:]):
                row[1] = (start + timedelta(weeks=i)).isoformat()
            with open(copy, "w", newline="", encoding="utf-8") as f:
                csv.writer(f).writerows(rows)
        else:
            shutil.copy(source, copy)
        print("created", copy.relative_to(ROOT))
    print(f"\nWeek 1 starts {start:%d %B %Y}. Fill in my/profile.md first.")


if __name__ == "__main__":
    main()

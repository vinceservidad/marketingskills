#!/usr/bin/env python3
"""Customer (logo) retention from a customer log with a start and an optional end month.

  python3 retention.py clients.csv 2026-10                      as-of month (customers with no end are active)
  python3 retention.py clients.csv 2026-10 segment              also split by a column

Columns: start_month and end_month (YYYY-MM). Rows starting with # are ignored.
The as-of month includes starts and ends in that month. Later starts are omitted,
and customers with blank or later ends are active at the cutoff.
Prints, per start-year cohort: customers, still active, and retention at 3, 6, 12 and 24 months counted only
over customers old enough to have reached that age (the denominator is shown). Also tenure to date: median over
all customers and over customers who started at least 12 months before the as-of month. Active customers'
tenure is still growing (censored), so a median tenure is not a lifetime.
"""
import collections
import csv
import re
import sys
from pathlib import Path


def months(value, label):
    value = (value or "").strip()
    if not re.fullmatch(r"[0-9]{4}-(0[1-9]|1[0-2])", value) or value.startswith("0000-"):
        sys.exit(f"invalid {label}: expected YYYY-MM, got {value!r}")
    year, month = map(int, value.split("-"))
    return year * 12 + month


def median(xs):
    xs = sorted(xs)
    if not xs:
        return None
    n = len(xs)
    return xs[n // 2] if n % 2 else (xs[n // 2 - 1] + xs[n // 2]) / 2


def table(label, rows, asof, cutoff):
    ended = [(row.get("reason_left") or "").strip() or "(no reason)"
             for row, start, end in rows if end is not None and end <= cutoff]
    print(f"\n{label}: {len(rows)} customers, {len(rows) - len(ended)} active at {asof}")
    cohorts = collections.defaultdict(list)
    tenure = []
    old = []
    for row, start, end in rows:
        elapsed = min(end, cutoff) - start if end is not None else cutoff - start
        age_at_cutoff = cutoff - start
        cohorts[row["start_month"].strip()[:4]].append((age_at_cutoff, elapsed))
        tenure.append(elapsed)
        if age_at_cutoff >= 12:
            old.append(elapsed)

    for age in (3, 6, 12, 24):
        line = []
        for year in sorted(cohorts):
            eligible = [elapsed for age_at_cutoff, elapsed in cohorts[year] if age_at_cutoff >= age]
            kept = sum(elapsed >= age for elapsed in eligible)
            line.append(f"{year} {kept}/{len(eligible)}" if eligible else f"{year} too young")
        print(f"  retained at {age} months: " + "; ".join(line))
    print(f"  tenure to date (months): median all {median(tenure)} (n={len(tenure)}); "
          f"median of customers started 12+ months ago {median(old)} (n={len(old)})")
    if ended:
        reasons = collections.Counter(ended)
        print("  ended: " + "; ".join(f"{reason} {count}" for reason, count in reasons.most_common()))


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    path, asof = Path(sys.argv[1]), sys.argv[2]
    lines = [l for l in path.read_text(encoding="utf-8-sig", errors="replace").splitlines() if l.strip() and not l.lstrip().startswith("#")]
    cutoff = months(asof, "as-of month")
    rows = []
    groups = collections.defaultdict(list)
    reader = csv.DictReader(lines)
    by = sys.argv[3] if len(sys.argv) > 3 else None
    headers = reader.fieldnames or []
    if len(headers) != len(set(headers)):
        sys.exit("duplicate CSV headers")
    required = ["start_month", "end_month"]
    if by is not None:
        required.append(by)
    for column in required:
        if column not in headers:
            sys.exit(f"missing CSV column: {column}")
    for number, row in enumerate(reader, start=1):
        if None in row:
            sys.exit(f"extra fields in CSV data row {number}")
        if by is not None and row[by] is None:
            sys.exit(f"CSV data row {number} is missing a field for column: {by}")
        start = months(row["start_month"], f"start_month in CSV data row {number}")
        if row["end_month"] is None:
            sys.exit(f"CSV data row {number} is missing a field for column: end_month")
        end_month = row["end_month"].strip()
        end = months(end_month, f"end_month in CSV data row {number}") if end_month else None
        if end is not None and end < start:
            sys.exit(f"end_month precedes start_month in CSV data row {number}")
        if start <= cutoff:
            customer = (row, start, end)
            rows.append(customer)
            if by is not None:
                groups[row[by]].append(customer)
    table("all", rows, asof, cutoff)
    for group in sorted(groups):
        table(f"{by}={group}", groups[group], asof, cutoff)


if __name__ == "__main__":
    main()

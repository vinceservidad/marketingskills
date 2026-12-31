#!/usr/bin/env python3
"""Total numeric columns of a CSV export by group.

  python3 sum_by.py export.csv concept
  python3 sum_by.py export.csv concept spend_usd calls_qualified
  python3 sum_by.py export.csv concept --ratio spend_usd/calls_qualified --ratio clicks/impressions

Lines starting with # are ignored. Use "-" as the group to total the whole file.
When columns are omitted, any column other than the group with at least one
parseable number (including a non-finite number) is selected.
Rows with missing, invalid or non-finite values are counted as rejected. Totals
and ratios that depend on those values are unavailable unless you explicitly
choose --missing zero to substitute zeros for the rejected values.
"""
import argparse
import collections
import csv
import math
from pathlib import Path


def num(value):
    try:
        return float(str(value).replace(",", "").replace("$", "").replace("%", ""))
    except ValueError:
        return None


def ratio_columns(value):
    columns = value.split("/")
    if len(columns) != 2 or not all(columns):
        raise argparse.ArgumentTypeError("expected NUMERATOR/DENOMINATOR")
    return columns


def fmt(value):
    if not math.isfinite(value):
        return "n/a (non-finite result)"
    return f"{value:,.0f}" if value.is_integer() else f"{value:,.2f}"


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("path", type=Path)
    parser.add_argument("group")
    parser.add_argument("columns", nargs="*")
    parser.add_argument("--ratio", action="append", default=[], type=ratio_columns)
    parser.add_argument("--missing", choices=["withhold", "zero"], default="withhold")
    args = parser.parse_intermixed_args()

    lines = [line for line in args.path.read_text(encoding="utf-8-sig").splitlines()
             if line.strip() and not line.lstrip().startswith("#")]
    reader = csv.DictReader(lines)
    headers = reader.fieldnames or []
    requested = args.columns + [column for ratio in args.ratio for column in ratio]
    required = requested if args.group == "-" else [args.group, *requested]
    absent = list(dict.fromkeys(column for column in required if column not in headers))
    if absent:
        parser.error("missing CSV column(s): " + ", ".join(absent))
    if len(headers) != len(set(headers)):
        parser.error("duplicate CSV headers")
    rows = list(reader)
    if not rows:
        parser.error("no rows")

    numeric = args.columns or [
        column for column in headers
        if column != args.group and any(num(row[column]) is not None for row in rows)
    ]
    columns = list(dict.fromkeys(numeric + requested))
    groups = collections.defaultdict(list)
    for number, row in enumerate(rows, start=1):
        if None in row:
            parser.error(f"extra fields in CSV data row {number}")
        if args.group != "-" and row[args.group] is None:
            parser.error(f"missing group field in CSV data row {number}")
        key = "ALL" if args.group == "-" else row[args.group]
        groups[key].append(row)
    summaries = list(groups.items())
    if args.group != "-":
        summaries.append(("TOTAL", rows))

    for key, group_rows in summaries:
        totals = dict.fromkeys(columns, 0.0)
        missing = collections.Counter()
        rejected = 0
        for row in group_rows:
            invalid = False
            for column in columns:
                value = num(row[column])
                if value is None or not math.isfinite(value):
                    missing[column] += 1
                    invalid = True
                else:
                    totals[column] += value
            rejected += invalid

        unavailable = missing if args.missing == "withhold" else {}
        parts = [f"rows {len(group_rows)}", f"rejected rows {rejected}"]
        for column in numeric:
            value = "n/a (incomplete)" if column in unavailable else fmt(totals[column])
            parts.append(f"{column} {value}")
        for a, b in args.ratio:
            if a in unavailable or b in unavailable:
                value = "n/a (incomplete)"
            elif not math.isfinite(totals[a]) or not math.isfinite(totals[b]):
                value = "n/a (non-finite result)"
            else:
                value = fmt(totals[a] / totals[b]) if totals[b] else "n/a (0)"
            parts.append(f"{a}/{b} {value}")
        print(f"{key}: " + ", ".join(parts))


if __name__ == "__main__":
    main()

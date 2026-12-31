#!/usr/bin/env python3
"""Score a Sean Ellis survey exactly: share answering "Very disappointed", overall and by group.

  python3 pmf_score.py survey.csv                         auto-detects the disappointment column
  python3 pmf_score.py survey.csv q1_disappointment segment   answer column, then a column to split by

Rows starting with # are ignored. Answers like "N/A", "no longer use" or blank are excluded from the
denominator and counted separately from unrecognized answers. Prints n, counts per answer, the very-disappointed share and a 95%
Wilson interval, so a small sample is visible. The 40% line is Ellis's heuristic, not a law: report the
number and its n, never "PMF achieved" from the score alone.
"""
import collections
import csv
import math
import sys
from pathlib import Path


def wilson(k, n, z=1.96):
    p = k / n
    d = 1 + z * z / n
    c = p + z * z / (2 * n)
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return ((c - h) / d, (c + h) / d)


VALID_ANSWERS = {
    "very disappointed": "very disappointed",
    "somewhat disappointed": "somewhat disappointed",
    "not disappointed": "not disappointed",
    "not disappointed (it isn't really that useful)": "not disappointed",
}
EXCLUDED_ANSWERS = {"", "na", "n/a", "no longer use", "n/a, i no longer use it"}


def report(label, answers):
    counts = collections.Counter()
    unrecognized = collections.Counter()
    excluded = 0
    for answer in answers:
        normalized = " ".join((answer or "").casefold().replace("’", "'").split())
        if normalized in EXCLUDED_ANSWERS:
            excluded += 1
        elif normalized in VALID_ANSWERS:
            counts[VALID_ANSWERS[normalized]] += 1
        else:
            unrecognized[normalized] += 1

    n = sum(counts.values())
    very = counts["very disappointed"]
    parts = [f"{label}: n={n} (excluded {excluded}, unrecognized {sum(unrecognized.values())})"]
    if n:
        lo, hi = wilson(very, n)
        parts.extend([f"very disappointed {very}/{n} = {very / n:.0%}", f"95% interval {lo:.0%} to {hi:.0%}"])
    else:
        parts.extend(["very disappointed n/a", "95% interval n/a"])
    parts.extend(f"{answer} {count}" for answer, count in counts.most_common())
    if unrecognized:
        parts.append("unrecognized: " + ", ".join(f"{answer!r} {count}" for answer, count in unrecognized.most_common()))
    print("; ".join(parts))


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    path = Path(sys.argv[1])
    lines = [l for l in path.read_text(encoding="utf-8-sig", errors="replace").splitlines() if l.strip() and not l.lstrip().startswith("#")]
    reader = csv.DictReader(lines)
    headers = reader.fieldnames or []
    if len(headers) != len(set(headers)):
        sys.exit("duplicate CSV headers")
    by = sys.argv[3] if len(sys.argv) > 3 else None
    if by is not None and by not in headers:
        sys.exit(f"missing CSV column: {by}")
    rows = list(reader)
    if not rows:
        sys.exit("no rows")
    col = sys.argv[2] if len(sys.argv) > 2 else next((c for c in headers if "disappoint" in c.lower()), None)
    if not col:
        sys.exit("name the answer column: python3 pmf_score.py survey.csv <column> [group column]")
    if col not in headers:
        sys.exit(f"missing CSV column: {col}")
    groups = collections.defaultdict(list)
    for number, row in enumerate(rows, start=1):
        if None in row:
            sys.exit(f"extra fields in CSV data row {number}")
        if row[col] is None:
            sys.exit(f"CSV data row {number} is missing a field for column: {col}")
        if by is not None:
            if row[by] is None:
                sys.exit(f"CSV data row {number} is missing a field for column: {by}")
            groups[row[by]].append(row[col])
    report("all", [row[col] for row in rows])
    for group in sorted(groups):
        report(f"{by}={group}", groups[group])


if __name__ == "__main__":
    main()

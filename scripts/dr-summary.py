#!/usr/bin/env python3
"""Starter learning template: summarise a disaster-recovery plan CSV.

Usage:
    python3 scripts/dr-summary.py disaster-recovery-plan-lite.csv
    python3 scripts/dr-summary.py disaster-recovery-plan-lite.csv --as-of 2026-12-03

Reads a CSV with columns: step_id, phase, step, system, priority,
status, owner, rto_hours, due_date, note. Status must be one of: Done,
In progress, Not started, Not applicable. Priority must be one of:
High, Medium, Low. Prints the total steps, the counts by status, by
phase and by priority, the completion percentage, the steps that are
overdue, the steps due within 14 and 30 days of the reference date,
and the high-priority steps that are not done yet. Sample data only;
it is not a production tool. Always verify the plan against the real
environment before trusting the list.
"""
import argparse
import csv
import datetime
import sys
from collections import defaultdict

VALID_STATUSES = ("Done", "In progress", "Not started", "Not applicable")
VALID_PRIORITIES = ("High", "Medium", "Low")
VALID_PHASES = ("Prepare", "Detect", "Recover", "Review")


def parse_date(text, line_no):
    try:
        return datetime.date.fromisoformat(text)
    except ValueError:
        print(f"Line {line_no}: bad date {text!r} (expected YYYY-MM-DD)",
              file=sys.stderr)
        return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", help="Path to the DR plan CSV")
    parser.add_argument("--as-of", default=None,
                        help="Reference date YYYY-MM-DD (default: today)")
    args = parser.parse_args()

    if args.as_of:
        try:
            today = datetime.date.fromisoformat(args.as_of)
        except ValueError:
            print(f"Bad --as-of date {args.as_of!r} (expected YYYY-MM-DD)",
                  file=sys.stderr)
            return 2
    else:
        today = datetime.date.today()

    rows = []
    errors = []
    with open(args.csv_file, newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        expected = {"step_id", "phase", "step", "system", "priority",
                    "status", "owner", "rto_hours", "due_date", "note"}
        if set(reader.fieldnames or []) != expected:
            print(f"Unexpected columns: {reader.fieldnames}", file=sys.stderr)
            print(f"Expected: {sorted(expected)}", file=sys.stderr)
            return 2
        for line_no, row in enumerate(reader, start=2):
            if row["status"] not in VALID_STATUSES:
                errors.append(f"Line {line_no}: bad status "
                              f"{row['status']!r}")
            if row["priority"] not in VALID_PRIORITIES:
                errors.append(f"Line {line_no}: bad priority "
                              f"{row['priority']!r}")
            if row["phase"] not in VALID_PHASES:
                errors.append(f"Line {line_no}: bad phase "
                              f"{row['phase']!r}")
            try:
                row["_rto"] = float(row["rto_hours"])
            except ValueError:
                errors.append(f"Line {line_no}: bad rto_hours "
                              f"{row['rto_hours']!r}")
                row["_rto"] = None
            row["_due"] = parse_date(row["due_date"], line_no)
            rows.append(row)

    if errors:
        print("Problems found:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    total = len(rows)
    by_status = defaultdict(int)
    by_phase = defaultdict(int)
    by_priority = defaultdict(int)
    for row in rows:
        by_status[row["status"]] += 1
        by_phase[row["phase"]] += 1
        by_priority[row["priority"]] += 1

    done = by_status["Done"]
    pct = (100.0 * done / total) if total else 0.0

    overdue = [r for r in rows
               if r["_due"] and r["_due"] < today
               and r["status"] != "Done"
               and r["status"] != "Not applicable"]
    due_14 = [r for r in rows
              if r["_due"] and today <= r["_due"] <= today +
              datetime.timedelta(days=14)
              and r["status"] != "Done"]
    due_30 = [r for r in rows
              if r["_due"] and today < r["_due"] <= today +
              datetime.timedelta(days=30)
              and r["status"] != "Done"]
    high_open = [r for r in rows if r["priority"] == "High"
                 and r["status"] != "Done"
                 and r["status"] != "Not applicable"]

    print(f"Disaster recovery plan summary (as of {today})")
    print(f"Total steps: {total}")
    print(f"Done: {done} ({pct:.1f}%)")
    print("By status:")
    for status in VALID_STATUSES:
        print(f"  {status}: {by_status[status]}")
    print("By phase:")
    for phase in VALID_PHASES:
        print(f"  {phase}: {by_phase[phase]}")
    print("By priority:")
    for priority in VALID_PRIORITIES:
        print(f"  {priority}: {by_priority[priority]}")
    print(f"Overdue steps: {len(overdue)}")
    for r in overdue:
        print(f"  {r['step_id']} — {r['step']} ({r['system']}, "
              f"due {r['due_date']})")
    print(f"Due within 14 days: {len(due_14)}")
    for r in due_14:
        print(f"  {r['step_id']} — {r['step']} ({r['system']}, "
              f"due {r['due_date']})")
    print(f"Due within 30 days: {len(due_30)}")
    for r in due_30:
        print(f"  {r['step_id']} — {r['step']} ({r['system']}, "
              f"due {r['due_date']})")
    print(f"High-priority steps not done yet: {len(high_open)}")
    for r in high_open:
        print(f"  {r['step_id']} — {r['step']} ({r['system']}, "
              f"{r['status']}, RTO {r['rto_hours']}h)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

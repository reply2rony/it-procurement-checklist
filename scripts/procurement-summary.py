#!/usr/bin/env python3
"""Starter learning template: summarise an IT procurement log CSV.

Usage:
    python3 scripts/procurement-summary.py it-procurement-checklist.csv
    python3 scripts/procurement-summary.py it-procurement-checklist.csv --as-of 2026-12-12

Reads a CSV with columns: item_id, item, category, requested_by,
requested_date, quotes_compared, estimated_cost, status, approver,
order_date, expected_delivery, received_date, priority, note.
Category must be one of: Hardware, Software, Network, Service,
Consumable. Status must be one of: Requested, Approved, Ordered,
Delivered, Received, Rejected. Priority must be one of: High, Medium,
Low. estimated_cost is a sample number only — it is not a real price.
Prints the total purchases, the counts by status and by category, the
total sample estimated cost of approved and ordered items, the orders
past their expected delivery date and not yet received, the approved
or ordered purchases with no approver recorded, and the high-priority
purchases still open. Sample data only; it is not a production tool.
Always verify the log against the real purchase record before
trusting it.
"""
import argparse
import csv
import datetime
import sys
from collections import defaultdict

VALID_CATEGORIES = ("Hardware", "Software", "Network", "Service",
                    "Consumable")
VALID_STATUSES = ("Requested", "Approved", "Ordered", "Delivered",
                  "Received", "Rejected")
VALID_PRIORITIES = ("High", "Medium", "Low")
OPEN_STATUSES = ("Requested", "Approved", "Ordered", "Delivered")


def parse_date(text, line_no):
    if not text.strip():
        return None
    try:
        return datetime.date.fromisoformat(text)
    except ValueError:
        print(f"Line {line_no}: bad date {text!r} (expected YYYY-MM-DD)",
              file=sys.stderr)
        return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", help="Path to the procurement log CSV")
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
        expected = {"item_id", "item", "category", "requested_by",
                    "requested_date", "quotes_compared",
                    "estimated_cost", "status", "approver", "order_date",
                    "expected_delivery", "received_date", "priority",
                    "note"}
        if set(reader.fieldnames or []) != expected:
            print(f"Unexpected columns: {reader.fieldnames}", file=sys.stderr)
            print(f"Expected: {sorted(expected)}", file=sys.stderr)
            return 2
        for line_no, row in enumerate(reader, start=2):
            if row["category"] not in VALID_CATEGORIES:
                errors.append(f"Line {line_no}: bad category {row['category']!r}")
            if row["status"] not in VALID_STATUSES:
                errors.append(f"Line {line_no}: bad status {row['status']!r}")
            if row["priority"] not in VALID_PRIORITIES:
                errors.append(f"Line {line_no}: bad priority {row['priority']!r}")
            try:
                cost = float(row["estimated_cost"])
                if cost < 0:
                    errors.append(f"Line {line_no}: negative cost {row['estimated_cost']!r}")
            except ValueError:
                errors.append(f"Line {line_no}: bad cost {row['estimated_cost']!r}")
                cost = 0.0
            row["_cost"] = cost
            row["_expected"] = parse_date(row["expected_delivery"], line_no)
            rows.append(row)

    if errors:
        print("Problems found:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    total = len(rows)
    by_status = defaultdict(int)
    by_category = defaultdict(int)
    for row in rows:
        by_status[row["status"]] += 1
        by_category[row["category"]] += 1

    committed = sum(r["_cost"] for r in rows
                    if r["status"] in ("Approved", "Ordered", "Delivered"))
    overdue = [r for r in rows
               if r["status"] in ("Ordered", "Delivered")
               and r["_expected"] and r["_expected"] < today
               and not r["received_date"].strip()]
    no_approver = [r for r in rows
                   if r["status"] in ("Approved", "Ordered", "Delivered")
                   and not r["approver"].strip()]
    high_open = [r for r in rows
                 if r["status"] in OPEN_STATUSES and r["priority"] == "High"]
    single_quote = [r for r in rows
                    if r["status"] in ("Approved", "Ordered")
                    and r["quotes_compared"].strip() == "1"]

    print(f"IT procurement summary (as of {today})")
    print(f"Total purchases: {total}")
    print("By status:")
    for status in VALID_STATUSES:
        print(f"  {status}: {by_status[status]}")
    print("By category:")
    for category in VALID_CATEGORIES:
        print(f"  {category}: {by_category[category]}")
    print(f"Sample estimated cost of approved/ordered items: {committed:.2f} (sample numbers only)")
    print(f"Orders past expected delivery and not yet received: {len(overdue)}")
    for r in overdue:
        print(f"  {r['item_id']} — {r['item']} (expected {r['expected_delivery']}, "
              f"status {r['status']}, {r['priority']} priority)")
    print(f"Approved/ordered purchases with no approver recorded: {len(no_approver)}")
    for r in no_approver:
        print(f"  {r['item_id']} — {r['item']} ({r['status']})")
    print(f"Open high-priority purchases: {len(high_open)}")
    for r in high_open:
        print(f"  {r['item_id']} — {r['item']} (status {r['status']}, "
              f"cost {r['estimated_cost']})")
    print(f"Approved/ordered purchases with only one quote compared: {len(single_quote)}")
    for r in single_quote:
        print(f"  {r['item_id']} — {r['item']} ({r['status']})")
    return 0


if __name__ == "__main__":
    sys.exit(main())

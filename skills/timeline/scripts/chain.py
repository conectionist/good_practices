#!/usr/bin/env python3
"""Turn steps with durations into a Markdown table with start and end times.

    python3 chain.py --start 17:34 < steps

One step a line: name | who | shortest | longest [| the steps it waits for, such as 2 or 2,3], in
minutes. Without the last field a step waits for the one before it; 0 stands for the start. Times are rounded to 5 minutes, except the given start.
"""

import argparse
import datetime
import sys


def minutes(low, high):
    def one(value):
        hours, rest = divmod(value, 60)
        return f"{hours} h {rest:02d}" if hours and rest else f"{hours} h" if hours else f"{rest} min"

    if low == high:
        return one(low)
    return f"{low}–{high} min" if high < 60 else f"{one(low)} to {one(high)}"


def clock(low, high, start):
    def one(moment):
        if moment != start:
            moment += datetime.timedelta(minutes=2, seconds=30)
            moment -= datetime.timedelta(minutes=moment.minute % 5, seconds=moment.second)
        return moment.strftime("%H:%M" if moment.date() == start.date() else "%a %H:%M")

    return one(low) if one(low) == one(high) else f"{one(low)}–{one(high)}"


def read_steps(lines):
    steps = []
    for number, line in enumerate((line for line in lines if line.strip()), 1):
        fields = [field.strip() for field in line.split("|")]
        if len(fields) not in (4, 5):
            sys.exit(f"step {number}: needs 4 or 5 fields, has {len(fields)}: {line.strip()}")
        try:
            low, high = int(fields[2]), int(fields[3])
            after = [int(step) for step in fields[4].split(",")] if len(fields) == 5 else [number - 1]
        except ValueError:
            sys.exit(f"step {number}: the times and the steps it waits for are whole numbers: {line.strip()}")
        if not 0 <= low <= high:
            sys.exit(f"step {number}: the shortest time comes first: {line.strip()}")
        if not all(0 <= step < number for step in after):
            sys.exit(f"step {number}: can only wait for earlier steps, or for 0, the start")
        steps.append((fields[0], fields[1], low, high, after))
    if not steps:
        sys.exit("no steps given")
    return steps


def main():
    parser = argparse.ArgumentParser(description="Turn steps with durations into a table with times.")
    parser.add_argument("--start", required=True, help="when the first step starts or started, as HH:MM")
    parser.add_argument("--date", help="the day it starts, as YYYY-MM-DD; today without it")
    options = parser.parse_args()
    try:
        day = datetime.date.fromisoformat(options.date) if options.date else datetime.date.today()
        start = datetime.datetime.combine(day, datetime.time.fromisoformat(options.start))
    except ValueError as problem:
        sys.exit(f"the start is not a time or a day: {problem}")

    steps = read_steps(sys.stdin)
    print("| # | Step | Who | Duration | Start | End |\n|---|---|---|---|---|---|")
    ends = [(start, start)]
    for number, (name, who, low, high, after) in enumerate(steps, 1):
        begins = max(ends[step][0] for step in after), max(ends[step][1] for step in after)
        ends.append((begins[0] + datetime.timedelta(minutes=low), begins[1] + datetime.timedelta(minutes=high)))
        mine = who.lower() == "you"
        name, who = (f"**{name}**", f"**{who}**") if mine else (name, who)
        length = minutes(low, high) + (", assumed" if mine else "")
        print(f"| {number} | {name} | {who} | {length} | {clock(*begins, start)} | {clock(*ends[-1], start)} |")


if __name__ == "__main__":
    main()

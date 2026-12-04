"""
Debugging drill 01: log stats

This code is BUGGY. It runs, but some answers are wrong and some lines crash.
Your job: run the tests, read the failures, find and fix every bug.
Don't rewrite it from scratch. Change as little as you can.

Each log line looks like:
    2026-12-04T10:00:01 GET /submissions 200 34ms

- parse_line(line)        -> (method, path, status, ms) with status and ms as ints
- status_counts(lines)    -> {status: count}, skipping blank lines
- slowest_paths(lines, n) -> n paths with the highest AVERAGE ms, slowest first,
                             as [(path, avg_ms), ...]
"""


def parse_line(line):
    parts = line.split()
    method = parts[1] 
    path = parts[2]
    status = int(parts[3]) #should be int, in the split its a string
    ms = int(parts[4][:-2]) #should be -2 because we need to remove the "ms" from the int
    return method, path, status, ms


def status_counts(lines):
    counts = {} #counts should be inside the function
    for line in lines:
        if not line.strip():
            continue
        _, _, status, _ = parse_line(line) 
        counts[status] = counts.get(status, 0) + 1
    return counts


def slowest_paths(lines, n):
    totals = {}
    for line in lines:
        if not line.strip():
            continue
        _, path, _, ms = parse_line(line)
        total, count = totals.get(path, (0, 0))
        totals[path] = (total + ms, count + 1)
    avgs = {p: t / c for p, (t, c) in totals.items()}
    return sorted(avgs.items(), key=lambda kv: kv[1], reverse=True)[:n] #low to high but needs to be high to low because high is slow and low is fast

#!/usr/bin/env python3
"""Fetch Advent of Code input and count the occurrence of each ID."""

from __future__ import annotations

import argparse
import os
import sys
from collections import Counter
from functools import reduce
from operator import mul
from pathlib import Path
from urllib.request import Request, urlopen

DEFAULT_URL = "https://adventofcode.com/2026/day/1/input"


def fetch_input(url: str, session: str | None) -> str:
    """Download input text, using an Advent of Code session cookie when provided."""
    headers = {"User-Agent": "CommonIdCounter/1.0"}
    if session:
        headers["Cookie"] = f"session={session}"

    request = Request(url, headers=headers)
    with urlopen(request, timeout=30) as response:
        return response.read().decode("utf-8")


def extract_ids(text: str) -> list[str]:
    """Extract IDs from whitespace- or comma-separated input lines."""
    ids: list[str] = []
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        ids.extend(part.strip() for part in line.replace("\t", " ").replace(",", " ").split())
    return ids


def sort_key(item: tuple[str, int]) -> tuple[int, str]:
    """Sort by descending count, then ascending ID as a stable tie-breaker."""
    id_value, count = item
    return (-count, id_value)


def main() -> int:
    parser = argparse.ArgumentParser(description="Count unique IDs in Advent of Code input.")
    parser.add_argument("--url", default=DEFAULT_URL, help="Input URL")
    parser.add_argument("--session", default=os.getenv("AOC_SESSION"), help="AoC session cookie")
    parser.add_argument("--input-file", type=Path, help="Read local input instead of fetching from the URL")
    args = parser.parse_args()

    try:
        text = args.input_file.read_text(encoding="utf-8") if args.input_file else fetch_input(args.url, args.session)
    except Exception as exc:
        print(f"Error: could not read input: {exc}", file=sys.stderr)
        print("Set AOC_SESSION or pass --session with your Advent of Code session cookie.", file=sys.stderr)
        return 1

    counts = Counter(extract_ids(text))
    if len(counts) < 3:
        print("Error: input contains fewer than three unique ID values.", file=sys.stderr)
        return 1

    top_ids = [id_value for id_value, _ in sorted(counts.items(), key=sort_key)[:3]]
    bottom_ids = [id_value for id_value, _ in sorted(counts.items(), key=lambda item: (item[1], item[0]), reverse=False)[:3]]
    try:
        top_product = reduce(mul, (int(id_value) for id_value in top_ids), 1)
        bottom_product = reduce(mul, (int(id_value) for id_value in bottom_ids), 1)
    except ValueError:
        print("Error: the top and bottom ID values must be numeric.", file=sys.stderr)
        return 1

    print(f"Product of Top 3 Ids: {top_product}")
    print(f"Product of Bottom 3 Ids: {bottom_product}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

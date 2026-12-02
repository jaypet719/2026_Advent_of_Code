#!/usr/bin/env python3
"""Read robot waypoints from a text file and process them one at a time."""

import sys
from pathlib import Path

REFERENCE_PATTERN = "roygbv"

def read_waypoints(path: Path) -> list[str]:
    """Return every non-whitespace character in the file as a list, e.g. "roygbv" -> ['r','o','y','g','b','v']."""
    text = path.read_text()
    return [ch for ch in text if not ch.isspace()]


def main() -> None:
    path = Path(sys.argv[1])
    waypoints = read_waypoints(path)
    print(f"Read {len(waypoints)} waypoints from {path.name}: {waypoints}")

    # Reference array: the 6-char pattern repeated once per waypoint -> length 7 * len(waypoints)
    reference = list(REFERENCE_PATTERN) * len(waypoints)
    #print(f"Reference ({len(reference)} chars): {reference}")

    # The robot starts just before the reference array (position -1). For each waypoint
    # it moves forward to the next matching char; the distance is how many chars it moved.
    position = 0
    total_length = 0
    for i, waypoint in enumerate(waypoints):
        try:
            next_position = reference.index(waypoint, position + 1)
        except ValueError:
            sys.exit(f"Waypoint {i} ({waypoint!r}) not found after position {position}")
        distance = next_position - position
        total_length += distance
        print(f"{i}: {waypoint} -> index {next_position}, moved {distance}, total {total_length}")
        position = next_position

    print(f"Total length travelled: {total_length}")


if __name__ == "__main__":
    main()

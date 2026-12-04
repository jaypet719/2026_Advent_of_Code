#!/usr/bin/env python3
"""Find squares (grid-aligned or rotated) whose 4 corners are all '#' characters."""

import sys
from pathlib import Path


def read_grid(path):
    """Read the file and turn each non-empty row into its own list of characters."""
    rows = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        line = line.rstrip("\n")
        if line:
            rows.append(list(line))
    return rows


def find_hashes(grid):
    """Compare every row array and collect the (row, col) position of each '#'."""
    return {
        (r, c)
        for r, row in enumerate(grid)
        for c, ch in enumerate(row)
        if ch == "#"
    }


def find_squares(hashes):
    """Return every square (grid-aligned or rotated) whose 4 corners are all '#'.

    Every pair of '#' positions is treated as one side of a candidate square.
    Rotating that side's vector (dr, dc) by 90 degrees gives (-dc, dr) or
    (dc, -dr), one for each side of the line the square could sit on; adding
    it to both endpoints gives the other two corners. A square is found once
    for each of its 4 sides, so results are de-duplicated by their sorted
    set of corners.
    Result is a sorted list of 4-tuples of (row, col) corners.
    """
    points = sorted(hashes)
    squares = set()
    for i, (r1, c1) in enumerate(points):
        for r2, c2 in points[i + 1:]:
            dr, dc = r2 - r1, c2 - c1
            for pr, pc in ((-dc, dr), (dc, -dr)):
                p3 = (r2 + pr, c2 + pc)
                p4 = (r1 + pr, c1 + pc)
                if p3 in hashes and p4 in hashes:
                    squares.add(tuple(sorted([(r1, c1), (r2, c2), p3, p4])))
    return sorted(squares)


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name("inputTest1.txt")
    grid = read_grid(path)

    print(f"File: {path}")
    for row in grid:
        print(row)

    hashes = find_hashes(grid)
    print(f"'#' positions (row, col): {sorted(hashes)}")

    squares = find_squares(hashes)
    for corners in squares:
        (r1, c1), (r2, c2) = corners[0], corners[1]
        side_sq = (r2 - r1) ** 2 + (c2 - c1) ** 2
        side = int(side_sq ** 0.5) if int(side_sq ** 0.5) ** 2 == side_sq else f"sqrt({side_sq})"
        kind = "grid-aligned" if r1 == r2 or c1 == c2 else "rotated"
        print(f"Square ({kind}): side {side}, corners {list(corners)}")
    print(f"Squares found: {len(squares)}")


if __name__ == "__main__":
    main()

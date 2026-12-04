#!/usr/bin/env python3
#Find squares (grid-aligned or rotated) whose 4 corners are all '#' characters

import sys
from pathlib import Path

#Read the file and put chars in each row into an array
def read_grid(path):
    rows = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        line = line.rstrip("\n")
        if line:
            rows.append(list(line))
    return rows

#Compare every array and collect the r,c position of each hash
def find_hashes(grid):
    return {
        (r, c)
        for r, row in enumerate(grid)
        for c, ch in enumerate(row)
        if ch == "#"
    }

#Return every square you find. start with identifying a "side" and then seeing if 
#there are any matching opposite "sides". return a list of 4 tups.
def find_squares(hashes):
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
    path = sys.argv[1]
    grid = read_grid(path)

    #print(f"File: {path}")
    #for row in grid:
    #    print(row)

    hashes = find_hashes(grid)
    #print(f"'#' positions (row, col): {sorted(hashes)}")

    squares = find_squares(hashes)
    for corners in squares:
        (r1, c1), (r2, c2) = corners[0], corners[1]
        side_sq = (r2 - r1) ** 2 + (c2 - c1) ** 2
        side = int(side_sq ** 0.5) if int(side_sq ** 0.5) ** 2 == side_sq else f"sqrt({side_sq})"
        #print(f"side {side}, corners {list(corners)}")
    print(f"Squares found: {len(squares)}")


if __name__ == "__main__":
    main()

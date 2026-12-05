#!/usr/bin/env python3

#reads a barcode string (containing chars and ? wildcards) from a file and finds the shortest repeating pattern that could regen it

import sys

#test every possible pattern and return the first one that does not conflict
def min_pattern_length(code):
    n = len(code)
    for p in range(1, n + 1):
        pattern = [None] * p
        ok = True
        for i, ch in enumerate(code):
            if ch == '?':
                continue
            slot = i % p
            if pattern[slot] is None:
                pattern[slot] = ch
            elif pattern[slot] != ch:
                ok = False
                break
        if ok:
            return p
    return n


def main():
    args = [a for a in sys.argv[1:] if a != '--separate']
    separate = '--separate' in sys.argv
    path = args[0] if args else 'input.txt'
    with open(path) as f:
        codes = [line.strip() for line in f if line.strip()]
    if not separate:
        # remove newlines and treat as one big code
        codes = [''.join(codes)]
        print(f"Barcode length: {len(codes[0])}")
    total = sum(min_pattern_length(c) for c in codes)
    print(f"Barcodes: {len(codes)}")
    print(f"Total instructions: {total}")


if __name__ == '__main__':
    main()

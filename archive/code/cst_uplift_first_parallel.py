"""Parallel exact first-realizer scan for positive uplift strips."""

import multiprocessing as mp
import sys


def bitlength3(weight):
    return (3 ** weight).bit_length()


def scan_range(args):
    lo, hi, length, weight, bl3 = args
    hits = 0
    first = 0
    endpoint = 0
    for seed in range(lo, hi + 1, 2):
        value = seed
        wt = 0
        ok = True
        bits_weight_remaining = weight
        for t in range(length):
            bit = value & 1
            wt += bit
            pl = t + 1
            if wt > weight or wt + (length - pl) < weight:
                ok = False
                break
            if pl < length and not pl < bl3[wt]:
                ok = False
                break
            value = (3 * value + 1) // 2 if bit else value // 2
        if ok and wt == weight:
            hits += 1
            if not first:
                first = seed
                endpoint = value
    return lo, hits, first, endpoint


def scan_parallel(length, weight, limit, workers=32, chunk=20001):
    if not (1 << length) < 3 ** weight < (1 << (length + 1)):
        raise ValueError("not an overcritical scale")
    bl3 = [bitlength3(w) for w in range(weight + 1)]
    starts = list(range(1, limit + 1, chunk * 2))
    jobs = []
    for start in starts:
        end = min(limit, start + (chunk - 1) * 2)
        jobs.append((start, end, length, weight, bl3))
    hits = 0
    first = 0
    endpoint = 0
    with mp.Pool(workers) as pool:
        for lo, h, f, v in pool.imap_unordered(scan_range, jobs):
            hits += h
            if f and (not first or f < first):
                first = f
                endpoint = v
    return {"length": length, "weight": weight, "limit": limit, "hits": hits, "first": first, "endpoint": endpoint}


def main():
    length, weight, limit = map(int, sys.argv[1:4])
    workers = int(sys.argv[4]) if len(sys.argv) > 4 else 32
    print(scan_parallel(length, weight, limit, workers))


if __name__ == "__main__":
    main()

"""Parallel maximum positive-prefix survival scan over small odd seeds."""
import json
import sys
import time
from multiprocessing import Pool


def scan_range(job):
    start, stop, cap = job
    powers3 = [1]
    for _ in range(cap + 2):
        powers3.append(powers3[-1] * 3)
    best_len = -1
    best_seed = 0
    histogram = [0] * (cap + 1)
    for seed in range(start, stop, 2):
        value = seed
        weight = 0
        positive = cap
        for t in range(1, cap + 1):
            bit = value & 1
            weight += bit
            if powers3[weight] < (1 << t):
                positive = t - 1
                break
            value = (3 * value + 1) // 2 if bit else value // 2
        histogram[positive] += 1
        if positive > best_len:
            best_len = positive
            best_seed = seed
    return best_len, best_seed, histogram


def scan(bound, cap=1000, processes=24):
    jobs = []
    width = max(2, ((bound + processes - 1) // processes) & ~1)
    seed = 1
    while seed < bound:
        stop = min(seed + width, bound)
        jobs.append((seed, stop, cap))
        seed = stop
    with Pool(processes=processes) as pool:
        rows = pool.map(scan_range, jobs)
    best_len, best_seed = max((row[0], row[1]) for row in rows)
    hist = [0] * (cap + 1)
    for _, _, h in rows:
        for i, n in enumerate(h):
            hist[i] += n
    tail = []
    run = 0
    for i in range(cap, -1, -1):
        run += hist[i]
        if run:
            tail.append((i, run))
    tail.reverse()
    return {
        "seed_bound": bound,
        "cap": cap,
        "max_positive_prefix_length": best_len,
        "argmax_seed": best_seed,
        "survival_tail": tail,
    }


def main():
    bound = int(sys.argv[1])
    cap = int(sys.argv[2]) if len(sys.argv) > 2 else 1000
    started = time.time()
    result = scan(bound, cap)
    result["seconds"] = time.time() - started
    print(json.dumps(result))


if __name__ == "__main__":
    main()

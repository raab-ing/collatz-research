#!/usr/bin/env python3
"""Replay six remaining set bits after the first high bit at weight eleven."""
import argparse
import json
from concurrent.futures import ThreadPoolExecutor
from subprocess import check_output
from weight_eleven_sparse_tail import stopping_time


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--worker", required=True)
    p.add_argument("--jobs", type=int, default=1)
    p.add_argument("--cap", type=int, default=2000)
    p.add_argument("--max-room", type=int, required=True)
    args = p.parse_args()
    keys = []
    for parent in (27, 71):
        for bit in range(42, stopping_time(parent, args.cap)):
            if (parent, bit) == (27, 56):  # exact one-odd merger
                continue
            root = parent + (1 << bit)
            room = stopping_time(root, args.cap) - (bit + 1)
            if room <= args.max_room:
                keys.append((parent, bit, root, room))

    def calculate(key):
        parent, bit, root, room = key
        p0, partials, completed, skipped, bound, literal, witness = map(
            int, check_output([args.worker, str(root), "6", str(args.cap),
                               str(bit + 1)]).split())
        if p0 != root:
            raise RuntimeError("worker echoed a different seed")
        return dict(parent=parent, bit=bit, room=room, partials=partials,
                    completed=completed, below_floor=skipped, bound=bound,
                    literal_max=literal, literal_witness=witness or None)

    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        rows = list(pool.map(calculate, keys))
    print(json.dumps(dict(cap=args.cap, floor=1 << 71,
                          max_room=args.max_room, rows=rows),
                     indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

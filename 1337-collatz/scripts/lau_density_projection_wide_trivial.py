#!/usr/bin/env python3
"""Replay all cutoffs through L+1 with a zero saving for missing splits."""
import json
import sys

import lau_density_projection_frontier as frontier


def run(width):
    original = frontier.edit

    def edit(src):
        anchor = "        unit = 2**80\n        d_plus_two,H=d+2,d+kstar\n"
        assert src.count(anchor) == 1
        src = src.replace(anchor, anchor + "        depths=(*depths,L+1)\n")
        anchor = "            for v in range(start,(H-1)//D+1):\n"
        assert src.count(anchor) == 1
        src = src.replace(anchor, """            if D==L+1:
                # Modulus <=1 on every projected cell: zero ternary saving.
                bars[D]=(start,[0]*((H-1)//D+1-start))
                continue
""" + anchor)
        anchor = "1+(L-60)*p//100 for p in (71,73,75,77,79,81)"
        assert src.count(anchor)==1
        src=src.replace(anchor,"1+(L-60)*p//200 for p in (136,142,146,150,154,156,157,158,159,160,161,162,163,164,166,168,170,174,178)")
        return original(src)

    frontier.edit = edit
    try:
        return frontier.run(width)
    finally:
        frontier.edit = original


if __name__ == "__main__":
    print(json.dumps(run(int(sys.argv[1]) if len(sys.argv) > 1 else 1235049750), indent=2))

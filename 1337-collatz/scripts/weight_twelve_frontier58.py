#!/usr/bin/env python3
"""Remove already-excluded parent classes from the depth-58 retained mask."""
import json
import sys
from pathlib import Path


def load(suffix):
    return json.loads(Path("results/weight-twelve-"+suffix+".json").read_text())


def main():
    mask=load("depth58")
    old={r[0] for r in load("depth50-six-clock70-73")["roots"]}
    direct={r[0] for r in load("depth54-six-clock56-59")["roots"]}
    reduced={k:dict(row,none=[u for u in row["none"]
                            if u%(1<<50) not in old and u%(1<<54) not in direct])
             for k,row in mask.items()}
    json.dump(reduced,sys.stdout,sort_keys=True)


if __name__=="__main__":
    main()

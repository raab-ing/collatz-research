"""Time Angeltveit's pinned 50-bit CUDA program on its 55 published cases."""
import argparse
import json
import re
import subprocess
from concurrent.futures import ThreadPoolExecutor
from functools import reduce
from operator import xor
from pathlib import Path
from time import monotonic


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary", type=Path)
    parser.add_argument("cases_tiny", type=Path)
    args = parser.parse_args()
    binary = args.binary.resolve()
    cases = args.cases_tiny.read_text().splitlines()
    if len(cases) != 55:
        parser.error("expected Angeltveit's 55-case partition")

    def run(case):
        proc = subprocess.run([binary], input=case + "\n", text=True, capture_output=True, check=True)
        report = re.fullmatch(
            r"Number of kernel launches = \d+\. Spot checks = (\d+)\. Complete hash = ([0-9A-F]+)\.\s*",
            proc.stderr,
        )
        if report is None:
            raise RuntimeError(proc.stderr)
        for flagged in proc.stdout.splitlines():
            n = int(flagged, 16)
            x = n
            while x >= n:
                x = (3 * x + 1) // 2 if x % 2 else x // 2
        return int(report[1]), int(report[2], 16)

    start = monotonic()
    with ThreadPoolExecutor(max_workers=8) as pool:
        results = list(pool.map(run, cases))
    elapsed = monotonic() - start
    checksum = reduce(xor, (h for _, h in results))
    if checksum != 0x9B4A1985:
        raise RuntimeError(f"unexpected 50-bit upstream checksum {checksum:08X}")
    print(json.dumps({"seconds": elapsed, "cases": len(cases), "checksum": f"{checksum:08X}",
                      "cpu_spot_checks": sum(n for n, _ in results)}))


if __name__ == "__main__":
    main()

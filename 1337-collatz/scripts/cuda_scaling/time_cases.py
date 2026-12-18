import json, re, subprocess, sys, time
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

bits = int(sys.argv[1])
rows = Path(f"sample{bits}").read_text().splitlines()


def run(row):
    p = subprocess.run(
        [f"./base{bits}"], input=row + "\n", text=True, capture_output=True, check=True
    )
    m = re.fullmatch(
        r"Number of kernel launches = (\d+)\. Spot checks = (\d+)\. Complete hash = ([A-F0-9]+)\.\s*",
        p.stderr,
    )
    if not m:
        raise ValueError(p.stderr)
    highs = [int(s, 16) for s in p.stdout.splitlines()]
    for n in highs:
        assert n > 1
        x = n
        while x >= n:
            x = (3 * x + 1) // 2 if x % 2 else x // 2
    return dict(
        case=row, kernels=int(m[1]), spot_checks=int(m[2]), checksum=m[3], highs=highs
    )


start = time.monotonic()
with ThreadPoolExecutor(max_workers=8) as pool:
    result = list(pool.map(run, rows))
elapsed = time.monotonic() - start
assert all(row["kernels"] for row in result)
print(json.dumps(dict(bits=bits, seconds=elapsed, cases=result)))

import asyncio, json, re, sys, tempfile, time
from pathlib import Path

bits = int(sys.argv[1])
cases = Path(f"sample{bits}").read_text().splitlines()


async def measure():
    work = iter(enumerate(cases))
    results = {}

    async def worker():
        with tempfile.TemporaryFile(mode="w+b") as out:
            proc = await asyncio.create_subprocess_exec(
                f"./warm{bits}", stdin=-1, stderr=-1, stdout=out
            )
            for idx, case in work:
                proc.stdin.write((case + "\n").encode())
                await proc.stdin.drain()
                line = await proc.stderr.readline()
                m = re.fullmatch(
                    rb"Number of kernel launches = (\d+)\. Spot checks = (\d+)\. Complete hash = ([0-9A-F]+)\.\s*",
                    line,
                )
                if not m:
                    raise ValueError(line)
                results[idx] = dict(
                    kernels=int(m[1]), checksum=m[3].decode(), spot_checks=int(m[2])
                )
            proc.stdin.close()
            await proc.stdin.wait_closed()
            if await proc.wait() or await proc.stderr.read():
                raise ValueError("worker error")
            out.seek(0)
            high = [int(line, 16) for line in out]
            for n in high:
                assert n > 1
                x = n
                while x >= n:
                    x = (3 * x + 1) // 2 if x % 2 else x // 2
            return high

    start = time.monotonic()
    highs = await asyncio.gather(*(worker() for _ in range(8)))
    elapsed = time.monotonic() - start
    cold = json.loads(Path(f"base{bits}.json").read_text())
    assert all(
        results[i]["checksum"] == row["checksum"]
        and results[i]["kernels"] == row["kernels"]
        for i, row in enumerate(cold["cases"])
    )
    assert set(n for h in highs for n in h) == set(
        n for row in cold["cases"] for n in row["highs"]
    )
    print(
        json.dumps(
            dict(
                bits=bits,
                seconds=elapsed,
                setup="once per each of 8 persistent workers",
                per_case_hashes_and_kernel_counts_match=True,
                distinct_high_starts_matched=len(set(n for h in highs for n in h)),
            )
        )
    )


asyncio.run(measure())

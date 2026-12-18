import json, re, statistics
from pathlib import Path

d = Path.cwd()
rows = []
for bits in (54, 60, 72):
    cases = [
        list(map(int, l.split()))
        for l in (d / f"sample{bits}").read_text().splitlines()
    ]
    for i, (base, k, *_) in enumerate(cases):
        assert 0 <= base < 1 << k
        assert all((base - b) % (1 << min(k, h)) for b, h, *_ in cases[:i])
    starts = sum(1 << (bits - k) for _, k, *_ in cases)
    ref = json.loads((d / f"base{bits}.json").read_text())
    warm = json.loads((d / f"warm{bits}.json").read_text())
    assert warm["per_case_hashes_and_kernel_counts_match"]
    assert [list(map(int, c["case"].split())) for c in ref["cases"]] == cases
    logs = sorted(d.glob("opt72.?.log")) if bits == 72 else [d / f"opt{bits}.log"]
    walls = [
        float(p.read_text())
        for p in (sorted(d.glob("wall72.?")) if bits == 72 else [d / f"wall{bits}"])
    ]
    assert len(walls) == len(logs) == (3 if bits == 72 else 1)
    m = None
    for log in logs:
        output = log.read_text()
        hit = re.search(
            r"scope selected_cases bits (\d+) candidates (\d+) checksum ([0-9A-F]+) gmp_replays (\d+)\nseconds ",
            output,
        ).groups()
        assert int(hit[0]) == bits and int(hit[1]) > 0 and (m is None or hit == m)
        records = re.findall(
            r"^case (\d+) candidates (\d+) checksum ([0-9A-F]+)$", output, re.M
        )
        assert [int(r[0]) for r in records] == list(range(len(cases)))
        assert int(hit[1]) == sum(int(r[1]) for r in records)
        checksum = 0
        for r in records:
            checksum ^= int(r[2], 16)
        assert checksum == int(hit[2], 16)
        m = hit
    audit = None
    if bits > 54:
        lines = (d / f"audit{bits}.log").read_text().splitlines()
        assert (
            lines[0] == "inverse entries 797161 agree"
            and "replayed to strict descent" in lines[1]
        )
        slices = [
            re.fullmatch(
                r"residue (\d+) modulo 2\^(\d+) lifts (\d+) candidates (\d+) checksum ([0-9A-F]+) agree",
                l,
            )
            for l in lines[2:-1]
        ]
        assert len(slices) == 4 and all(slices) and len(set(s[1] for s in slices)) == 4
        audit = {
            "inverse_entries": 797161,
            "scalar_compared_starts": sum(int(s[3]) for s in slices),
            "cpu_gpu_residue_classes": 4,
            "high_start_handoff": lines[1],
        }
    med = statistics.median(walls)
    rows.append(
        dict(
            bits=bits,
            scope="disjoint residue classes below 2^N",
            cases=len(cases),
            starts=starts,
            starts_in_upper_half=starts // 2,
            optimized_wall_seconds=walls,
            optimized_median_seconds=med,
            optimized_final_candidates=int(m[1]),
            optimized_checksum=m[2],
            optimized_gmp_replays=int(m[3]),
            upstream_original_seconds=ref["seconds"],
            speedup_original=ref["seconds"] / med,
            upstream_persistent_seconds=warm["seconds"],
            speedup_persistent=warm["seconds"] / med,
            distinct_upstream_flagged_starts_replayed=warm[
                "distinct_high_starts_matched"
            ],
            audit=audit,
        )
    )
summary = {
    "hardware": "homelab NVIDIA GeForce GTX 1080 Ti, sm_61; Intel Core i7-9700F; CUDA 12.9.86; driver 580.196.07",
    "date_utc": "2026-12-07",
    "upstream_commit": "414cf394bedfd7739afd2430988b77bb0687fff5",
    "optimized_base_commit": "349fa8bc18742db0f952f18c9a2e802ea44bb320",
    "comparisons": rows,
}
print(json.dumps(summary, indent=2))

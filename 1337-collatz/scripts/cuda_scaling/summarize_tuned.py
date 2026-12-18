"""Rebuild the tuning result from the retained GPU logs and earlier benchmarks."""

import json
import math
import re
import sys
from functools import reduce
from operator import xor
from pathlib import Path
from statistics import median

logs = Path(sys.argv[1])
repo = Path(__file__).resolve().parents[2]
prefix = json.loads((repo / "results/cuda-gtx1080ti.json").read_text())
scaling = json.loads((repo / "results/cuda-scaling/summary.json").read_text())
earlier = {row["bits"]: row for row in scaling["comparisons"]}


def run(name, bits, cases):
    lines = (logs / (name + ".log")).read_text().splitlines()
    match = re.fullmatch(
        r"scope (\w+) bits (\d+) candidates (\d+) checksum ([0-9A-F]{8}) gmp_replays (\d+)",
        lines[-2],
    )
    scope = "selected_cases" if cases else "all_positive_below_bound"
    if not match or match[1] != scope or int(match[2]) != bits:
        raise ValueError(f"{name} has the wrong scope or bound")
    count, checksum, replays = int(match[3]), match[4], int(match[5])
    rows = [
        re.fullmatch(r"case (\d+) candidates (\d+) checksum ([0-9A-F]{8})", l)
        for l in lines[:-2]
    ]
    if len(rows) != cases or any(
        not row or int(row[1]) != i for i, row in enumerate(rows)
    ):
        raise ValueError(f"{name} has missing case data")
    if rows and (
        sum(int(row[2]) for row in rows) != count
        or reduce(xor, (int(row[3], 16) for row in rows), 0) != int(checksum, 16)
    ):
        raise ValueError(f"{name} case totals disagree")
    return {"final_candidates": count, "checksum": checksum, "gmp_replays": replays}


def trials(label, bits, cases, repeats):
    outcomes, seconds = [], []
    for i in range(1, repeats + 1):
        name = f"{label}{bits}-{i}"
        outcomes.append(run(name, bits, cases))
        wall = float((logs / (name + ".wall")).read_text())
        if not math.isfinite(wall) or wall <= 0:
            raise ValueError(f"{name} has an invalid process timing")
        seconds.append(wall)
    if any(result != outcomes[0] for result in outcomes):
        raise ValueError(f"{label}{bits} totals changed across runs")
    return {"wall_seconds": seconds, "median_seconds": median(seconds), **outcomes[0]}


comparisons = []
for bits in (50, 54, 60, 72):
    cases = 0 if bits == 50 else earlier[bits]["cases"]
    paired = bits in (50, 72)
    new_run = trials("new", bits, cases, 3 if paired else 1)
    upstream = (
        prefix["upstream"]["control_seconds"]
        if bits == 50
        else earlier[bits]["upstream_persistent_seconds"]
    )
    record = {
        "bits": bits,
        "scope": "selected_cases" if cases else "all_positive_below_bound",
        "cases": cases,
        "represented_starts": earlier[bits]["starts"] if cases else 2**bits - 1,
        "new": new_run,
        "previous_upstream_seconds": upstream,
        "speedup_vs_previous_upstream": round(upstream / new_run["median_seconds"], 4),
    }
    if paired:
        old = trials("old", bits, cases, 3)
        historical = (
            prefix["optimized"]
            if bits == 50
            else {
                "final_candidates": earlier[bits]["optimized_final_candidates"],
                "checksum": earlier[bits]["optimized_checksum"],
                "gmp_replays": earlier[bits]["optimized_gmp_replays"],
            }
        )
        if any(
            old[k] != historical[k]
            for k in ("final_candidates", "checksum", "gmp_replays")
        ):
            raise ValueError("prior executable disagrees with published result")
        record.update(
            previous=old,
            speedup_vs_paired_previous=round(
                old["median_seconds"] / new_run["median_seconds"], 4
            ),
        )
    comparisons.append(record)

partition = run("partition50", 50, 55)
if any(comparisons[0]["new"][key] != value for key, value in partition.items()):
    raise ValueError("55 cases disagree with the full root")
audits = {}
for bits in (40, 49, 50, 51, 54, 60, 72):
    lines = (logs / f"audit{bits}.log").read_text().splitlines()
    mask = re.fullmatch(
        r"early mask classes (\d+) agree; (\d+) additional representatives descended",
        lines[0],
    )
    residues = [
        re.fullmatch(
            r"residue (\d+) modulo 2\^(\d+) lifts (\d+) candidates (\d+) checksum ([0-9A-F]{8}) agree",
            l,
        )
        for l in lines[3:-1]
    ]
    if (
        not mask
        or lines[1] != "inverse entries 797161 agree"
        or "replayed to strict descent" not in lines[2]
        or len(residues) != 4
        or any(not r or int(r[2]) != bits - 22 for r in residues)
        or len({r[1] for r in residues}) != 4
    ):
        raise ValueError(f"incomplete {bits}-bit audit")
    audits[bits] = {
        "early_mask_classes_checked": int(mask[1]),
        "additional_representatives_descended": int(mask[2]),
        "predecessor_scores_checked": 797161,
        "scalar_lifts_compared": sum(int(r[3]) for r in residues),
        "high_start_replay": lines[2],
    }
print(
    json.dumps(
        {
            "hardware": prefix["hardware"],
            "date_utc": "2026-12-07",
            "source_sha256": {
                name: digest
                for digest, name in (
                    line.split()
                    for line in (logs / "sources.sha256").read_text().splitlines()
                )
            },
            "timing": "Process start to exit on one GPU. Previous and new binaries alternate order by round (old/new, new/old, old/new). Upstream times are from the published controls.",
            "comparisons": comparisons,
            "partition50": partition,
            "audits": audits,
        },
        indent=2,
    )
)

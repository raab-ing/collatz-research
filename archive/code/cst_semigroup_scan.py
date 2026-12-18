"""Parallel scan of numerical-semigroup descent certificates."""

import json
import multiprocessing as mp
from pathlib import Path

from cst_lattice import iter_first_crossing_words
from cst_necklace import necklace_realizers
from cst_semigroup import semigroup_data


def scan_word(bits):
    r = necklace_realizers(bits)[0]
    positions = tuple(i for i, bit in enumerate(bits) if bit)
    s = semigroup_data(positions, r.q)
    D = (1 << len(bits)) - pow(3, sum(bits))
    floor = r.q // D
    return {
        "bits": "".join(map(str, bits)),
        "x": r.x,
        "y": r.y,
        "Y": s.endpoint_residue,
        "floor": floor,
        "ratio_Y_floor": float(s.endpoint_residue / floor) if floor else None,
        "cert": s.certificate_holds,
        "normgap": float(s.normalized_gap),
    }


def scan_length(length, workers=32):
    words = list(iter_first_crossing_words(length))
    if not words:
        return {"length": length, "count": 0}
    with mp.Pool(workers) as pool:
        rows = pool.map(scan_word, words, chunksize=max(1, len(words)//256))
    bad=[r for r in rows if not r["cert"]]
    ratios=[r["ratio_Y_floor"] for r in rows if r["ratio_Y_floor"] is not None]
    rows.sort(key=lambda r: r["ratio_Y_floor"] if r["ratio_Y_floor"] is not None else 1e999)
    return {
        "length":length,
        "count":len(rows),
        "certificate_failures":len(bad),
        "min_ratio_Y_floor":min(ratios) if ratios else None,
        "max_ratio_Y_floor":max(ratios) if ratios else None,
        "riskiest":rows[:30],
    }


def main():
    out=[]
    for length in (2,3,5,7,10,12,13,15,16,18,20,21,23,24):
        row=scan_length(length)
        out.append(row)
        print(length,row['count'],row.get('certificate_failures'),row.get('min_ratio_Y_floor'),flush=True)
    Path('data/cst-semigroup-scan-2-24.json').write_text(json.dumps(out,indent=2),encoding='utf-8')

if __name__=='__main__':
    main()

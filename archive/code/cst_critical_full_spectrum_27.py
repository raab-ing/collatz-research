"""Full cyclic Fourier spectrum of the strict critical layer (27,17)."""

import json
import math
import time
from pathlib import Path

import numpy as np

from cst_inverse_rotation_law import inverse_residue


def critical_words(length, crossing_weight):
    words = []

    def rec(bits, weight):
        pos = len(bits)
        if pos == length:
            if weight == crossing_weight + 1 and bits[-1] == 1:
                words.append(bits)
            return
        for bit in (0, 1):
            nw = weight + bit
            if 3 ** nw >= 2 ** (pos + 1):
                rec(bits + [bit], nw)

    rec([], 0)
    return words


def main():
    start = time.time()
    length = 27
    crossing_weight = 17
    modulus = 1 << length
    words = critical_words(length, crossing_weight)
    residues = [inverse_residue(bits) for bits in words]
    F = len(residues)
    signal = np.zeros(modulus, dtype=np.complex64)
    signal[np.array(residues, dtype=np.int64)] = 1
    spectrum = np.fft.fft(signal)
    mags = np.abs(spectrum).astype(np.float64) / math.sqrt(F)
    del signal, spectrum

    idx = np.arange(modulus, dtype=np.uint32)
    odd_mask = (idx & 1).astype(bool)
    nonzero_mask = idx != 0
    odd_vals = mags[odd_mask]
    nonzero_vals = mags[nonzero_mask]

    def stats(vals):
        vals64 = np.asarray(vals, dtype=np.float64)
        qs = np.quantile(vals64, [0, 0.5, 0.9, 0.99, 0.999, 1.0])
        return {
            "count": int(vals64.size),
            "mean_magnitude": float(vals64.mean()),
            "mean_square": float((vals64 * vals64).mean()),
            "quantiles": {
                "min": float(qs[0]),
                "median": float(qs[1]),
                "p90": float(qs[2]),
                "p99": float(qs[3]),
                "p999": float(qs[4]),
                "max": float(qs[5]),
            },
        }

    # Highest coefficients; store exact integer frequencies and normalized values.
    top_count = 256
    nz_indices = np.nonzero(nonzero_mask)[0]
    top_part = np.argpartition(mags[nz_indices], -top_count)[-top_count:]
    top_indices = nz_indices[top_part]
    top_indices = top_indices[np.argsort(mags[top_indices])[::-1]]
    top_rows = []
    for a in top_indices:
        ai = int(a)
        valuation = (ai & -ai).bit_length() - 1
        top_rows.append({
            "frequency": ai,
            "frequency_over_modulus": ai / modulus,
            "valuation": valuation,
            "odd_part": ai >> valuation,
            "normalized_magnitude": float(mags[ai]),
        })

    odd_energy = float(np.sum((mags[odd_mask] * math.sqrt(F)) ** 2))
    out = {
        "schema": "cst-critical-full-spectrum-27/v1",
        "length": length,
        "crossing_weight": crossing_weight,
        "critical_population": F,
        "precision": "complex64 FFT; magnitudes are accurate only to FFT roundoff",
        "nonzero_spectrum_stats": stats(nonzero_vals),
        "odd_spectrum_stats": stats(odd_vals),
        "odd_energy": odd_energy,
        "predicted_odd_energy": (modulus // 2) * F,
        "odd_energy_relative_error": abs(odd_energy - (modulus // 2) * F) / ((modulus // 2) * F),
        "frequency_zero_normalized": float(mags[0]),
        "top_rows": top_rows,
        "seconds": time.time() - start,
    }
    path = Path("data/cst-critical-full-spectrum-27.json")
    path.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({
        "critical_population": F,
        "odd_mean_square": out["odd_spectrum_stats"]["mean_square"],
        "odd_energy_relative_error": out["odd_energy_relative_error"],
        "max_normalized": out["odd_spectrum_stats"]["quantiles"]["max"],
        "path": str(path),
        "seconds": out["seconds"],
    }, indent=2))


if __name__ == "__main__":
    main()

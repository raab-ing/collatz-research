# Experimental-mathematics workbench — exact-arithmetic scan and extraction tools

All scan tools use double-double (DD) compensated accumulation with exact
power-of-2 rescaling — immune to the noise-powered amplification instability
that corrupts ALL double-precision implementations of the pinned-walk DP at
lengths beyond ~30000 (see AGENTS.md postmortem). Validated 5.1e-15 against
pre-artifact scan data.

## Tools

- `dd_rat_scan.py P Q input.csv out.csv [maxpos]` — Fourier scan at rational
  slope P/Q (rotation freq 1/27, the certificate value). Reference
  implementation for all long scans.
- `dd_rat_scan_freq.py ... freq` — parameterized rotation frequency, for
  perturbation-response measurements.
- `dd_mem_scan.py ...` — additive-memory accumulating scan (no rotation):
  mean memory of boundary-pinned ensembles directly — the simplest
  certificate observable.
- `coeff_extract.py` — correction-expansion coefficient extraction
  (Phi_inf + c1/n + c2/n^2 + ...), cross-window error estimates.

## Key data products (DD-computed, correct at all lengths)

- `data/cst-ratexact-19-12-dd.csv` — Fourier scan to length 45000
- `data/cst-ratexact-1054-665-dd.csv` — Fourier scan to length 99485
- `data/cst-mem-19-12-dd.csv`, `data/cst-mem-1054-665-dd.csv` — mean memory
- `data/cst-freq-*.csv` — frequency sweep at 19/12

## Known limitation

PSLQ/exact-constant identification is NOT viable from fitting extraction:
cross-window coefficient spread is ~1e-5 relative (systematic truncation
error from higher correction terms, not arithmetic noise), far short of the
15+ digits PSLQ needs. Exact constants require symbolic kernel computation
— the specialist step itself — not numeric fitting.


## dd_dense_scan3.py — banded scan (linear-in-length scaling)

Exploits monotone weight: lanes only feed upward, so boundary lanes depend only
on a band of nearby lanes whose width grows ~ sqrt(pos). Band width auto-scales
as 8*sqrt(pos)+16 lanes above the boundary. Validated BIT-EXACT against v2 at
300k (maxdiff 0.0 across all test lanes/positions). Cost ~ pos^1.5 vs pos^2:
300k in 148s (vs 456s v2); 1M in 627s. Enables million-position ensemble scans.

WARNING: fixed narrow bands FAIL — the dependency cone widens diffusively;
band 64 diverges at position ~1449, band 400 fails by 300k. Always use the
default sqrt-scaled band.

Key datasets (all DD-validated):
- data/cst-dense-irr-1M.npz — irrational boundary lanes to length 1M
- data/cst-dense-rat19-12-1M.npz, data/cst-dense-rat1054-665-1M.npz — controls

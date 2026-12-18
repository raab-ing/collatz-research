# verification/ — machinery, tests, formal proofs

The computational verification backbone of the program.

## Contents

- `collatz.py`, `cst.py`, `cst_*.py` — the exact combinatorial machinery of
  the parity-word / inverse-residue framework (realizer floors, boundary
  carries, necklace/rotation structure, freezing, one-defect lifts)
- `tests/` — 338 unit tests mirroring the machinery, all passing
- `lean_cst/` — Lean 4 fragments: affine margin identity, concatenation
  correction law, 2-adic separatedness (proved, sorry-free)
- `collatz-verify/` — Lean 4 + Mathlib scaffold for the reduction machinery
- `data/` — exact test artifacts the suite audits against
- the roof/layer scanner C sources whose implementations are audited by tests

## Run the tests

```bash
cd verification && python -m unittest discover -s tests -q
```

Expected: `Ran 338 tests ... OK` (a few seconds).

## Lean

```bash
cd verification/lean_cst && lake build   # requires elan/lake toolchain
```

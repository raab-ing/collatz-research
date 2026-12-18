# First-Descent Record Map via Parity-Word Realizers

*Session findings — `chim_verify/descent_scan2.c` (validated against
`realizer_threshold.py`, 0 mismatches on 252 control words j=3..8).*

## What was built

`descent_scan2.c` — exhaustive parity-word first-descent scanner.

For every parity word `w` of length `j` with `w[0]=1` (odd Collatz start),
`2^{j-1}` words per `j`:

1. **Least realizer** `r_w mod 2^j` by triangular bit-lifting — O(j) uint64 ops.
   Verified identical to `realizer_threshold.realizer_and_threshold`.
2. **Full first-descent**: smallest `i` with `T^i(r_w) < r_w`, simulated in
   `unsigned __int128` to a 5–8M step cap. `nodecay` counts words whose
   realizer never descends within the cap (a counterexample candidate).
3. Per-`j` max descent step + argmax word/realizer; every word with
   descent ≥ threshold dumped to `hard_j{j}_t{t}.txt`.

Throughput: ~17 billion words (j=3..34) in ~4 min wall on shared CPU.
Static build per `math/AGENTS.md` scanner rules.

## Headline numbers (exhaustive, j = 3..34)

| j | words | max first-descent | argmax realizer r_w |
|---|-------|-------------------|---------------------|
| 14 | 8,192 | 105 | 10,087 |
| 20 | 524,288 | 183 | 1,027,431 |
| 24 | 8.4M | 287 | 13,421,671 |
| 28 | 134M | 395 | 217,740,015 |
| 31 | 1.07B | 433 | 1,827,397,567 |
| 32–33 | 2.1B / 4.3B | 447 | 2,788,008,987 |
| 34 | 8.6B | **547** | 12,235,060,455 |

- `nodecay = 0` at every `j` — **every** least realizer of every word of
  length ≤ 34 descends below its start. No counterexample prefix exists
  in this range (consistent with verified Collatz, but now measured
  *per parity word* rather than per integer).
- `avg_d ≈ 5.99` at every `j` — a **typical** word's least realizer dips
  below its start in ~6 shortcut steps, essentially independent of `j`.
  Non-descending prefixes are a ~3% tail at j≈16, thinning as `j` grows.

## Structural discovery: the hard cases are EXPANDING words

The record-holder parity words all have odd-density `s/j` well above the
contraction boundary `log 2 / log 3 ≈ 0.6309`:

| r_w | j | s/j | growth per word | first-descent |
|-----|---|-----|-----------------|---------------|
| 27 | 5 | — | — | 59 |
| 63,728,127 | 26 | 0.923 | ~4200× | 376 |
| 217,740,015 | 30 | 0.733 | ~29× | 395 |
| 1,827,397,567 | 31 | 0.807 | ~395× | 433 |
| 12,235,060,455 | 34 | — | — | 547 |

An expanding word (`3^s > 2^j`) **never** descends at word-end for any
realizer — the affine map `T^j(n) = (3^s n + B)/2^j` satisfies
`T^j(n) > n` identically. Descent must come from *later* contracting
patterns. First-descent delay = how long the orbit sustains expanding
regimes before net drift turns negative. The record holders are the
"super-expanding" extreme: parity words that are 73–92% odd, i.e. orbits
with very long odd-runs.

**Consequence for the margin framework** (`r_w/T` word-end threshold):
it only applies to contracting words. Contracting words are generically
*easy* — random barely-contracting words at j=40 (150K samples, all
defect counts) show min margin ~10^5, zero survivors. The dangerous
population for first-descent is the expanding side, where the threshold
formalism does not apply.

## Defect structure of record holders

E-run (defect) counts of the argmax words: **2–6 defects, run lengths
1–3** — "few-defect" words, not generic. The one-defect champion
`(U,q,V)=(11,5,5)` (s/j = 17/21 = 0.81, single E-run of length 4) sits
at the k=1 extreme of exactly this family: super-expanding + structured.

The realizer-floor theorem (Theorem A, exact min ratio 0.57141…)
bounds compactness *within* the one-defect slice. The descent-delay
records live in the few-defect slice (k=2–6) where the floor is lower
(0.53 → 0.48 measured for k=2,3) — i.e. **the true hardest descent cases
are just outside the proved stratum**, in the immediate few-defect
neighborhood.

## The TE/CP separation — the session's main structural result

`descent_scan3.c` classifies every word by whether it has a **contracting
prefix**: prefix `i` is contracting iff `3^{s_i} < 2^i`, i.e.
`s_i/i < log 2 / log 3 ≈ 0.63093` (critical odd-density). A word is
**totally expanding (TE)** iff *every* prefix is expanding.

**Exact descent criterion** (verified: predicted first-descent = empirical
on record holders): `T^i(n) < n` iff prefix-`i` is contracting **and**
`n > T_i := B_i/(2^i − 3^{s_i})`, where `s_i`, `B_i` are the prefix's
odd-count and affine constant. Expanding prefixes can *never* descend —
the inequality `B_i < n(2^i − 3^{s_i})` has negative RHS.

Exhaustive results, j = 15..33 (~17 billion words):

| j | TE words | TE max descent | CP words | CP max descent |
|---|----------|----------------|----------|----------------|
| 20 | 27,328 | 183 | 496,959 | 20 |
| 24 | 286,581 | 287 | 8,102,026 | 24 |
| 28 | 3,524,586 | 395 | 130,693,141 | 27 |
| 31 | 23,642,078 | 433 | 1,050,099,745 | 31 |
| 33 | 82,694,966 | 447 | 4,212,272,329 | 32 |

**Every word with a contracting prefix has least-realizer first-descent
≤ ~j** (CP max tracks j almost exactly — they descend at word-end via the
standard threshold). **All** long non-descending prefixes live in TE words,
which are ~2–3% of all words.

### Consequence — the obstruction, sharply stated

A non-descending orbit of length `L` must have a totally-expanding parity
sequence for those `L` steps: `s_i/i > log2/log3` at *every* prefix. Two
cases:

- **Supercritical throughout** ⇒ log-drift `i(ρ ln 3 − ln 2) > 0` per step
  ⇒ orbit value grows exponentially ⇒ *divergence*. So sustained
  non-descent is literally growth — a counterexample orbit cannot hide.
- **Infinitely many contracting prefixes** (density dips below critical
  i.o.) yet `n ≤ T_i` at each — the rigid residual: requires
  `B_i ≥ n(2^i − 3^{s_i})` at every contracting prefix, i.e. the parity
  sequence's contracting times must approach the critical density with
  affine constants staying proportionally large.

First-descent for all `n` implies Collatz (strong induction on `n`). The
TE/CP law says the induction step can only fail on supercritical-parity
orbits — precisely the boundary/mechanical-word regime the 1337 repo's
carry-back and divergence analyses inhabit. The realizer-floor track
(algebraic structure of these words) and the boundary track (dynamical
large deviations) are now seen to be two faces of the same wall.

## Connection assessment (honest)

- Realizer *compactness* (small `r_w/2^j`) and descent *delay* are
  **different mechanisms**: record holders have `r_w ~ 2^{0.9j}` (generic
  size, not compact). The floor theorem does not directly bound delay.
- What the floor theorem *does* cover is the algebraic extreme of the
  same word family that produces delay records. Extending the
  2-adic/Chim machinery from one-defect to few-defect words is the
  natural next rung — and the scan shows that is where the hardness lives.
- First-descent for all `n` remains equivalent in difficulty to Collatz;
  this map is evidence + infrastructure, not a proof step.

## Running tracks

- `conjB_par.py` → X ≤ 262144: ~16% at last check, ETA ~2.5 h (per-case
  cost grows with X; `pow(3,X)` dominates). Prior completed run verified
  Conjecture B to X ≤ 16384, zero violations.
- `descent_scan2.exe 35 36`: running (j=35: 17B words, j=36: 34B).

## Artifacts

- `descent_scan2.c/.exe` — scanner (static build).
- `descent_scan.c/.exe` — v1 windowed scanner (kept for reference).
- `scan_j31_34.log`, `scan_j35_36.log` — per-j summaries.
- `hard_j{j}_t{t}.txt` — every word with first-descent ≥ 250/300,
  format `descent_step word_hex realizer`.
- `test_one.c` — isolated realizer+descent unit check.

# Route A′ — base-case verification tables (writeup item v)

**Goal.** Document the exact finite verification underlying both induction
proofs — the last mechanical item in `routeA_induction.md` §8.

**Theorem (verified).** With `c_{L,y} = D[L][w]/μ^L` the exact killed count
(`w = ⌊Lρ⌋ + y`, boundary `w ≥ ⌊Lρ⌋+1`) and `G(y) = V̌(y)·u_c^{−y}`:

| bound | range | statistic | value | argmin/argmax | requirement |
|---|---|---|---|---|---|
| upper `c ≤ M L^{−3/2}G` | `L ∈ [1,210]` | `sup c·L^{3/2}/G` | **0.8255** | `(L,y) = (190, 0.123)` | `M ≥ 0.8255`; proof uses `M = 2` |
| lower `c ≥ m L^{−3/2}G` | `L ∈ [2000,4000)` | `inf c·L^{3/2}/G` | **0.7666** | `(L,y) = (2006, 8.355)` | `m ≤ 0.7666`; proof uses `m = 0.65` |

Induction-side constants (same run, `archive/scratch/lower_rigorous.py`):

- `M_ind = sup b_low/[(1−R_low)G] = 0.548` (lower bound closes for `m ≥ 0.548`)
- upper induction closure `sup = 1.15` (κ-bound `b`; `routeA_upper_proof.md`)
- feasible windows: upper `M ∈ [1.15, ∞)` ∩ base `M ≥ 0.8255` → `M = 2`;
  lower `m ∈ [0.548, 0.7666]` → **`m = 0.65`**.

Also noted: `sup` over the lower base range is `0.8577` at `(2111, 0.107)`
— the ratio `c·L^{3/2}/G` stays in `[0.77, 0.86]` throughout `[2000,4000)`,
consistent with the `d/G → [0.75,0.85]` asymptotic band.

## Reproduction

    python archive/scratch/routeA_basecase.py     # both tables, ~0.2 s (D to 4000)
    python archive/scratch/lower_rigorous.py      # lower-bound induction constant M_ind

`routeA_basecase.py` supersedes the transient `/tmp/basecase.py` cited in
`routeA_upper_proof.md` — same DP, same `G`, same numbers (0.8255 at
`(190, 0.12)`). The upper bound's `M=2` choice has margin `2/0.8255 ≈ 2.4×`
over the worst base case and `2/1.15 ≈ 1.7×` over the induction closure.

## Status

**VERIFIED** — exact integer-count DP, no approximation. This was the
only writeup requiring new computation; it is now a permanent script in
`scratch/` rather than a `/tmp` artifact.

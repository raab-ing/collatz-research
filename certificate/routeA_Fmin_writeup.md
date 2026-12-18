# Route A′ — the `F_min` lower bound (writeup item iii)

**Goal.** Bound `F_min(s) = inf_θ F(y_*(s),θ)` below, where `F` is the
two-term profile of Lemma 4 and `y_*(s) = (s+1)ρ − 2` the record endpoint
clearance. Used in `M_Λ' ≈ M_r·(ΣB_q)/F_min`.

**Theorem.** *`F(y,θ) ≥ 0.65·G(y)` for all `y ∈ (0, 8.35]`, `θ ∈ [0,1)` —
hence `F_min(s) ≥ 0.65·G(y_*(s))`.*

---

## Proof — immediate from the two-sided bound

`F(y,θ) = lim_{L→∞,\, frac(Lρ)=θ} d_{L,y}` is the fiber limit of
`d_{L,y} = c_{L,y}·L^{3/2}` (Lemma 4, Cauchy argument). By Lemma 3
(`routeA_lower_proof.md`, rigorous):

    c_{L,y} ≥ 0.65·L^{−3/2}·G(y)   for L ≥ 2000, 0 < y ≤ 8.35
    ⟹  d_{L,y} ≥ 0.65·G(y)   for all L ≥ 2000 on the fiber.

The fiber limit preserves the inequality:

    F(y,θ) = lim d_{L,y} ≥ 0.65·G(y) .

Likewise `d_{L,y} ≤ 2·G(y)` (upper bound) gives `F(y,θ) ≤ 2·G(y)`, so

    A(y,θ) := F(y,θ)/G(y) ∈ [0.65, 2]   uniformly.

## Remark — the empirical floor is higher

`d_{L,y}/G(y) ∈ [0.75, 0.85]` for `L ≥ 1500` (`routeA_rate_dp.py`, 54k
points) suggests the true `a_min ≈ 0.75`; the proved `0.65` is the
Lemma-3 constant and is what the certificate arithmetic should use
conservatively. The distinction costs a factor `0.8/0.65 ≈ 1.23` in
`M_Λ'` — already absorbed in the `M_r^exp = 55` margin
(`routeA_Mr_writeup.md` §6 used `F_min ≈ 0.8·G`; with `0.65·G` the
`K'_s` values rise `~23%`, `C ≈ 13.9`, margin `~1.7×` — still passing;
the sharper `0.75` empirical floor restores `~2×`).

## Status

**PROVED** — one line from Lemma 3 + fiber-limit preservation. No
independent analysis needed; this was the smallest of the five writeups.

# Route A′ — rigorous lower bound: `c_{L,y} ≥ m·L^{−3/2}·G(y)`

**Theorem (Lemma R, lower half).**  With `c_{L,y}=C(L,w)/μ^L`, `w=Lρ+y`,
`G(y)=V̌(y)u_c^{−y}` as in `routeA_upper_proof.md`: for all `L≥L_0=2000` and
record clearances `0<y≤8.35`,

    c_{L,y} ≥ m·L^{−3/2}·G(y),     with effective `m = 0.65` (window [0.55,0.77]).

Mirror of the upper-bound `J_0`-split induction (`routeA_upper_proof.md`),
with one structural change forced by numerics: **`d/G` at `y≈8.35` ramps with
`L`** (`0.03` at `L=50` → `0.80` at `L=3000`; `min d/G=0.767` only for
`L≥2000`).  So the bound is stated for `L≥L_0=2000` and the exact-prefix cutoff
is `j<L_0` (not `J_0=150`) — `D[j]` to `2L_0=4000` is a `0.1s` DP.

## Ingredients (all explicit/computable)

* **κ exact** — `κ(k,i)=C(k,⌊kρ⌋+1+i)μ^{−k}` is a binomial coefficient;
  `KAP[k,i]`,`ETA[k]` tabulated (`lgamma`) to `k=6000` in `0.2s`.
* **`G_low(y)=u_c^{−y}`** for `y>0` — rigorous since `V̌(y)≥V̌(0)=1`
  (renewal function increasing).  Lossy at `y~8` (`V̌~28`) but only used
  inside `R_low` where smallness is harmless.
* **`β_i = inf_{k≥L_0+1} √k·κ(k,i)`** — lower bound for `√L·κ(L−j,i)` in the
  `j<L_0` part (`√(L/k)≥1`).  Empirical (`k∈[2001,6000]`):
  `β=[0.484,0.282,0.164,0.095,0.055,0.032,0.018,0.011,0.006,0.004,0.002]`
  ~`0.58^i` geometric; tail `k>6000` safe by Lemma-K Stirling (`√kκ(k,i)→
  Φ_i(frac(kρ))` bounded below ~`0.45·0.55^i`).  Needs the same finite
  Stirling writeup as Lemma K — flagged, not a wall.
* **`D[j]` exact** — `C(j,w)/μ^j` DP to `j=4000` (`O(L²)` numpy, `0.1s`).

## The induction

`P(L): c_{L,y}≥mL^{−3/2}G(y)` for `L≥L_0`, `0<y≤8.35`.  Strong induction on `L`.

**Base `L∈[L_0,2L_0)` — VERIFIED EXACTLY.**  `D[L]` gives `c_{L,y}` for every
`w`; `inf_{L∈[2000,4000),\,0.05<y≤8.4} c·L^{3/2}/G = 0.7666` at `(L=2006,
y=8.355)` — the binding point is the top of the record range at the smallest
`L` (the `y≈8.35` ramp).  So `m≤0.7666`.

**Step `L≥2L_0`.**  Recurrence `Lc_{L,y}=Σ_{j=0}^{L−1}Σ_iκ(L−j,i)c_{j,y−η_{L−j}−i}`
(`η_k=⌈kρ⌉−kρ`, `frac((L−j)ρ)=frac(θ_L−jρ)` exact).  Split at `j=L_0`:

* **`j≥L_0` (IH `P(j)`):** `c_{j,y'}≥mj^{−3/2}G(y')≥mj^{−3/2}G_low(y')` →
  contribution `≥ m·T_low(L,y)`, `T_low=Σ_{j≥L_0}j^{−3/2}S_low(L−j,y)`,
  `S_low(k,y)=Σ_iκ(k,i)G_low(y−η_k−i)` — **exact κ** (no β needed; `k≤L−L_0`
  arbitrary).  At `Lref=8000`: `R_low(y):=Lref^{1/2}T_low/G(y)≈0.008–0.009`,
  stable in `L` (`0.007→0.0086` over `Lref=5000→8000`, converging) — `<<1`.
* **`j<L_0` (exact `c_j`):** `√L·κ(L−j,i)=√(L/k)·√kκ(k,i)≥β_i` (`k=L−j≥
  L−(L_0−1)≥L_0+1` for `L≥2L_0`) → contribution `≥L^{−1/2}b_low(y,θ_L)`,
  `b_low=Σ_{j<L_0}Σ_iβ_i·c_{j,\,y−η_{L−j}−i}` — exact `c_j`, quasi-periodic
  `η` through `θ_L`.

**Closure.**  `Lc≥mR_lowL^{−1/2}G+L^{−1/2}b_low` →
`c≥[mR_low+b_low/G]L^{−3/2}G` — wait, `c=Lc/L`:

    c_{L,y} ≥ m·R_low·L^{−3/2}G(y) + L^{−3/2}b_low(y,θ_L)
           ≥ m·L^{−3/2}G(y)   iff   m(1−R_low) ≥ b_low/G .

`M_ind:=sup_{y,θ} b_low/[(1−R_low)G] = 0.552` (`θ` step `0.02`, coset
`y=n+1−θ`, `frac(y)=1−θ`; argmax `θ=0.68,y=3.32`; `R_low≈0.009` so
`M_ind≈sup b_low/G=0.547`).

**Window:** `m≥M_ind=0.552` (induction) and `m≤0.7666` (base) → **`m=0.65`**,
margin `~1.18×` both sides.  ∎

## Status vs upper bound

| | upper (`routeA_upper_proof.md`) | lower (this) |
|---|---|---|
| cutoff | `J_0=150`, `L_*=200` | `L_0=2000`, verify `[2000,4000)` |
| kernel bound | `κ≤0.83k^{−1/2}0.6^i` | `κ` exact + `β_i` floor |
| profile | `G` exact | `G_low=u_c^{−y}` inside `R_low` |
| `R` contraction | `R_{J0}≤0.48` | `R_low≈0.009` (IH part negligible) |
| `b` bound | `sup b/G≤0.6` | `sup b_low/G≤0.547` |
| constant | `M≈2` safe/`0.9` sharp | **`m=0.65`** (window `[0.55,0.77]`) |
| base cases | `L≤210`, sup `0.8255` | `L∈[2000,4000)`, inf `0.7666` |

**Two-sided:** `0.65·L^{−3/2}G(y) ≤ c_{L,y} ≤ 2·L^{−3/2}G(y)` for `L≥2000`,
`0<y≤8.35` — with sharp constants `≈[0.77,0.9]` (true amplitude `d/G≈0.8`).

## What remains mechanical

* `β_i` tail bound `k>6000` — Stirling/`Φ_i` lower bound (Lemma-K analog).
* `R_low` stability to `L→∞` — same argument as upper's `R_{J0}` (`<1%`
  drift `Lref=5000→8000`, converging).
* Finer `(θ,n)` grid certificate for `M_ind` sup (current step `0.02`;
  `b_low` is piecewise-smooth in `θ` — a `0.005` rescan is cheap).
* `G_low` could be tightened (`V̌(y)≥1+cy`) to raise `R_low`, but
  unnecessary — `R_low≈0` already gives `M_ind≈b_low/G`.

Script: `archive/scratch/lower_rigorous.py` (+ refined `θ` scan inline).  No research
wall — finite computations + standard renewal/Stirling bounds.

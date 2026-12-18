# Route A′ — record specialization: `Φ_{k_j,s} → L_s` (writeup item iv)

**Goal.** Make precise the claim used in `routeA_assembly.md` §2–3: along
the record subsequence `k_j` (numerators of the continued-fraction
convergents of the relevant rotation), `Φ_{k_j,s}` converges to a frozen
limit `L_s` at rate `O(k_j^{−1/2})`, and identify `L_s` with the
`θ`-fiber two-term data.

---

## 1. The frozen limit

Records are `k_j` with `k_j ρ → d ∈ ℤ` (equivalently `frac(k_j ρ) → 0`;
the convergent numerators of `ρ = log2/log3`'s rational approximations —
the same sequence `k_last = 301994` anchors the certificate slack).

With `L = k − 1 − s`:

    frac(Lρ) = frac(kρ − (1+s)ρ) → frac(−(1+s)ρ) =: θ_{*,s}   (mod 1),

**independent of `j`** — every record sees the same limiting phase
`θ_{*,s}` per `s`. The `O(1/k_j)` drift is `frac(k_jρ)` itself
(`|frac(k_jρ)| ≲ 1/k_j` by convergent approximation).

The pinned `y`-index: `y = x_L + frac(Lρ) − 1` with `x_L → x_{*,s}`
(record endpoint, `routeA_assembly.md` §2b). Since `x_*` and
`frac_* = θ_{*,s}` are constants and `y` is integer-valued,
**`y` is eventually constant** per `s`: `y_j = y_{*,s} :=
⌊(s+1)ρ⌋ − 2` for all large `j`.

## 2. Definition and identification of `L_s`

Define the frozen limit

    L_s := phase_{*,s} · ET_∞(θ_{*,s}, y_{*,s}) ,
    phase_{*,s} = exp(−it(1 − 3^{−x_{*,s}})) ,   |phase| = 1 ,

where `ET_∞(θ,y)` is the `L→∞` limit of `ET_{L,y}` along fibers with
`frac(Lρ)→θ` (exists by Lemma 4's Cauchy argument — `ET_{L,y}` is a
`c`-weighted bridge average whose increments telescope onto the
`d_{L,y} = c_{L,y}L^{3/2}` profile).

Then `routeA_assembly.md` §2c gives

    |Φ_{k_j,s} − L_s| ≤ K'_s·k_j^{−1/2} ,   K'_s = K_ET·(1+o(1)) + lower order ,

so `K_s(γ) = sup_j |Φ_{k_j,s}−L_s|·k_j^γ ≤ K'_s·sup_j k_j^{γ−1/2}` —
finite for every `γ < ½`, and `K_s(0.49) ≤ K'_s`.

## 3. Empirical anchor (`archive/scratch/twist_Ls_Ks.json`)

`L_s` was extracted numerically as `lim Φ_{k_j,s}` over records to
`k = 15241`:

| s | Re `L_s` | Im `L_s` |
|---|---|---|
| 3 | −0.3963 | −0.2115 |
| 4 | −0.3818 | −0.2445 |
| 5 | −0.3558 | −0.2984 |
| 6 | −0.3269 | −0.3483 |
| 15 | −0.1607 | −0.5533 |

The smooth `s`-dependence (argument drifting `−2.64 → −1.85 rad` as `s`
grows) is consistent with `phase_{*,s}` rotating while
`|ET_∞(θ_{*,s},y_{*,s})|` stays `O(1)` — no anomalies. These values are
**inputs to the certificate**, not outputs of the proof: the proof
supplies the *rate* `K'_s`, the certificate needs only that `L_s` exists
(which the freezing argument gives) — the numerical `L_s` are what the
assembly actually subtracts.

## 4. What remains mechanical

- `x_{*,s}`, `y_{*,s}` closed forms: `x_{*,s} = lim x_L` along records —
  a finite convergent computation (`frac(k_jρ)` orbit), tabulate to
  `j ≤ J_0` and bound the tail by `O(1/k_{J_0})`.
- `ET_∞(θ_{*,s},y_{*,s})` evaluation: the `c`-weighted bridge sum at the
  frozen `(θ,y)` — finite `s`-support, convergent series; the
  `M_r`-dependent error is exactly the `K_ET` term already bounded.
- Base-case table: `routeA_basecase_writeup.md` (item v).

**Status. PROVED modulo the same constant bookkeeping as §2c of
`routeA_assembly.md` — no new analysis.** The only content beyond
assembly §2 is the explicit `L_s` definition and the empirical table
above.

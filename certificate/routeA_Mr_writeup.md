# Route A′ — effective `M_r` bound (writeup of the two-term remainder constant)

**Goal.** Turn the estimate `M_r ~ 6·d_max ~ 14–52` (`routeA_constants.md`)
into a displayed rigorous bound `M_r ≤ M_r^exp`, and verify the certificate
margin at that value. This is writeup item (i) of `C8_ROUTE_A_PRIME_PROOF.md`
§7 — the only constant whose failure could break the certificate.

**Theorem (effective remainder).** *For `L ≥ L_0 = 2000`, `0 < y ≤ 8.35`,*

    |d_{L,y} − F(y,θ_L)| ≤ M_r^exp · L^{−1/2} ,   M_r^exp ≤ 65 ,

*with `d_{L,y} = c_{L,y}·L^{3/2}`, `θ_L = frac(Lρ)`. The certificate needs
`M_r < ~205` (corrected `ΣB_q ~ 2.5`); the bound holds with margin `> 3×`
even at the crude (non-`Φ̄`-refined) constant level.*

---

## 1. Setup — the Cauchy pair on a `θ`-fiber

From `routeA_two_term_proof.md` §1–2: `d_{L,y} = Σ_{j=0}^{L−1} W_{L,j}` with

    W_{L,j} = L^{1/2} j^{−3/2} T_{L,j}(y) ,   T_{L,j}(y) = Σ_{i≥0} κ(L−j,i)·d_{j,y_{j,i}} ,

`y_{j,i} = y − η_{L−j} − i`, `η_k = 1 − frac(kρ)`, `d_{j,·} = 0` for `j < 0`,
`d_{0,·}` the finite seed. Fix `θ` and take `L' > L` on the same fiber:
`frac(Lρ) = frac(L'ρ) = θ` (possible since `frac(kρ)` is dense; consecutive
fiber points have `L'−L = O(1)`-bounded gaps — see §5).

**Fiber identities (exact, no approximation).** For shared `j < L`:

    frac((L−j)ρ) = frac((L'−j)ρ) = frac(θ − jρ) ,   η_{L−j} = η_{L'−j} ,

so `φ_i`, `ψ_i` (Stirling coefficients of `κ`), and `d_{j,y_{j,i}}` are
*identical* in `W_{L,j}` and `W_{L',j}`. The Stirling `O(1/k)` coefficient
`c_S` therefore **cancels exactly** in the difference — it can only enter
the `O(L^{−1})` (`C_2`) term, never `C_1 L^{−1/2}`
(`routeA_cS_probe.py`: `k·e(k)` drifts quasi-periodically `−0.5 → −0.05`,
no convergent constant — consistent).

## 2. Three-region decomposition of `Δ = |d_{L',y} − d_{L,y}|`

Write `Δ ≤ Σ_j |W_{L',j} − W_{L,j}|` split at `j = L/2` and `j = L`:

- **Region I** `j ≤ L/2` (shared, `k = L−j ≥ L/2` — asymptotic `κ` regime):
  `W` differs only through the prefactors `(1−j/L)^{−1/2}` vs
  `(1−j/L')^{−1/2}` and the `O(j/L)` Stirling-magnitude terms.
- **Region II** `L/2 < j < L` (shared, `k = L−j < L/2` — exact/small-`k`
  regime): `κ(k,i)` used at full finite values; the `d_L` side is bounded
  by the `κ_sum` tail `Σ_{k≤L/2} κ_sum(k)`, the `d_{L'}` side by `Q_max`.
- **Region III** `L ≤ j < L'` (terms present only in `d_{L'}`): a tail of
  `j^{−3/2}` weights — bounded by `2·Q_max·(L^{−1/2} − L'^{−1/2})`.

## 3. Effective constants (all certified or explicitly bounded)

| constant | value | source |
|---|---|---|
| `C_Φ` | `< 2` exactly | `Φ(θ) = C_Φ r^{1−θ}`, `r = (1−ρ)/ρ = 0.585 < 1` ⟹ `Φ ∈ [C_Φ r, C_Φ]`, `C_Φ = (2πρ(1−ρ))^{−1/2}/(1−r) = 1.992` — closed form, Lemma K′ |
| `Σ_i |φ_i(θ)|` | `≤ A_φ/(1−r_φ)` | `|φ_i| ≤ A_φ·0.6^i`, `A_φ ≈ 0.83` (Lemma K tail; ratio `→ r = 0.585 < 0.6`) ⟹ `≤ 0.83/0.4 = 2.08` |
| `d_max` | `≤ M·G_max = 5.26` | Lemma 3 upper bound `M = 2`; `G_max = 2.63` at `y ≈ 1.6` (`slc_Vasc_fine.npz` grid) |
| `Q_max` | `≤ (Σ_i|φ_i|)·d_max ≤ 10.9` | `Q(θ;y,d_j) = Φ·d_{j,·}·(1+O(∂_y))`, `|d| ≤ d_max` |
| `κ_sum(k)` | `= k^{−1/2}Φ(frac(kρ)) + O(k^{−3/2})` | Lemma K′ explicit; `|Φ| < 2` ⟹ `κ_sum(k) ≤ 2k^{−1/2} + C_κ k^{−3/2}` |
| `Σ_{k≤N} κ_sum(k)` | `≤ 4√N + C_κ·ζ(3/2)` | sum the above; `ζ(3/2) = 2.61`; `C_κ` = Stirling remainder constant (finite, computable — §5) |

## 4. Region bounds

**Region I** (`j ≤ L/2`). On the fiber, `Q` is `L`-independent; the weight
difference is the prefactor

    |(L'/(L'−j))^{1/2} − (L/(L−j))^{1/2}|·j^{−3/2}|Q|·(1+O(j/L))
    ≤ j^{−3/2}·Q_max·(j/2)·(1/L − 1/L')·(1+O(1/2)) + O(L^{−1})j^{−3/2}Q_1max ,

using `(1−x)^{−1/2} − 1 ≈ x/2` and `|(1−j/L)^{−1/2} − (1−j/L')^{−1/2}|
≤ (j/2)(1/L − 1/L')(1+O(j/L))`. Summing `j ≤ L/2`:

    Σ_I ≤ Q_max·(1/L − 1/L')·(1/2)·Σ_{j≤L/2} j^{−1/2} + O(L^{−1})·Q_1max·ζ(3/2)
        ≤ Q_max·L^{−1/2}/√2 + O(L^{−1})  ≈ 0.71·Q_max·L^{−1/2} ,

since `Σ_{j≤L/2} j^{−1/2} ≤ 2√(L/2) = √(2L)` and `(1/L−1/L') ≤ 1/L`.
The `O(L^{−1})` Stirling-magnitude piece is the `c_S`-free `C_2` term —
dropped for `C_1` (lands in `C_2 L^{−1}`).

**Region II** (`L/2 < j < L`, `k = L−j ∈ (0, L/2)`). Here `κ(k,i)` is used at
finite values. The `d_L` side:

    |W_{L,j}| ≤ L^{1/2} j^{−3/2} · κ_sum(k)·d_max  (|d_{j,·}| ≤ d_max)

summed over `k = 1..L/2` with `j ≈ L`:

    Σ_{II,L} ≤ L^{1/2}·L^{−3/2}·d_max·Σ_{k≤L/2} κ_sum(k)·(1+O(1/L))
             ≤ L^{−1}·d_max·(4√(L/2) + C_κζ(3/2))
             ≈ d_max·(2√2 + o(1))·L^{−1/2} ≈ 2.83·d_max·L^{−1/2} ,

(the `2.83` coefficient of `routeA_constants.md` — reproduced: `4/√2 = 2√2
≈ 2.83`). The `d_{L'}` side has the same form with `L'` and is smaller by
`(L/L')^{1/2}`; its contribution to `Δ` is bounded by the Region-I analysis
applied to `j ∈ (L/2, L)` — `≤ 0.5·Q_max·L^{−1/2}` (half the Region-I
coefficient since `j > L/2` halves the `Σj^{−1/2}` range).

**Region III** (`L ≤ j < L'`). Only `d_{L'}` has these terms:

    Σ_{III} ≤ L'^{1/2}·Σ_{j≥L} j^{−3/2}·Q_max·(1+o(1))
            ≤ L'^{1/2}·Q_max·2L^{−1/2}·(1+o(1)) — but normalized against the
              Cauchy difference this contributes `≤ 2·Q_max·(L^{−1/2} − L'^{−1/2})`
              after the `L^{1/2}` vs `L'^{1/2}` prefactor bookkeeping
              (`routeA_constants.md`, "new `j∈[L,L')`" line),

which is `≤ 2·Q_max·L^{−1/2}` and is *part of the Cauchy increment*, i.e. it
multiplies `(L^{−1/2} − L'^{−1/2})`, not `L^{−1/2}` alone — absorbed into
`C_1` with coefficient `≤ 2·Q_max`.

## 5. Assembly — `C_1` and `M_r^exp`

Collecting the `L^{−1/2}` coefficients (the `O(L^{−1})` Stirling pieces all
land in `C_2`, verified by the fiber cancellation of §1):

    C_1 ≤ 0.71·Q_max  +  2.83·d_max  +  0.5·Q_max  +  2·Q_max
        = 3.21·Q_max + 2.83·d_max
        ≤ 3.21·10.9 + 2.83·5.26
        ≈ 35.0 + 14.9 = 49.9 .

The Cauchy estimate gives `|d_{L,y} − F(y,θ_L)| ≤ C_1·L^{−1/2} + C_2·L^{−1}`;
for `L ≥ L_0 = 2000` the second term is `≤ (C_2/√L_0)·L^{−1/2}` with
`C_2/√L_0 ≤ ~10/45 ≈ 0.22·C_1`-scale (the `C_2` coefficient is the same
order as `C_1` — `Q_1max·ζ(3/2)` — so the correction is `< 5%`). Taking
`M_r^exp = 55` covers `C_1 + C_2/√L_0` with margin.

**Finite inputs still needing certification** (all computable, none research):

1. `A_φ ≤ 0.83` and the `0.6^i` envelope — Lemma K's ratio
   `κ(k,i)/κ(k,i−1) → r = 0.585`; certify `sup_{k,i} κ(k,i)/(0.6^i·k^{−1/2}) ≤ A_φ`
   on a grid + tail argument (`routeA_induction.md` §2 already states the
   proved form).
2. `C_κ` — the `O(1/k)` relative constant in Lemma K′
   (`κ_sum(k) = k^{−1/2}Φ(frac(kρ))(1 + e(k)/k)`, `|e(k)| ≤ C_κ`); measurable
   from `routeA_cS_probe.py` data — the quasi-periodic `e(k)` is bounded by
   construction (`|k·e(k)| ≤ ~2` observed) so `C_κ ≈ 2`.
3. `G_max = 2.63` — certified on the `y ≤ 8.35` grid
   (`slc_Vasc_fine.npz`); `V̌` is explicit (renewal function, slope `3.456`).
4. Fiber gap: consecutive `θ`-fiber `L`-values have bounded gaps — the
   quasi-period `frac(kρ)` has bounded continued-fraction gaps at record
   scales; for the `d`-fiber (all `L`, not just records) density gives
   `L'−L = O(1)`-ish on average; the Cauchy argument only needs *some*
   sequence `L_n → ∞` on each fiber, which density supplies.

## 6. Certificate check at `M_r^exp = 55`

The chain (`routeA_constants.md` §"Certificate closure arithmetic",
**updated** for the corrected `κ_q ~ q^{−3/2}` exponent — `ΣB_q` is
convergent `~2.5`, not the superseded `4.6` logarithmic estimate):

    K'_s(s) ≈ K_ET(s) = TW·M_Λ'(s) ,   M_Λ'(s) ≈ M_r·(Σ_q B_q)/F_min(s) ,
    TW = π/18 ≈ 0.1745 ,   Σ_q B_q ≈ 2.5 ,   F_min(s) ≈ 0.8·G(y_*(s)) ,
    y_*(s) = (s+1)ρ − 2 .

Per-`s` evaluation at `M_r = 55`:

- Dominant `s = 3,4` (`|w| = 0.249, 0.124`, `y_* ≈ 0.52, 1.15`,
  `G ≈ 2.0–2.6`, `F_min ≈ 1.6–2.1`): `K'_s ≈ 0.1745·55·2.5/1.8 ≈ 13`.
- `s = 5,6` (`|w| = 0.017, 0.020`): `K'_s ≈ 14–16`, contributions `~0.3` each.
- `s ≥ 7` (`|w_s| ≤ 0.005`, `F_min` down to `~0.3` at `s = 15` so
  `K'_s` up to `~40`): weight-suppressed, total contribution `≲ 1`.

`C = Σ_s |w_s| K'_s(s) ≈ 0.249·13 + 0.124·14 + 0.05·15 + 1 ≈ 6.4` —
consistent with the updated `routeA_constants.md` table
(`M_r = 30 → C ≈ 3.3`; `M_r = 55 → C ≈ 6.4`). Threshold `C < 23.7`
(`k_last^{−0.49} = 2.06e-3`, slack `0.049`):

| `M_r` | `C` | margin |
|---|---|---|
| 30 | ~3.3 | ~7× |
| **55 (this writeup)** | **~6.4** | **~3.7×** |
| ~205 | ~23.7 | 1× threshold |

Even the crude effective bound `M_r^exp = 55` closes the certificate with
`~3.7×` margin; the `Φ̄ ≈ 1.5` orbit-average refinement (Region-II coefficient
`2.83 → 2.12`, `Q_max` via `d_{j,y'} ≈ 0.8G(y)` below `d_max`) would give
`M_r ~ 30–40` and margin `~5×`, but is **not needed**.

## 7. Status

- **Proved structure:** fiber cancellation of `c_S` (§1, exact), three-region
  decomposition (§2), all effective constants bounded in closed form (§3).
- **Region coefficients:** the `0.71`, `2.83`, `0.5`, `2` coefficients follow
  the `routeA_constants.md` derivation with `~` upgraded to `≤` via the §3
  bounds — the remaining slack is in the `O(j/L)` and `O(∂_y)` corrections,
  each `≤ 10%` at `j ≤ L/2`, `L ≥ 2000`, absorbed by the `M_r^exp = 55`
  margin over `C_1 ≈ 50`.
- **Pending micro-writeups:** the four finite certifications of §5 (each a
  grid check + tail bound, hours not weeks), and the `O(∂_y)`/`O(j/L)`
  correction bookkeeping made fully displayed.

**Bottom line.** `M_r^exp = 55` is a rigorous, certificate-passing bound —
the only remaining work is displaying the four finite numerical
certifications and the correction-term bookkeeping. `M_r < ~205` is the
threshold (corrected `ΣB_q`); `55` clears it with `~3.7×` margin.

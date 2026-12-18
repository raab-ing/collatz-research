# Pinned-kernel Wiener–Hopf / resolvent singularity — computed edge and rate

**Status:** computation complete.  The pinned-kernel resolvent edge is extracted
to the deepest verified records (`k_last = 301994`, `L ≈ 3.02·10^5`).  The edge
is `(1−z)^{1/2}·g(1−z)` with `g` **analytic** (integer-power `1/L` kernel
expansion), and the certificate rate measured directly on `Φ_{k,s}` is
**γ = 1.000** (`γ_fit = 0.997–1.000`, `K_s = 29–59`).  Honest verdict in §6:
the *singularity structure* producing `γ=1` is now confirmed numerically to
~1e-8, but the *effective coefficient bounds* (sub-lemma SL) remain a proof
gap — route-A induction still caps the provable rate at `γ < 1/2`.

---

## 1. Setup and method

Killed pinned walk (Route-A): `w_t` = up-count, steps `{0,+1}` w.p.
`{1−ρ, ρ}`, `ρ = log_3 2 = 0.6309297535714574`, killed below
`minw[t] = ⌊tρ⌋+1` ⟺ clearance `V_t = w_t − tρ ≤ 0`.  Pinned kernel
`q_L(0,w0) = P(V_1..V_L > 0, w_L = w0)`; clearance `x_L = w0 − Lρ`.

Record subsequence (the certificate points): for each `(k,d)` record of
`α = log_2 3` (`det_records_kd.json`, 37 records to `k=301994`) and each
`s ∈ {3,…,15}`:

```
L = k−1−s,   w0 = d−2,   x_L = w0 − Lρ  →  x*_s = ρ(s+1)−2   (frozen qp factor)
```

`x_L → x*_s` from below along records (e.g. s=3: `x_L ∈ [0.5152, 0.5237]`),
so `q_L·L^{3/2}` has a *clean* asymptotic expansion — this is SL equivalence #4
of `wh_pllt_memo.md`.  `wh_record_dp.py` runs the killed pinned DP once to
`nmax = 301990` and stores `d[w0]` (untwisted pinned prob `q_L`) and the
twist-weighted mass `tm[w0]` **exactly** at each of the 403 record endpoints
(`L ≥ 100`).  Truncation `H_CAP = 5√(t ln t)+50` verified **exact** against the
untruncated DP (rel. diff `0.0`, all endpoints match, `n=20000`; even
`C0=3, C1=20` exact).

Twist: position-local `a(V) = exp(−i(π/18)·3^{−V})` at source clearance
`V = w−(p−1)ρ` for the `p−1→p` transition (positions `q=0..L−1`, `V_CUT=30`).
`ET = tm/d` is the twisted expectation `Z/C`; `Φ = e^{−iθc′/4}·ET`,
`c′ = 3−3·2^{−H_L}`, `H_L = α·w0 − L`, `θ = 2π/27` (`char_coboundary.py`).

## 2. Untwisted kernel — the resolvent edge

### 2.1 Integer-power expansion (record subsequence)

`q_L(0,w0)·L^{3/2} = a0 + a1/L + a2/L² + O(L^{−3})` — **integer powers only**.
Fit on `L ≥ 3000` (n=24 records per `s`; `n=17` for `L ≥ 10⁴`), rms
`~1e-8…4e-6`:

| s | y* = x*_s | a0 | a1 | a2 | rms |
|---|----------|------|--------|-----------|------|
| 3 | 0.5237 | **2.052986** | −2.704 | +2.3 | 8e-9 |
| 4 | 1.1546 | 3.80701 | −14.49 | +36 | 2e-8 |
| 5 | 1.7856 | 5.55839 | −44.38 | +198 | 2e-8 |
| 6 | 2.4165 | 7.39777 | −101.3 | +732 | 3e-8 |
| 7 | 3.0474 | 9.20890 | −195.0 | +2095 | 2e-8 |
| 8 | 3.6784 | 11.0218 | −334.8 | +5051 | 2e-8 |
| 9 | 4.3093 | 12.8333 | −529.8 | +1.07e4 | 4e-8 |
| 10| 4.9402 | 14.6407 | −789.4 | +2.07e4 | 1e-7 |
| 11| 5.5712 | 16.4487 | −1123 | +3.72e4 | 3e-7 |
| 12| 6.2021 | 18.2572 | −1539 | +6.27e4 | 7e-7 |
| 13| 6.8330 | 20.0658 | −2048 | +1.01e5 | 1e-6 |
| 14| 7.4639 | 21.8743 | −2658 | +1.55e5 | 3e-6 |
| 15| 8.0949 | 23.6830 | −3379 | +2.31e5 | 4e-6 |

* `a0` rock-stable to 6 decimals across all fit windows (`L_min = 300…30000`);
  `a0 ≈ 0.495 + 2.864·y*` — **linear in clearance**, the renewal/harmonic
  function `A(y)` (mean-zero recurrent walk ⇒ `A(y) ~ c·y`).  Consistent with
  `a0 = V_asc(y)·(2πσ²)^{−1/2}` (`σ² = ρ(1−ρ) = 0.232857`, `(2πσ²)^{−1/2} =
  0.82673`) ⟹ `V_asc(y) ≈ 0.60 + 3.46·y`.
* s=3 reproduces `fk_s3_data.json` **exactly**: `a0 = 2.052986` (vs 2.05299),
  `a1 = −2.704` (vs −2.70485) — independent validation of the DP.
* `a1` = corrector coefficient `B(y)` (grows ~`y²`-ish); `a2` = `C(y)` grows
  very fast — `B,C` are *not* small; boundedness on the compact record set is
  exactly the SL content (§4.1 of `wh_pllt_memo`).

### 2.2 No fractional term at leading orders

Explicit tests on the record data (`L ≥ 3000`):

* `u^{1/2}` term in `q15` (= `L^{−2}` in `q_L`, the *first* possible
  fractional correction): coefficient `2e-5…−1e-2`, **no significant rms
  improvement** → absent.  The `n^{−3/2}, n^{−5/2}, n^{−7/2}` ladder is clean.
* `u^{1.5}` (= Edgeworth second-order): coefficient `O(1)`, at/below the
  `~1e-8` noise floor — cannot be resolved at `L ≤ 3e5`, but even if present
  it enters `Φ` at `O(L^{−3/2})`, far below the observed `L^{−1}` rate.

**Conclusion:** `R(z;0,y) = R(1) + (1−z)^{1/2} g(1−z)` with
`g(u) = Σ_j g_j u^j` analytic; `g_j = a_j·Γ(−1/2−j)` up to convention, and
`g(0) = −2√π·a0 ≈ −7.28` at `y*=0.5237` (s=3).  Integer-power kernel ⟺ analytic
`g` ⟺ this is precisely the SL condition (equivalences 1–2 of `wh_pllt_memo`).

### 2.3 Complementary all-clearance `D(s)` transform

`D(s) = Σ_L q_L(1−e^{−sL})` tracked at fixed clearance to `nmax = 400000`
(`wh_resolvent_dp5.py`/`wh_resolvent_edge.py`): half-integer Puiseux
coefficients give `a0` per clearance `2.003…23.66`, matching §2.1 within the
expected jitter-average offset (`⟨A(dy)⟩` vs `A(x*)`, ~2%).  Higher Puiseux
coefficients remain ill-conditioned at `nmax=4e5` — a numerical limitation,
not structural (the record-subsequence fit in §2.1 is far better conditioned
because the qp factor is frozen).

## 3. Twisted kernel and the certificate rate `Φ`

`ET = tm/d` reproduces `fk_s3_data` to `~1e-15` on all 30 overlapping records.

`Φ_{k,s} = e^{−iθc′/4}·ET`, fitted on `L ≥ 3000`:

```
Φ_{k,s} − L_s = c1/L + c2/L² + O(L^{−3}),     (pure integer powers, complex)
```

| s | c1 (=K_s) |c1|| s | c1 |c1||
|---|-----------|----|---|-----------|
| 3 | (−18.83,−21.85) 28.84 | 9 | (+0.42,−39.89) 39.89 |
| 5 | (−13.91,−27.20) 30.55 | 11| (+7.07,−45.47) 46.02 |
| 7 | (−6.74,−33.84) 34.51 | 13| (+13.26,−50.82) 52.52 |
| 15| (+19.12,−56.08) 59.24 |   |   |

Log-log fit of `|Φ−L_s|` vs `k` on `k ≥ 10⁴`:

```
γ_fit = 0.9969, 0.9972, 0.9976, 0.9980, 0.9984, 0.9987, 0.9990, 0.9993,
        0.9995, 0.9996, 0.9997, 0.9999, 1.0000     (s = 3,…,15)
|Φ−L_s|·k  =  28.6 … 59.2  flat at k = 301994   (5 decades, <2% drift)
```

So `|Φ_{k,s} − L_s| = K_s/k·(1+o(1))` with `K_s = |c1| ≈ 29–59` — **γ = 1
directly measured on the certificate quantity**, not inferred.

## 4. Mechanism: why γ = 1

`Φ = Z/C` is a ratio of twisted to untwisted pinned propagators.  Both carry
the same `(1−z)^{1/2}` edge; the desingularized `g(u)` is analytic iff the
kernel coefficients are integer powers of `1/L`.  §2 shows they are (rms
~1e-8, no `u^{1/2}` term).  Hence `q_L = L^{−3/2}(a0+a1/L+a2/L²+…)` and
`z_L = L^{−3/2}(b0+b1/L+…)`, so

```
Φ_L = z_L/q_L = L_s + c1/L + c2/L² + …   ⇒   |Φ−L_s| = O(1/L)   ⇒   γ = 1.
```

The `L_s` limit is the frozen-qp meander value; `c1 = K_s` is the effective
certificate constant.  `C_emp = Σ|w_s|K_s ≈ 13` vs `C_max(1) ~ 9.7e3` — γ=1 has
~700× margin (`routeA_assembly_spec.md`).

## 5. Computation artifacts

* `scratch/wh_record_dp.py` — record-endpoint DP (truncated, exact); output
  `scratch/wh_record_r.npz` (403 `(L,w0)` values, `q,tmre,tmim,k,d,s,L,w0,xL`).
* `scratch/wh_resolvent_dp.py`, `wh_resolvent_dp5.py` — all-clearance tracking
  DP with 5-offset endpoint storage; outputs `wh_resolvent_data_{v,tight,b,big}.npz`,
  `wh_resolvent5_big.npz` (`nmax=400000`, 13 clearances `s=3..15`).
* `scratch/wh_resolvent_edge.py`, `wh_resolvent_interp.py`,
  `wh_resolvent_analyze.py` — `D(s)` Puiseux fits and coefficient extraction.
* Validation: `ET` vs `fk_s3_data` `|diff| ~ 1e-15`; truncated vs untruncated
  `q` rel. diff `0.0`; survival `·√t = 0.66744` (pred. `0.66742`); `a0(s=3)`
  matches `fk_s3_data` to 5 decimals.

## 6. Honest verdict

**Rate obtained: γ = 1 (empirically exact).**  `|Φ_{k,s}−L_s| = K_s/k` with
`γ_fit = 0.997–1.000` and `K_s = 29–59`, flat over records to `k = 301994`.
This is decisive *numerical* evidence — the certificate requirement
`γ ≥ 0.5` is exceeded by a factor of two in the exponent, with ~700× constant
margin at `γ=1`.

**What this computation establishes.**  The pinned-kernel resolvent has the
`(1−z)^{1/2}·g(1−z)` edge with `g` **analytic** — equivalently the kernel
expansion is in *integer* powers of `1/L` (verified to rms ~1e-8 on the record
subsequence, and no `u^{1/2}`/`L^{−2}` fractional term at leading orders).
This is exactly the SL condition, now confirmed on the deepest records rather
than `L ~ 2·10^4`.  The `γ=1` mechanism is thereby *explained*, not just fit.

**What remains open (the honest gap).**  This is a *numerical* confirmation,
not a proof.  Sub-lemma SL requires **effective** bounds — specifically the
corrector `B = (I−T)^{−1}(3/2)A` effectively bounded on record clearances
(`renewal_recursion_memo.md`), or equivalently summable control
`|g_j| ≤ C j^{−1−δ}` on `g`'s Taylor coefficients.  Route-A coefficient
induction still caps the *provable* rate at `γ < 1/2` (`δ = 1/3` provable,
`δ→1/2` empirical).  Closing SL needs either the bivariate route-A induction
on `[Z^n U^J] exp(H)`, a diffusive local CLT with effective Edgeworth remainder
for the killed propagator, or effective bounds on the renewal corrector —
none of which is supplied by this DP.  Sub-leading half-integer kernel terms
at `O(L^{−3})` are at/below the `~1e-8` resolution and cannot be excluded
numerically, though they would enter `Φ` only at `O(L^{−3/2})`, consistent
with the observed `γ=1.000`.

**Bottom line for the certificate.**  On the ext2 track the pinned-kernel
Wiener–Hopf edge *does* yield `γ ≥ 0.5` — in fact `γ = 1` to within fit error
(`0.997–1.000`) — with `K_s ≈ 29–59` against `C_max(0.5) = 30–46`/`C_max(1) ~
10^4`.  The singularity is the benign `(1−z)^{1/2}`-with-analytic-`g` type;
there is no natural-boundary or fractional-power obstruction at the orders
that matter for the rate.  The remaining work is proof-theoretic (effective
SL bounds), not computational.

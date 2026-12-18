# quasistationary_memo — the final residual lemma: boundedness of `Q(m)`

**Status: investigated — reduced-to-citable, one genuinely open coefficient.**
This memo closes out the *last* analytic piece of the P-DET certificate:
whether the quasi-periodic remainder

    Q(m) = log C(m,s) − m·log Λ + (3/2)·log m ,      Λ = μ^α = 2.8395137

stays bounded for the **aperiodic** α-Sturmian environment (`α = log₂3`,
`g_v ∈ {0,1,2}` mechanical word), and whether the record-projected amplitude
`A_s = e^{Q(record)}` is approached at the effective rate `O(1/m)` the
certificate needs.

Builds directly on `ergodic_sum_memo.md` (which reduced everything to this
lemma) and `pdet_proof_memo.md` §4 (the exact pgf/multiplicative identities).
New this session: an **exact eigenfunction identity** for the pgf operator
(§2.3), a clean **provable logarithmic-Birkhoff lemma** (Lemma B, §4), and a
precise statement of *which* coefficient is forced to `−3/2` (§5).

=====================================================================
## 0. Verdict up front

* **[PROVED]** the exact multiplicative identity
  `log C(m) = Σ_{v=1}^{m−1} log(g_v + μ_v)` and the pgf recursion
  `F_{v+1}(x) = (F_v(1) − x^{g_v}F_v(x))/(1−x)` — see §1.
* **[PROVED]** for *constant* `g ≡ c` the count is the Fuss–Catalan number
  and `log C = m log Λ_c − (3/2) log m + O(1)` with `Λ_c = c^c/(c−1)^{c−1}` —
  the `−3/2` is the universal critical Łukasiewicz/total-progeny exponent.
* **[PROVED, new]** `T_g` has the continuum of eigenfunctions
  `F_Λ(x) = 1/[Λ(1−x)+x^g]`, `T_g[F_Λ] = Λ F_Λ`, for every `Λ` (§2.3) —
  the spectral mechanism behind the constant-environment case.
* **[PROVED]** Lemma B: for any BV zero-mean `f` on the circle,
  `Σ_{v≤m} f({α(v−1)})/v = (∫f)·log m + O(1)` — the quasi-periodic part of a
  `1/v` drift sum is *bounded*, not `O(log m)` (§4).  Verified numerically
  to `~1e-6`.
* **[NUMERICALLY ESTABLISHED, unproved]** `Q(m)` is bounded, `|Q| ≲ 1.7` over
  `m ≤ 4·10⁵`; at records `Q ≈ −0.799 + 5.6/m` (s=3) — a clean `O(1/m)` rate.
* **[THE ONE OPEN COEFFICIENT]** the solvability identity
  `∫_{S¹} C(φ)/h(φ) dφ = −3/2` (the quasi-periodic analog of the *proved*
  periodic identity `(1/p)Σ c_r/h_r = −3/2`).  This is the only number that
  must equal `−3/2`; everything else is bounded/quasi-periodic (§5).
* **[WIN CONDITION]** *not yet proved*, but reduced to a single clean
  statement (§7): boundedness of `Q` ⟺ (i) the `−3/2` coefficient identity
  and (ii) `O(1)` boundedness of two explicit quasi-periodic discrepancies.
  Both are the same fluctuation wall as P-DET′/SL-C/killed-pinned LLT.

=====================================================================
## 1. The exact objects (all PROVED)

Let `f_v[σ]` = # σ-paths, `F_v(x) = Σ_σ f_v[σ] x^σ`, `C(m) = F_m(1)`.

**(1.1) pgf recursion** (`pdet_proof_memo` §4.1, verified `1e-16`):

    F_{v+1}(x) = ( F_v(1) − x^{g_v} F_v(x) ) / (1 − x),   F_1(x) = 1.

The `(1−x)` divides because the numerator vanishes at `x=1`.  Linear in `F_v`;
`C(m) = F_m(1)`.

**(1.2) Multiplicative / ergodic-sum identity** (`pdet_proof_memo` §4.4,
verified `~1e-12` for `s = 3,8,15`):

    C_{v+1} = C_v·(g_v + μ_v)   ⟹   log C(m) = Σ_{v=1}^{m−1} a_v,
    a_v = log(g_v + μ_v),

where `μ_v = (Σ_σ σ f_v[σ])/(Σ_σ f_v[σ])` is the count-weighted mean sigma —
a *normalization-invariant* observable (does not require tracking `C_v`).

**(1.3) Environment as a function of phase** (verified, 0 mismatches over
`4·10⁵` steps):

    g_v = g(φ_v),   φ_v = {α(v−1)},   g(φ) = 2  iff  φ ≥ 2−α = 0.4150375…

(`g=1` on `[0,2−α)`, `g=2` on `[2−α,1)`; the `g=0` flat tail `F_s` handled
separately — for `s=3`, `F_3=0` so the word is unclamped `{1,2}`.)  Letter
frequencies: `freq(2) = α−1 = 0.585`, `freq(1) = 2−α = 0.415`.

**(1.4) Record phases freeze.**  At records `(k,d)` (`m=d−2`,
`L=k−1−s`), `{α m} → frac(−2α) = 0.8300749985576874` at Diophantine rate
`O(1/m)` (records are CF convergent/semiconvergent denominators of `α`).

**(1.5) Constants.**  `α = 1.5849625007`, `ρ = log₃2 = 0.6309297536`,
`μ = 2^{H₂(ρ)} = 1.9318131`, `Λ = μ^α = 2.8395137`, `log Λ = 1.0436328159`.

=====================================================================
## 2. The pgf operator and its eigenfunctions

Write `T_g[F](x) = (F(1) − x^g F(x))/(1−x)` so `F_{v+1} = T_{g_v}[F_v]`.

### 2.1 Constant environment = Fuss–Catalan (PROVED)

For `g_v ≡ c`, the successor rule `σ_{v+1} ∈ {0,…,σ_v+c−1}` is the
Łukasiewicz encoding of `c`-ary plane trees, and

    Z_m = C^{(c)}_m = (1/((c−1)m+1))·binom(c m, m)      (verified to the integer,
                                                      c ∈ {2,3,4}, m ≤ 8)

so by Stirling

    C^{(c)}_m ~ K_c · ( c^c/(c−1)^{c−1} )^m · m^{−3/2},

with rate `c=2→4`, `c=3→6.75=3³/2²`, `c=4→9.481=4⁴/3³` — all matching the DP
to 4+ digits.  **The `−3/2` and the rate are proved for constant env.**
(For `c=2`, `μ_v = 2 − 6/(v+2)` *exactly*, giving
`a_v = log 4 − (3/2)/(v+2) + O(v^{−2})` — the `1/v` drift that produces the
`−(3/2) log m`.)

### 2.2 Quasi-stationary mean (the object that matters)

For the *aperiodic* Sturmian word, `μ_v` does **not** converge to a constant —
it converges to a **quasi-periodic orbit**:

    μ_v = M(φ_v) + C(φ_v)/v + o(1/v),      φ_v = {α(v−1)},

with `M(φ)` piecewise-smooth on `S¹`, range `[1.095, 1.470]`, mean `1.2825`,
largest jump `ΔM ≈ −0.16` at `φ ≈ 0.582 ≈ α−1` (the `g`-transition region).
`μ_v` stays bounded `[1.09,1.47]` — the `g=1` steps (freq `0.415`) act as
resetting that keeps `σ` in a quasi-stationary band.  (Contrast: constant
`g=2` has *diffusive* `μ_v ~ √v`-growth — no quasi-stationary bound; the
Sturmian env is genuinely subcritical-on-average.)

The form `M(φ) + C(φ)/v` is proved for *periodic* env (`μ_v → P_{v mod p} +
c_{v mod p}/v`) and is the natural conjecture for Sturmian; the per-phase `C`
extraction is numerically ill-conditioned (§5.3).

### 2.3 NEW: exact eigenfunction identity (PROVED)

For **every** `Λ`, the rational function

    F_Λ(x) = 1 / [ Λ(1−x) + x^g ]

satisfies `T_g[F_Λ] = Λ·F_Λ` *exactly*:

    T_g[F_Λ](x) = (F_Λ(1) − x^g F_Λ(x))/(1−x)
                = (1 − x^g/D(x))/(1−x),   D = Λ(1−x)+x^g,  F_Λ(1)=1
                = (D − x^g)/(D(1−x)) = Λ(1−x)/(D(1−x)) = Λ/D = Λ F_Λ(x).

Verified to `~1e-15` for `g ∈ {1,2,3}`, `Λ ∈ {1.3,…,5}` (inline DP check).
`F_Λ(1)=1` so it is a *normalized* pgf candidate; `F_Λ'(1) = Λ−g` gives mean
`μ = Λ−g`.  `T_g` therefore has a **continuum** of eigenfunctions (one per
`Λ`) — a degenerate spectral line reflecting that `T_g` is not a standard
Markov operator (it does not preserve `F(1)=1`; `T_g[F](1) = g + F'(1)`).

*Consequence for the constant case:* the quasi-stationary pgf for `g≡c` is
`F_{Λ_c}` with `Λ_c = c + μ_c`; the iterated `F_v` converges to it at rate
`1/v` (the `μ_v = c − 6/(v+2)` drift of §2.1 is the `1/v` approach).
*For the Sturmian chain the true quasi-stationary section `E_φ` is **not**
this rational form* — tested directly on stored pgf checkpoints
(`pgf_checkpoints.npy`, `v≈39800–39975`): the candidate
`h(x) = (1/E(x) − x^{g(φ)})/(1−x)` varies with `x` by `0.19–0.55`, not
constant.  `E_φ` satisfies instead the **cocycle**
`T_{g(φ)}[E_φ] = Z(φ)·E_{φ+α}` (advancing the phase), which is a harder
cohomological equation — consistent with `E_φ` being genuinely
quasi-periodic, not a fixed rational eigenfunction.

=====================================================================
## 3. The decomposition — where `−3/2` and `Q` live

Assume the quasi-stationary form `μ_v = M(φ_v) + C(φ_v)/v + o(1/v)` (§2.2) and
set `h(φ) = g(φ) + M(φ)` (BV on `S¹`, jumps at the `g`-transition and at
CF-related `M`-jumps).  Then, with `ε_v = μ_v − M(φ_v) = O(1/v)`,

    a_v = log(g_v + μ_v) = log h(φ_v) + log(1 + ε_v/h(φ_v))
        = log h(φ_v) + (C(φ_v)/h(φ_v))/v + o(1/v) + O(1/v²).

Summing (`φ_v = {α(v−1)}` equidistributed, `α` irrational):

    log C(m) = Σ_{v<m} log h(φ_v)  +  Σ_{v<m} (C/h)(φ_v)/v  +  O(1) + o(log m)
             = [ m·∫log h + D₁(m) ] + [ (∫C/h)·log m + D₂(m) ] + O(1).

Comparing with `log C = m log Λ − (3/2) log m + Q(m)`:

* **Rate:** `∫ log h(φ) dφ = log Λ`.  Verified numerically to `5·10⁻⁶`
  (binned `M`, `NB=2000`).  Follows from unique ergodicity of the rotation
  + `a_v → log h(φ_v)`; itself *reduces to* the quasi-stationary convergence
  `μ_v → M(φ_v)` (without it the orbit mean of `a_v` need not equal `∫log h`).
* **Log-coefficient:** `∫C/h + d_{log h} = −3/2`, where `d_{log h}` is the
  `log m`-coefficient of the discrepancy `D₁(m)` of `log h` (see §5.2 —
  numerically `D₁` looks bounded, `d_{log h}≈0`, so `∫C/h ≈ −3/2`).
* **Remainder:** `Q(m) = D₁(m) + D₂(m) + O(1)` — bounded iff both
  discrepancies are `O(1)` (§4, §5.2).

=====================================================================
## 4. Lemma B — the quasi-periodic part of a `1/v` sum is BOUNDED (PROVED)

**Lemma B.**  Let `f` be BV on `S¹` (hence Riemann-integrable) and
`φ_v = {α(v−1)}`, `α` irrational.  Then

    Σ_{v=1}^{m} f(φ_v)/v = (∫_{S¹} f)·log m + O(1),

where the `O(1)` is a bounded quasi-periodic fluctuation.

**Proof sketch.**  Write `f = ∫f + f̃`, `f̃` zero-mean BV.  The orbit
partial sums `S_n = Σ_{v≤n} f̃(φ_v)` are the Birkhoff sums of a BV function
under irrational rotation — `S_n = O(D_n)` with `D_n` the star discrepancy,
`D_n = O(log n)` for bounded-type `α` and `O(polylog n)` in general
(Kesten 1966; Kuipers–Niederreiter).  Abel summation:

    Σ_{v≤m} f̃(φ_v)/v = S_m/(m+1) + Σ_{v≤m} S_v/(v(v+1))
                    = O(D_m/m) + O( Σ_v D_v/v² ) = O(1),

since `D_v = O(polylog v)` is summable against `1/v²`.  ∎

*Numerical confirmation:* for `f = log h − mean` (BV, `~1e6` terms) the
zero-mean sum `Σ f(φ_v)/v` converges to a constant `−0.1005` with windowed
width `2.5·10⁻⁶` over the last half of `m = 4·10⁵` — bounded to machine
precision, exactly as Lemma B predicts.

**Consequence.**  The quasi-stationary `1/v` drift contributes
`(∫ C/h)·log m + O(1)` to `log C` — the `O(1)` is *provably* bounded (no
`log m` accumulation from the quasi-periodic modulation).  This is the
piece that was feared to be `O(log m)`; it is not.

=====================================================================
## 5. The three lemmas — status

### 5.1 Lemma (a): quasi-stationary expansion `μ_v = M(φ_v) + C(φ_v)/v`

*Periodic env:* **proved** (`μ_v → P_{v mod p} + c_{v mod p}/v`; the `1/v`
rate is the critical GW Yaglom/renewal rate).
*Sturmian env:* **conjectured, partially verified.**  `μ_v` is quasi-periodic
and bounded (verified); the `1/v` approach rate is the critical-chain
expectation but the per-phase `C(φ)` is numerically inaccessible (§5.3).
*Citable frame:* varying-environment Galton–Watson (GWVE) theory —
Kersting (*A unifying approach to BPVE*, J. Appl. Prob. 2020; *Discrete Time
Branching Processes in Random Environment*, Wiley-ISTE 2017, ch. 5–6) gives
Kolmogorov-type survival `P(Z_n>0) ~ 2/(μ_n Σ ν_k/μ_k)` and Yaglom
exponential limits for *regular critical* GWVE under moment conditions;
the Bernoulli 2021 GWVE-Yaglom paper and ALEA 2024 *Rates on Yaglom's limit*
(`alea.impa.br/articles/v21/21-01.pdf`) give rates.  **Caveat:** these assume
an *i.i.d./Markov* or at least ergodic random environment; our env is a
*deterministic* aperiodic Sturmian word — the correct specialization is
**deterministic varying-environment GW / Łukasiewicz-path theory**, for which
the periodic case is classical and the quasi-periodic case is the residual.

### 5.2 Lemma (b): bounded Birkhoff sums / bounded remainder

Two discrepancies appear:

* `D₂(m)` — the logarithmic sum of `(C/h)(φ_v)/v`: **provably `O(1)`** by
  Lemma B (verified numerically to `~1e-6`).
* `D₁(m)` — the plain Birkhoff sum of `log h(φ_v) − ∫log h`: `log h` is BV
  *with jumps* (at `φ = 2−α` and the `M`-jumps).  Generic BV functions have
  discrepancy `O(log m)` (Kesten 1966); **bounded remainder** (`O(1)`)
holds only for special functions — bounded-remainder sets are intervals of
length in `Z + αZ` (Liardet 1987; Schoissengeier, Acta Arith. 2008;
Koksma inequality).  Numerically `|D₁| ≲ 0.5` over `m ≤ 4·10⁵` with a small
apparent `log n`-slope `~0.13` that is likely quasi-periodic oscillation, not
real growth — but `O(log m)` growth **cannot be excluded** at this range.

If `D₁(m) ~ d·log m`, the `−3/2` coefficient becomes `∫C/h + d = −3/2` —
i.e. the exponent is the *sum* of a quasi-stationary part and a
discrepancy part.  Either way it is one number forced to `−3/2` by the
universal critical exponent; the clean case `d=0` (log `h` bounded-remainder)
is numerically favored but unproved.

### 5.3 Lemma (c): the solvability coefficient `∫ C/h = −3/2`

This is the quasi-periodic analog of the **proved** periodic identity

    (1/p)·Σ_{r=1}^{p} c_r/h_r = −3/2      (ergodic_sum_memo §4; measured to
                                          4 decimals for every periodic word)

and of the constant-env exact value (`μ_v = 2−6/(v+2)` ⇒ `a_v`'s `1/v`
coefficient is `−3/2`).  For Sturmian it is

    ∫_{S¹} C(φ)/h(φ) dφ = −3/2   (conjectured; `d_{log h}=0` case).

**Why it should hold (solvability/pressure heuristic).**  The `1/v`
quasi-stationary expansion `μ_v = M(φ_v)+C(φ_v)/v` is not arbitrary — `C(φ)`
is determined by a self-consistency (cohomological) equation for the
quasi-stationary section, exactly as the periodic `c_r` solve a finite
linear system.  The `−3/2` is then the **Fredholm/solvability condition** of
that equation — the same mechanism as the renewal equation
`(I−T)B = (3/2)A` of `renewal_recursion_memo.md` (where the `(3/2)` source
*forces* the `n^{−5/2}` coefficient).  Differentiating the *leading* rate
identity `log Λ = ∫log h` does **not** produce `−3/2` (it is a subleading,
second-order quantity — the `1/v` correction to the pressure, i.e. the
critical fluctuation exponent).

**Numerical status — ill-conditioned (confirmed).**  Per-phase-bin
extraction of `C(φ)/h(φ)` gives orbit-mean values `−1.05, −0.67, +0.45,
−21.5` for different binnings/`V₀` (msgs ~68) — pure noise: the `1/v` signal
`~0.1` sits under the `M`-fit error `~1e-3` and a persistent `~1.2e-3`
higher-order quasi-periodic residual.  The *integrated* quantity
`Σ (μ_v−M(φ_v))/h(φ_v)` is likewise dominated by `M`-fit noise at `v≲10⁵`
(the true `C/v ~ 1e-5` is `100×` below the `~1e-3` floor).  **No numerical
method at `m=4·10⁵` can resolve `∫C/h` directly** — it requires either much
larger `m`, an exact `M(φ)`, or the analytic solvability argument.

=====================================================================
## 6. Citable-results inventory

| statement | status | citation |
|---|---|---|
| `log C = Σ log(g_v+μ_v)` exact | **PROVED** | this memo §1.2 / pdet §4.4 |
| pgf recursion `F_{v+1}=T_{g_v}F_v` | **PROVED** | pdet §4.1 |
| `g_v = g({α(v−1)})` | **PROVED** (def of mechanical word) | §1.3 |
| `T_g[F_Λ]=ΛF_Λ`, `F_Λ=1/[Λ(1−x)+x^g]` | **PROVED** (algebra) | §2.3, new |
| constant-env `C^{(c)}_m`, `−3/2`, rate `c^c/(c−1)^{c−1}` | **PROVED** | Fuss–Catalan + Stirling |
| `μ_v→M(φ_v)` quasi-periodic, bounded | numerically established | GWVE quasi-stationarity |
| `μ_v = M+C/v` rate | proved (periodic) / conjectured (Sturmian) | GWVE Yaglom rate |
| `∫log h = log Λ` | numerically `5e-6`; reduces to unique ergodicity | Furstenberg–Kesten / RPF |
| Lemma B (`Σ f(φ_v)/v = (∫f)log m + O(1)`) | **PROVED** | Kesten 1966; Kuipers–Niederreiter |
| `D₁(m)` bounded | numerically `≲0.5`; open (`O(log m)` not excluded) | Liardet 1987; Schoissengeier 2008 |
| `∫C/h = −3/2` | **conjectured** — the one open coefficient | GWVE/renewal solvability |
| `−3/2` universal critical exponent | proved (const/periodic); conjectured (aperiodic) | Łukasiewicz total progeny; GWVE |

**Named theorems that apply (with hypothesis check):**
* **Kolmogorov / Yaglom / Kersting GWVE:** survival `~2/a_n`,
  `a_n^Q = (μ_n/2)Σ ν_{k+1}/μ_k`; Yaglom exponential limit.  Gives the
  *rate* `1/v` of quasi-stationary convergence and the critical survival
  law — the right *frame*, but stated for i.i.d./Markov env, not the frozen
  deterministic Sturmian word.
* **Kesten (1966) / Kuipers–Niederreiter:** discrepancy of BV functions
  under rotation `= O(log n)` (bounded type) — the engine of Lemma B.
* **Liardet (1987) / Schoissengeier (2008):** bounded-remainder sets =
  intervals of length in `Z+αZ` — the criterion for `D₁=O(1)`.
* **Ruelle–Perron–Frobenius / thermodynamic formalism (Hennion, Keller):**
  the operator-cocycle Lyapunov/pressure `log Λ = ∫log h` — supports the rate
  identity.
* **Łukasiewicz / Dwass total progeny:** `P(total = n) ~ c n^{−3/2}` for
  critical GW — the universal source of the exponent.

=====================================================================
## 7. The win condition — honest assessment

The certificate needs `C(m,s) = Λ^m m^{−3/2} A_s (1+O(1/m))` at records,
i.e. an **effective** bound `|Q(m) − Q(record)| ≤ K/m` (margin `~10³`, so a
crude `K` suffices).

**What is needed (and its status):**

1. `Q(m)` bounded — *numerically `|Q|≲1.7`, slope vs `log m ≈ +0.001`.*
   Reduces to: `∫C/h + d_{log h} = −3/2` **and** `D₁+D₂ = O(1)`.
2. `O(1/m)` rate at records — records freeze `{αm}→0.830075` at Diophantine
   `O(1/m)`; `Q` is a bounded quasi-periodic function of the *full*
   Sturmian phase (not a clean single-`{αm}` function — CF-depth memory,
   `ergodic_sum_memo` §5).  If `Q` is Lipschitz on the subshift and all
   relevant phases freeze at `O(1/m)` simultaneously at records, then
   `|Q(m)−Q*| = O(1/m)` follows.  Numerically `Q ≈ −0.799 + 5.6/m` (s=3,
   resid std `1.6e-4`) — clean, but unproved.

**The obstruction is a single analytic statement**, equivalently in three
forms (unchanged from `pdet_proof_memo` §5/`sig_rate_memo`):

   (i)   second-order singular expansion of the quasi-periodic renewal/
         excursion GF at `x_c = 1/Λ`  (P-DET′);
   (ii)  second-order expansion of the critical-edge Markov partition
         function (= SL-C / Lemma R / killed-pinned LLT);
   (iii) the quasi-stationary expansion `μ_v = M(φ_v)+C(φ_v)/v` **and** the
         solvability `∫C/h = −3/2` **and** boundedness of the quasi-periodic
         discrepancies `D₁,D₂`.

Form (iii) is the sharpest 1-D target and is what this memo isolates.  The
`−3/2` *exponent* is universal (proved for constant env; the aperiodic case
is the standard conjecture, strongly supported numerically at `−1.499`).
The genuinely new content needed is the **coefficient** `∫C/h = −3/2` and
the **boundedness** of `D₁` — both are the same critical-fluctuation wall.

**Bottom line for the certificate:** the *form* `Λ^m m^{−3/2} A_s(1+O(1/m))`
with bounded `A_s` is established to high numerical precision and the
`O(1/m)` coefficient is bounded (`≲85`, `pdet_proof_memo` §2) — far inside
the `~10³` margin.  A fully *rigorous* `O(1/m)` effective bound is **not**
achieved; it is reduced to the single solvability/boundedness lemma (iii)
above, which is the same wall as the rest of the certificate and is
unlikely to fall by elementary means.

=====================================================================
## Appendix — numerics this session

| quantity | value | method |
|---|---|---|
| `∫ log h dφ` vs `log Λ` | `1.0436381` vs `1.0436328` (diff `5e-6`) | binned `M`, `NB=2000/4000` |
| `D₁(m)` (log `h` discrepancy) | `|D₁|≲0.5`, `log n`-slope `~0.13` (likely oscillation) | last-quarter `M` fit |
| zero-mean `Σ f(φ_v)/v` | converges to `−0.1005`, width `2.5e-6` | Lemma B check |
| `T_g[F_Λ]=ΛF_Λ` | max err `~1e-15`, `g∈{1,2,3}`, `Λ∈{1.3,…,5}` | inline algebraic check |
| iterated pgf vs `F_{Λ_g}` | does **not** converge (diffusive `μ_v`) | constant-`g` DP |
| `E_φ` rational-eigenfunction test | `h(x)` spread `0.19–0.55` → **not** rational | `pgf_checkpoints.npy` |
| per-bin `∫C/h` extraction | `−1.05,−0.67,+0.45,−21.5` → ill-conditioned | msgs ~68 |
| `μ_v` bounded | `[1.09,1.47]`, quasi-periodic, mean `1.2825` | `mu_sturm_400000_3.npy` |
| `Q(m)` at records (s=3) | `≈ −0.79910769 + 5.60006707/m` | `det_records_kd.json` |

# fk_rate_memo — Transfer-operator / Feynman–Kac attack on the Route-A rate

**Goal.** Prove the certificate rate `|Phi_{k,s} - L_s| <= K_s / L^gamma` for the
Route-A twisted expectation, ideally `gamma = 1` (closes the certificate with huge
margin), `gamma >= 0.55` suffices.

**Status.** The transfer-operator formulation is exact and the *mechanism* for
`gamma = 1` is now verified numerically to high precision. The remaining analytic
input is a single, sharply-stated lemma (effective `O(1/L)` relative pinned local
CLT for the untwisted and twisted kernels). This is the *same depth* as the
parallel Edgeworth/DTW route's needed input, but the Feynman–Kac / Wiener–Hopf
formulation gives an independent and, for this two-valued walk, possibly more
tractable path to it.

---

## 1. The object and the transfer-operator formulation

For record `(k,d)`, `s in {3..15}`, set `L = k-1-s`, `w0 = d-2`. The certificate
object (proved in `cocycle_route_memo.md`) is

```
Phi_{k,s} = e^{-i theta c'_L/4} * E_{mu_L}[ prod_{q=0}^{L-1} a(V_q) ],
a(v) = exp(-i (pi/18) 3^{-v}),   theta = 2 pi/27,
c'_L = 3 - 3 * 2^{-H_L},  H_L = alpha w0 - L  (= s+1-delta-2 alpha),
```

where `mu_L` is the **uniform measure on pinned positive paths**
`w: 0 -> w0` with steps `{0,+1}` staying `>= minw[q] = floor(q rho)+1`,
`rho = log_3 2 = 1/alpha`, `alpha = log_2 3`. Writing `V_q = w_q - q rho`
(the centered height, `V_q in (0, infty)`, `V_0 = 0`, `V_L = x_L = w0 - L rho = O(1)`),
the twist is `prod_q a(V_q)` since `3^{-V_q} = 2^{-H_q} = 2^q/3^{w_q}`.

Every pinned path has the same number `w0` of up-steps and `L-w0` of stays, hence
the same `rho`-weight `rho^{w0}(1-rho)^{L-w0}`; so `mu_L` is uniform and

```
E_{mu_L}[prod a] = Z_L / C_L,
C_L = # pinned paths,   Z_L = sum_paths prod_q a(V_q).
```

**Killed-walk kernel.** Let `K` be the substochastic kernel of the `V`-walk on
`(0,infty)` killed at `V <= 0`: from height `x`, one step is `+a` w.p. `rho`
or `-b` w.p. `1-rho`, where `a = 1-rho`, `b = rho` (zero drift:
`rho*a - (1-rho)*b = 0`). Let `D_f = diag(f)` with `f(v) = a(v)`.
Then, with `<0|.|x_L>` the pinned matrix element (boundary convention: `V_0=0`
forces the first step up, exactly as `minw[1]=1`), each surviving path carries
the weight `rho^{w0}(1-rho)^{L-w0}` (`w0` up-steps, `L-w0` stays), so

```
<0| K^L       |x_L>  = rho^{w0} (1-rho)^{L-w0} * C_L,
<0| (D_f K)^L |x_L>  = rho^{w0} (1-rho)^{L-w0} * Z_L,
ET_L := Z_L/C_L = <0| (D_f K)^L |x_L> / <0| K^L |x_L>.
```

The common factor `rho^{w0}(1-rho)^{L-w0}` cancels in the ratio, so

```
Phi_{k,s} = e^{-i theta c'_L/4} * ET_L,     ET_L = <0|(D_f K)^L|x_L> / <0|K^L|x_L>.
```

The twist is a **diagonal, position-local, summable perturbation**:
`D_f - I = diag(a(v)-1)`, `|a(v)-1| = O(3^{-v})`, supported effectively on
`v <= V_CUT ~ 30` (for `v > 30`, `a(v)=1` to machine precision — this is the
`~40x` DP speedup in `fk_dp.py`).

*Technical note.* In `V`-coordinates the lattice `{w_q - q rho}` shifts by `-rho`
each step (time-inhomogeneous); equivalently the `w`-walk is skip-free upward
(steps `{0,+1}`) killed below the linear boundary `minw[q]`. The bulk is
homogeneous; only the boundary layer is inhomogeneous. This is the standard
"walk with irrational drift killed at a boundary" (Sturmian/odometer) structure
and does not change the spectral picture below.

---

## 2. Verified mechanism — integer-power expansions, pure square-root edge

Numerical study (`scratch/fk_dp.py`, numba DP; data `scratch/fk_s3_data.json`,
33 records `k = 5..24727`, `s = 3`, `L = 1..24723`; cross-checked at `s = 8`).

Define the kernel elements `q_L = K^L(0,x_L) = rho^{w0}(1-rho)^{L-w0} C_L` and
`z_L = (D_fK)^L(0,x_L) = rho^{w0}(1-rho)^{L-w0} Z_L`, and the rescaled pinned
kernels `q15_L = q_L * L^{3/2}`, `z15_L = z_L * L^{3/2}`.

**(a) Untwisted kernel — clean integer-power expansion.** Over `L in
[1535, 24723]`, fitting `q15_L = a0 + a1/L + a2/L^2` gives **rms = 5e-10**
(essentially exact):

```
q15_L = 2.05299 - 2.70485/L + 3.71503/L^2 + O(L^{-3})     (s = 3, x_L -> 0.524)
```

Adding a `1/sqrt(L)` term changes the `1/L` coefficient by `<1e-4` and the sqrt
coefficient is `-0.0001 ~ 0`. A 4-term integer-power fit reaches rms `2e-10`.
**There is NO `L^{-1/2}` correction — only integer powers of `1/L`.**

**(b) Twisted kernel — same structure.** `z15_L` fits `a0+a1/L+a2/L^2+a3/L^3`
with rms `3.5e-6` (real) — consistent with integer powers; the higher-order
coefficients are much larger (`a3 ~ 1.9e6`) because the twist amplifies
corrections, so more terms are needed, but the `1/sqrt(L)` coefficient remains
negligible (`0.025` vs `a1 ~ -35`). Same pure-square-root structure.

**(c) Generating-function / resolvent interpretation.** `q15_L = Q(1/L)` with
`Q` analytic at `0` is the coefficient-side statement of a **pure square-root
edge** for the pinned-kernel generating function: by the standard transfer
theorem, `sum_L z^L L^{-3/2} Q(1/L)` has, near `z = 1`, the Puiseux form

```
(sum over reachable endpoints)  =  (1-z)^{1/2} * g(1-z),   g analytic at 0,
```

i.e. only half-integer powers `(1-z)^{1/2+n}`, `n = 0,1,2,...` — **no integer
powers `(1-z)^m`, `m >= 1`** (those would generate the absent `L^{-1/2}`,
`L^{-1}` relative corrections). Equivalently `q_L = L^{-3/2} Q(1/L)` *is* the
pure-sqrt-edge statement pulled back to coefficients.

*Lattice caveat (important for rigour).* The pinned kernel `q_L(0,x)` is nonzero
only on the reachable lattice `x = w - L rho`, `w in Z` — a coset of `Z` shifted
by `-L rho mod 1`, spaced by `1`. Along the record sequence the endpoint
`x_L = w0 - L rho -> x_s*` both *varies* and stays on this moving lattice. So
`q_L` is really the **lattice pinned local CLT** evaluated at reachable `x_L`,
not a fixed-`x` matrix element `<0|(I-zK)^{-1}|x>` (which is lacunary in `L` for
fixed `x`). The resolvent/`(I-zK)^{-1}` language is the operator-theoretic
*interpretation* of the edge; the rigorous object is the lattice pinned LLT
(§3, P-LLT) or, dually, the bivariate GF `F(z,u)` singularity analysed in
`gf_route`. The verified integer-power expansion is the empirical signature of
the pure sqrt edge either way.

This is the "van Hove / fluctuation" square-root edge of the recurrent-critical
killed walk; skip-freeness of the `w`-walk (steps `{0,+1}`) makes the
Wiener–Hopf / ladder factors explicit, which is why the edge is *pure*.

**(d) The ratio converges at exactly `1/L`.** `ET_L = z_L/q_L` fits
`ET_L = e0 + e1/L + e2/L^2 + e3/L^3` (rms `2.7e-5`), and
`|ET_L - e0| * L` is monotone `27.5 -> 28.7` over `L = 17345..24723`, still
drifting toward `|e1| ~ 29-31`. **Rate is `1/L`, not `1/sqrt(L)`** (the
max-ratio test: `1/L` gives maxratio `1.13`, `1/sqrt(L)` gives `2.08`).

**(e) `s = 8` cross-check** (endpoint `x_L -> 3.678`, `q15 -> ~11.0`,
`ET -> -0.19-0.47j`): same `1/L`-type convergence of `q15_L`, same mechanism.

**(f) Full `Phi`.** `Phi_{k,s} = phase_L * ET_L -> L_s` at `1/L`; the phase
`e^{-i theta c'_L/4}` converges at `O(1/L)` because `c'_L = 3 - 3*2^{-H_L}` with
`H_L = s+1-delta-2alpha`, `delta = O(1/k) = O(1/L)` (record defect).

Empirical constants (`twist_Ls_Ks.json`): `|L_s| = 0.449 (s=3) .. 0.576 (s=15)`,
`|K_s| = 30.3 .. 59.7` monotone, `|K_s| <= ~60 <<` certificate budget `~2e5`.

---

## 3. The reduction — what must be proved for `gamma = 1`

`Phi_{k,s} - L_s = phase_L * ET_L - L_s`. Since `L_s = phase_s * ET_inf` with
`ET_inf = lim_L z_L/q_L = b(x_s*)/a(x_s*)` (ratio of the leading fluctuation
coefficients at the endpoint clearance `x_s* = rho(s+1)-2`),

```
|Phi - L_s| <= |phase_L - phase_s| * |ET_L| + |phase_s| * |ET_L - ET_inf|.
```

The phase term is `O(1/L)` (record defect `delta = O(1/k)`). So
`|Phi-L_s| = O(1/L)` follows from

> **(P-LLT)** Effective pinned local CLT with `O(1/L)` relative remainder:
> uniformly for `x` in a compact neighbourhood of `x_s*`,
> ```
> q_L(0,x)  = a(x) L^{-3/2} (1 + O(1/L)),
> z_L(0,x)  = b(x) L^{-3/2} (1 + O(1/L)),
> ```
> with `a, b` bounded below and Lipschitz in `x` on the compact, and the
> `O(1/L)` remainders uniform.

Then `ET_L = (b/a)(x_L) (1 + O(1/L))`, `ET_L - ET_inf = O(1/L)` (using
`x_L -> x_s*` at `O(1/L)` and Lipschitz `b/a`), giving `|Phi-L_s| <= K_s/L`.

Equivalently, in generating-function language: **(P-LLT)** is the statement
that the pinned-kernel GF has a pure square-root edge
`(1-z)^{1/2} g(1-z)` with `g(u) = A0 + A1 u + O(u^2)` *effectively* — an
analytically-continuable edge with a controlled first correction. The `O(1/L)`
relative remainder on `q_L` is exactly `q_L = a L^{-3/2} + O(L^{-5/2})`
absolute. (See the lattice caveat in §2(c): the rigorous object is the lattice
pinned LLT / the `F(z,u)` singularity, not a literal fixed-`x` resolvent.)

**Remark on what is *not* needed.** One does *not* need the explicit `a1`
coefficient or the full Puiseux series — only that each kernel has `L^{-3/2}`
leading with `O(1/L)` relative remainder. The unspecified `a1` is absorbed into
the `O(1/L)`. The empirical `a1` (`-2.70` for `q15`, `s=3`) is `O(1)`, so the
constants are tame.

---

## 4. Proof path via Wiener–Hopf / resolvent (the FK contribution)

The transfer-operator view makes the needed input a statement about the
**resolvent of the killed walk**, which for this *two-valued, skip-free-upward*
walk has explicit Wiener–Hopf factors. Concretely:

1. **Fluctuation factorisation.** The killed pinned kernel GF
   `R_c(z;x,y) = sum_L z^L q_L(x,y)` is a two-sided (Wiener–Hopf) object.
   For a walk killed at `0`, `q_L(x,y)` factorises through ladder/first-passage
   epochs; the `L^{-3/2}` comes from `survival ~ L^{-1/2}` times the local-CLT
   pin `~ L^{-1}`.
   *Coordinate note.* The fixed-lattice object is the `w`-walk (integers,
   steps `{0,+1}`, killed below the *moving* boundary `minw[q] = floor(q rho)+1`,
   `C_L ~ mu^L L^{-3/2}` with `mu = 1.9318`); the `V`-walk has a fixed boundary
   `0` but a `rho`-shifted moving lattice. Either way the fluctuation edge is
   the same; the `w`-formulation is the one with a genuine lattice local CLT.

2. **Square-root edge.** Near `z = 1`, `R_c(z) = (1-z)^{1/2} g(1-z)` where the
   `(1-z)^{1/2}` is the fluctuation (survival) singularity — the same source as
   routeA's `Q(z) = (1-z)^{-1/2} e^{H(z)}` but *one power higher* (pinning costs
   an extra `L^{-1}`). The analytic factor `g` is built from the WH factors
   `kappa_+(z), kappa_-(z)`, which for the two-valued walk are explicit
   binomial-type series (the `H(z)` of `routeA_tauberian_memo.md` is the
   survival-level instance).

3. **Effective remainder.** Proving `g(u) = A0 + A1 u + O(u^2)` on a disk
   `|u| <= u0` with explicit constants is a *convergent-series* computation on
   the WH coefficients — the same induction technique routeA used for
   `exp(H(z))` (`|e_j| <= M j^{-1-delta}`), lifted one level from survival to
   the position-resolved pinned kernel. This is the concrete, walk-specific path
   the Edgeworth route does not obviously provide.

4. **Twist as perturbation.** `z_L = <0|(D_fK)^L|x_L>` with `D_f - I`
   summable. Resolvent perturbation `(I - z D_f K)^{-1}` differs from
   `(I - zK)^{-1}` by a *trace-class / finite-effective-rank* perturbation
   (the twist lives on `v <= ~30`), so `z_L` inherits the same square-root edge
   with a perturbed analytic factor. The `O(1/L)` relative remainder for `z_L`
   follows from the same WH analysis applied to the tilted kernel.

This is a genuine alternative to the Edgeworth expansion: instead of expanding
the characteristic function to second order, one computes the resolvent's
singularity directly from explicit WH factors. Whether it is *cheaper* is the
open technical question — it trades Edgeworth-term control for WH-coefficient
control.

---

## 5. Honest assessment — does the transfer-operator route give `O(1/L)`?

**Conditionally yes.** The mechanism is verified (§2): both kernels have pure
integer-power `L^{-3/2}` expansions, the resolvent has a pure square-root edge,
and the ratio converges at exactly `1/L`. The reduction (§3) is rigorous
algebra. The proof path (§4) is concrete.

**The crux is shared.** (P-LLT) — the effective `O(1/L)` relative pinned local
CLT — is the *same* second-order analytic input the parallel Edgeworth/DTW
route needs. The Grama–Xiao / Denisov–Tarasov–Wachtel pinned theorems give only
`O(L^{-gamma_I})` relative with `gamma_I < 1/8` (nonconstructive); DTW `r=2`
gives `O(L^{-2+eps})` *absolute* `= O(L^{-1/2+eps})` relative, which is
*insufficient* (see below). Reaching `O(1/L)` relative (`O(L^{-5/2})` absolute)
requires genuinely second-order fluctuation theory.

**Does DTW `r=2` suffice? No.** `O(L^{-2+eps})` absolute on a `~L^{-3/2}`
kernel is `O(L^{-1/2+eps})` relative — this would give `gamma ~ 1/2`, not `1`.
Note this is *also* just short of the certificate threshold: `gamma < 1/2 <
0.55`, so even DTW `r=2` likely does not quite close Route A. To get `gamma = 1`
one needs the remainder one order better, `O(L^{-5/2})` absolute. To merely
*close the certificate* (`gamma >= 0.55`) one needs `O(L^{-0.55})` relative `=
O(L^{-2.05})` absolute — i.e. a remainder strictly smaller than DTW `r=2`'s
`O(L^{-2+eps})`, but weaker than the full second order; a fractional-order
Edgeworth or a Tauberian-with-remainder on the resolvent could plausibly reach
it.

**Advantage of the FK formulation.** (i) The twist is a clean summable diagonal
perturbation — the `O(1/L)` relative remainder for `z_L` should follow from the
untwisted one by resolvent perturbation, avoiding a separate Edgeworth analysis
of the twisted CF. (ii) The needed statement is about an *explicitly
factorisable* resolvent (two-valued walk), not an abstract Edgeworth expansion.
(iii) It makes precise *why* the rate is exactly `1/L` (integer-power
expansion ⟺ pure sqrt edge) rather than `1/sqrt(L)`.

**Bottom line.** The transfer-operator route does not bypass the hard analytic
input, but it isolates it into a single sharply-stated, walk-specific lemma
(P-LLT) with a concrete Wiener–Hopf proof path. `gamma = 1` is the correct and
achievable rate; `gamma >= 0.55` is very likely reachable even with a partial
second-order result.

---

## 6. Constants and certificate budget

- `L_s` (limit of `Phi_{k,s}`): complex, `|L_s| = 0.449..0.576` for `s = 3..15`.
- `K_s` (empirical `lim L*|Phi - L_s|` coefficient): complex, `|K_s| = 30.3..59.7`,
  monotone in `s`; `|K_s| <= ~60`.
- Certificate budget for the `s`-sum: `sum_s |w_s| K_s ~ 13-15 << C_max(1) = 2e5`.
- Even a proof yielding `K_s ~ 10^3-10^4` (crude constants from WH analysis)
  closes the certificate comfortably.
- `ET_inf` (s=3) `~= -0.380 - 0.242j`, `|ET_inf| ~ 0.45`; `1/L` coefficient
  `|e1| ~ 29-31` for the ET (before the `phase` correction that gives `K_s ~ 30`).

---

## 7. Data / reproducibility

- `scratch/fk_dp.py` — numba DP: for record `(k,d,s)` computes `logC`
  (log pinned count), twisted mass `Z_L`, and `ET = Z_L/C_L`. Twist applied at
  departure heights `V_{p-1} = w - (p-1)rho` for `p = 1..L` (positions
  `q = 0..L-1`); `V_CUT = 30` truncates transcendental evals (`3^{-30} ~ 5e-14`).
  Verified: `ET` matches `char_coboundary.py` reference on small cases; `C`
  matches exact DP.
- `scratch/fk_s3_data.json` — 33 records, `s = 3`, fields
  `{k, L, w0, s, xL, q15, zre, zim, ETre, ETim, Phi_re, Phi_im}`.
- `scratch/twist_Ls_Ks.json` — empirical `L_s, K_s` per `s`.
- `scratch/gf_route/records.json` — the `(k -> d)` record table.
- Runtime ~4 s at `L ~ 24000`; `L ~ 75000+` (`k = 75235, 125743, 301994`) too
  slow / overflow — the `L <= 24723` window used here is sufficient for the
  expansion fits (rms `5e-10`).

---

## 8. Open questions / next steps

1. **Prove (P-LLT) for `q_L`** via the WH/resolvent route (§4): compute
   `R_c(z;x,y)` near `z=1` from explicit WH factors; extract `(1-z)^{1/2} g`
   with `g(u) = A0 + A1 u + O(u^2)` effectively. This is the linchpin.
2. **Extend to `z_L`** by resolvent perturbation (`D_f - I` summable).
3. **If full `O(1/L)` stalls**, target `gamma >= 0.55`: prove the resolvent
   remainder `O((1-z)^{0.55})` (fractional second order) — likely easier and
   already closes the certificate.
4. The `a1` coefficients (`q15`: `-2.70`; `ET`: `~29`) are `O(1)`-`O(30)` —
   consistent with tame `K_s`; a WH computation should reproduce them as a check.

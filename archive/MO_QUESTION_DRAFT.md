# MathOverflow question draft — for review before posting
## (intended tags: analytic-combinatorics, generating-functions, lattice-paths, asymptotics, random-walks)

---

**Title: Integer-power corrections in the ratio of additively-deformed pinned lattice walks — known phenomenon or computable?**

Consider lattice paths on $\mathbb{Z}^2_{\geq 0}$ with step set $\{(0,1),(1,1)\}$ — a step increments position $s$, and optionally weight $w$ — confined to the rational-slope half-plane
$$19w - 12s > 0,$$
starting at $(w,s)=(0,0)$ (with the first step forced to be a weight-increment, so the constraint is satisfiable). This is a mean-zero half-plane meander in coordinates $H = 19w - 12s \in \mathbb{Z}$: the height steps are $+7$ (weight-increment) and $-12$ (weight-stay), killed at $H \le 0$, with drift exactly zero at the critical density.

**The additive deformation.** Weight each weight-increment step taken at height $H$ by the phase factor
$$\omega(H) = \exp\!\big(-2\pi i\, f\, 2^{-H/12}\big), \qquad f = \tfrac{1}{27},$$
and define the *deformed pinned count* $N^{\mathrm{def}}_t$ as the sum of these path weights over all walks of length $n = 4+19t$ ending at height exactly $H = 9$ (so the endpoint weight is the minimal allowed at that length, $19w - 12n \in \{1,\dots,12\}$ boundary band), and the ordinary pinned count $N_t$ ($f=0$). Since $\omega(H) \to 1$ geometrically fast in $H$, the deformation is concentrated in a bounded-height boundary layer — it differs from the identity only for heights up to a few hundred.

**Measured phenomenon.** By exact dynamic programming in compensated arithmetic (noise floor $\sim 10^{-31}$ per step) to lengths $n \approx 45000$:

1. $N_t$ has the classical shape $\sim C\mu^t t^{-3/2}$ with $\mu = 2^{19 H_2(12/19)}$ (mean-zero entropy channel), growth rate matching to $0.04\%$ and the $t^{-3/2}$ correction to $0.01\%$ — as expected for pinned meanders;
2. the **ratio** $\Phi_t = N^{\mathrm{def}}_t / N_t$ — a conditional Fourier characteristic of the additive functional — converges with a **two-term correction expansion in integer powers**,
$$\Phi_t \;=\; \Phi_\infty + \frac{c_1}{n} + \frac{c_2}{n^2} + O(n^{-3}),$$
fitting at residual $\sim 10^{-12}$ over the tail half of the range, with coefficients stable in all digits across fitting windows:
$$\Phi_\infty = -0.401684 - 0.228465\,i, \qquad c_1 = -18.891 - 26.085\,i, \qquad c_2 \approx +569 - 1619\,i ;$$
3. consequently increments $\Phi_{t+1}-\Phi_t$ contract exactly as power $2$ in length — measured exponent flat at $2.00$ across the entire range — and the same structure (same exponent, converging coefficients) persists at the steeper slopes $84/53$ and $1054/665$ approximating $\log_2 3$.

**Why this looks structural, not accidental.** The counting asymptotics of both numerator and denominator are of half-integer algebraic type ($t^{-3/2}$ expansions). Yet the ratio exhibits *integer* powers — the square-root singular expansion cancels exactly in the ratio. Moreover the deformation is a height-dependent diagonal perturbation of the transfer operator, geometrically concentrated at the boundary.

**Questions.**

1. Is the meromorphic (integer-power) correction structure of such ratios a *known* phenomenon in the kernel-method / lattice-walk literature? Pointers appreciated even for simpler step sets.
2. Does the singular perturbation theory of the kernel method cover height-dependent step weights $\omega(H)$ of this bounded-boundary-layer form? The closest classical framework I know is bivariate additive-parameter analysis (Flajolet–Sedgewick IX), but those weights are uniform per step, not height-dependent.
3. Ideally: can the coefficients $c_1, c_2$ be computed *exactly* at slope $19/12$ — they are algebraic-looking constants of a finite exact problem — as a validation of the method? Measured values above.

Motivation, for context only: this ratio is a Fourier characteristic of the additive memory functional of positive Collatz coefficient words; the exponent-$2$ contraction of its increments is the missing regularity input of a conditional computer-assisted certificate for Terras's coefficient stopping time conjecture. The question above is self-contained.

---

## NOTES FOR US (not part of the post)

- The 19/12 constraint is exact integer arithmetic; the counts are exactly
  enumerable — a specialist can check every number here in an afternoon.
- If asked for code/data: data/cst-ratexact-19-12-dd.csv + dd_rat_scan.py
  reproduce everything (DD reference implementation).
- Anticipated objection: "why not just standard bivariate GF in (length,
  height)?" — answer: the deformation couples height and step-type jointly,
  so the kernel acquires position-dependent weights; the question is exactly
  whether that extension is covered.
- Do NOT mention the CF transfer in the post — it is speculative and would
  muddy an answerable question. One bridge at a time.

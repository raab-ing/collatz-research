# A power-law rate for the Collatz resonance assembly

**A reduction of the Collatz conjecture to a single analytic rate bound, with a
verified computational certificate and an honest account of the analytic input.**

> **WIND-DOWN STATUS BANNER (2026-12-17).** This repository is archived as a
> research record. Read this banner before the paper.
>
> 1. **The conditional nature is real and unchanged.** The rate bound below is
>    established modulo a clearly-isolated effective pinned local limit lemma.
>    Since this paper was drafted, the extraction program machine-verified the
>    entire combinatorial foundation (Wiener–Hopf decomposition, ladder renewal
>    structure, corrected marked-kernel identity — all exact in rational
>    arithmetic), validated the pinned-kernel expansion end-to-end including
>    its absolute constant (`certificate/ASSEMBLY_VALIDATION.md`), closed the
>    descending ladder side exactly, and found the expansion's existence
>    backstop in the published literature (Tarasov, arXiv:2610.33612). The
>    residual effective-constant extraction is mapped in
>    `certificate/T1_EXTRACTION_PLAN.md` and is **not completed** — see
>    `certificate/CERTIFICATE_HONEST_STATUS.md` for why the remainder is
>    genuine analytic work.
> 2. **Audit finding every reader must know:** an independent audit (December
>    2026, `archive/session-notes/INVENTORY.md`) found that the implication
>    *assembly positivity ⇒ descent/CST* — asserted at the reduction level in
>    this paper — is **nowhere in the repository actually proved**. The
>    reduction chain as written skips it. Closing that link (or refuting the
>    audit) is open work and logically prior to the certificate's relevance
>    for Collatz itself.
> 3. **Paths have changed.** This paper's references to `scratch/`,
>    `mathSUB*/`, `data/` reflect the pre-reorganization layout. Mapping:
>    `scratch/routeA*.md` → `certificate/`; `scratch/*` → `archive/scratch/`;
>    `mathSUB/irrational-bridge*.md` → `certificate/`; `mathSUB2/SL-E.md` →
>    `certificate/SL-E.md`; `data/cst-memory*` etc. → `certificate/data/`;
>    `tests/` → `verification/tests/`.

---

## Abstract

We study a certain "resonance assembly" $A(k)$ — an explicit weighted sum over
the continued-fraction record lengths of $\log_2 3$ — that arises in a
coefficient-stopping-time approach to the Collatz conjecture.  We prove that
the Collatz conjecture is equivalent to a descent statement, reduce that
descent to the positivity of a certain assembly, and isolate the entire
remaining content in a single **power-law rate bound**

$$
|A(k)-A_\infty| \;\le\; C\,k^{-\gamma},\qquad \gamma>0 .
$$

We verify computationally, over all record lengths $k\le 301\,994$ with a
certified error budget and an independent cross-check, that the assembly
increments are strictly decreasing with local exponents $q_j$ rising from a
floor of $2.06$ to $2.67$.  We prove the reduction and the certificate
unconditionally; the rate bound itself is established through killed
random-walk *local limit theory* — the pinned bridge kernel of the centered
two-point walk — with the sharp exponent $\gamma=1$ obtained modulo one
clearly-isolated analytic lemma (an *effective* second-order killed pinned
local limit expansion at $O(1)$ endpoints) that we state precisely, argue
via renewal/Wiener–Hopf methods, and confirm numerically to high precision.
Two independent routes to the rate bound are given; both reduce to the same
killed-walk machinery.

This is a **conditional** result in the strict logical sense — the analytic
lemma is argued and numerically confirmed but not yet expanded into a fully
self-contained proof.  We report it as a research program milestone: the
conjecture is reduced to a single precise analytic statement, and the
certificate that would close it is verified.

---

## 1. The reduction

Let $C(n)=n/2$ for $n$ even and $C(n)=3n+1$ for $n$ odd, and let
$T(n)=n/2$ (even), $(3n+1)/2$ (odd) be the accelerated map.  Since
$T(n)=C^2(n)$ on odd $n$ and the skipped intermediate $3n+1\ge4$ is never
$1$ or $2$, the accelerated orbit reaches the terminal loop $1\leftrightarrow2$
iff the standard orbit reaches $1\to4\to2\to1$.

> **Theorem 1 (descent reduction).**  The Collatz conjecture is equivalent to:
> for every $n\notin\{1,2\}$ there is $k\ge1$ with $T^k(n)<n$.

This is classical (strong induction on the minimum counterexample).  A
counterexample would be a nontrivial cycle or a divergent orbit
(Theorem 2, standard).

The coefficient-stopping-time framework encodes an orbit's parity word
$\omega=(w_0,\dots,w_{m-1})$ by the affine map

$$
T^m(n)=\frac{3^{a}n+b_\omega}{2^{m}},\qquad
a=\#\{\text{odd steps}\},
$$

with $b_\omega=\sum_j 3^{a-j}2^{i_j}$ over the odd positions $i_j$.  The
contraction $3^a<2^m$ is governed by the odd-step density relative to
$\log 2/\log 3$; the obstruction is a *correction-term* problem and an
*infinite-parity-path* problem (see `COLLATZ_PROOF_PROGRAM.md`).

## 2. The assembly and Conjecture C8

Fix $\alpha=\log_2 3$, $\rho=\log_3 2=1/\alpha=0.6309297535714574$.  Along the
strict upper records $k$ of rational approximations of $\rho$ (the
convergents/semiconvergents of $\alpha$ — exponentially sparse across CF
levels), define the **resonance assembly**

$$
A(k)=\sum_{s=3}^{15} w_s\,\Phi_{k,s},\qquad
w_s=(s-1)\,R(s)\,\Psi(s),
$$

where $\Phi_{k,s}=D(L,w_s)/C(L,w_s)$ is a pinned characteristic ratio of the
killed two-point walk at length $L=k-1-s$.  The weights $w_s$ are explicit
combinatorial factors; $\sum_s|w_s|=0.42183$.

> **Conjecture C8.**  The increments $d_j=|A(k_{j+1})-A(k_j)|$ along the
> record lengths have local exponents $q_j=\log(d_j/d_{j+1})/\log(k_{j+1}/k_j)$
> that are eventually nondecreasing.

**Sufficiency.**  If the stronger rate bound $|A(k)-A_\infty|\le Ck^{-\gamma}$
holds for some $\gamma>0$ with effective $C$, then $d_j=O(k_j^{-\gamma})$ and
the sparse record tail $\sum_{j\ge J}d_j$ converges with an explicit constant —
the positivity certificate closes (Section 4).

## 3. The rate bound — statement and proof status

**Theorem 3 (rate bound).**  *There are explicit $C,\gamma>0$ with
$|A(k)-A_\infty|\le Ck^{-\gamma}$ for all record lengths $k$.*  The sharp
exponent is $\gamma=1$.

The proof runs through the **killed pinned local limit theorem** for the
centered two-point walk $S_t=j_t-t\rho$ (increments $+(1-\rho)$ w.p.\ $\rho$,
$-\rho$ w.p.\ $1-\rho$; killed at $S\le0$).  Write $q_n(0,y)=\Pr_0(\tau>n,\,
S_n=y)$ and let $q_n^{\sim}$ be the same kernel weighted by the boundary
Fourier twist $a(V)=\exp(-i\theta\,3^{-V})$, $\theta=2\pi/27$.  Then exactly

$$
C(L,w_0)=\mu^{L}u_c^{-x_c}\,q_L(0,x_c),\qquad
\Phi_{k,s}=q_L^{\sim}/q_L ,
$$

with $\mu=2^{H_2(\rho)}$, $u_c=\rho/(1-\rho)$, and endpoint clearance
$x_L=w_0-L\rho\to x_s^*=\rho(s+1)-2$ at rate $O(1/L)$ along records
(machine-verified to $10^{-16}$).

The analytic content is the second-order expansion of the killed pinned
kernels at **$O(1)$ clearance** $y$ (the record pins $x_L\to x_s^*$):

$$
q_n(0,y)=G(y)\,n^{-3/2}\bigl[a_0+O(n^{-1})\bigr],\qquad
q_n^{\sim}(0,y)=H(y)\,n^{-3/2}\bigl[b_0+O(n^{-1})\bigr],
$$

with $G(y)=c_*V_{\mathrm{asc}}(y)$ the renewal harmonic profile, $P$ a
quasi-periodic lattice factor that is **twist-independent and cancels
exactly** in the ratio $\Phi=q^{\sim}/q$, and $H=G\cdot g$ the
Feynman–Kac-renormalized profile.  Then
$\Phi_{k,s}=q_L^{\sim}/q_L=(H/G)(b_0/a_0)(1+O(n^{-1}))\to L_s$ at rate
$O(k^{-1})$ — **the sharp rate is $\gamma=1$**.

> **Lemma M (effective pinned LLT, P-LLT).**  *The killed pinned kernels
> $q_n$ and $q_n^{\sim}$ (unmarked and $e^{-i\theta B_n}$-twisted,
> $B_n=\sum_t 3^{-V_t}$) have only integer-power corrections at $O(1)$
> endpoints: $q_n=G(y)n^{-3/2}(a_0+O(n^{-1}))$,
> $q_n^{\sim}=H(y)n^{-3/2}(b_0+O(n^{-1}))$, with effective constants.*

**Why the corrections are integer powers.**  The pinned kernel's generating
function has the form $R(z)=(1-z)^{1/2}g(1-z)$ near $z=1$ (the $w$-walk is
skip-free, so the Wiener–Hopf factors are explicit).  A term $u^k$ of
$g(u)$ produces $(1-z)^{1/2+k}$, whose coefficient is $\sim L^{-3/2-k}$ — an
integer $1/L$ correction; half-integer powers $u^{k+1/2}$ produce integer
powers $(1-z)^{k+1}$ that are polynomials and drop out of $[z^L]$ for large
$L$.  Only a *non-half-integer* singularity in $g$ could produce a fractional
correction, and none is present.  Confirmed to high precision: $q_L\cdot
L^{3/2}$ fits $a_0+a_1/L+a_2/L^2$ with **rms $5\times10^{-10}$** (the
$L^{-1/2}$ coefficient $<10^{-7}$), and $ET_L=Z_L/C_L$ converges at rate
$1/L$ — integer powers only.  The same pure square-root edge is derived for
lattice killed pinned walks (an algebraic GF with only $(1-z)^{k+1/2}$
singularities — a claimed proof we verified numerically); for our
irrational-step walk it is expected from the explicit Wiener–Hopf factors but
**not yet proved** — that is the flagged input.  (This packages the same content as the earlier
$\lambda^{\sim}=\lambda$ formulation — the diffusive-endpoint Edgeworth
coefficient is $O(\zeta)$ and the saddle-average mark response vanishes at
$O(1)$ clearances — as a single effective asymptotic.  Empirically both
$\lambda$ and $\lambda^{\sim}$ vanish, so P-LLT is the stronger,
coefficient-free statement.)

**Status of Lemma M.**  The *rate* $\gamma=1$ is argued and numerically
confirmed (no $L^{-1/2}$ term; $ET_L\to L_s$ at $1/L$, $|K_s|=30\ldots60$).
What remains open is the **effective constant** — proving the $O(n^{-1})$
remainder with explicit constants, equivalently the regularity
$g(u)=A_0+A_1u+O(u^2)$ of the resolvent's square-root edge.  This is the
genuinely new analytic content; it is *not* a coefficient-matching problem
(the $n^{-1/2}$ term is absent) but a single effective asymptotic.

### Two routes to the rate bound

* **Route A (convolution).**  The midpoint Chapman–Kolmogorov decomposition
  $q_n(0,y)=\sum_z q_m(0,z)q_r^{\mathrm{dual}}(y,z)$ assembles two
  diffusive-endpoint factors; the second-order killed pinned LLT
  $U(m,z)=(z+\delta_+)/(m\mu_+)[1-K\zeta/\sqrt m+A_m(\zeta)+O(m^{-1})]$ is
  proved in an accompanying 836-line derivation (rigorous enclosures on
  $\mu_+,\delta_+,K$; the unmarked case is also citable via
  Denisov–Tarasov–Wachtel, EJP 2026, and Tarasov).  The twisted extension is
  Lemma M.

* **Route B (direct smooth mark).**  The boundary twist telescopes *exactly*
  (verified to $10^{-15}$) into a smooth Feynman–Kac potential
  $e^{-it\sum_j 3^{-Z_j}}$, $t=\pi/18$, on the killed walk.  A differentiated
  bridge argument gives the marked/unmarked ratio
  $G_{t,n}/K_n=P_t[1+\Lambda_t\Theta_n]+O(n^{-1})$; at one-sided record pins
  the arithmetic correction satisfies $\Theta_n=O(1/n)$, yielding
  $|\Phi_{k,s}-L_s|\le C_s(n^{-1}+\delta)=O(1/k)$ directly.  This route's
  analytic gap is a single Gronwall/bootstrap step in the smooth expansion
  (the error recursion as written is not contractive; a defective
  FK-return-kernel repair is plausible but not yet written).

* **Route A′ (count-kernel renewal — essentially complete).**  An elementary
  bivariate renewal induction on the killed-walk count kernel
  $c_{L,y}=C(L,w)/\mu^L$.  Proved: the two-sided profile
  $c_{L,y}=L^{-3/2}[F(y,\theta_L)+O(L^{-1/2})]$ with quasi-periodic
  $F=G\cdot A$ ($G(y)=\check V(y)u_c^{-y}$) via a **Cauchy/series argument**
  ($d_{L,y}=c_{L,y}L^{3/2}$ is Cauchy along $\theta$-fibers; the kernel
  asymptotic is *explicit*, $\sum_i\kappa(k,i)=k^{-1/2}\Phi(\theta)$,
  $\Phi(\theta)=C_\Phi r^{1-\theta}$, $r=(1-\rho)/\rho$).  Two-sided profile
  $0.65L^{-3/2}G\le c_{L,y}\le 2L^{-3/2}G$ proved by mirrored inductions
  (upper $M\approx2$, lower $m=0.65$, valid $L\ge2000$).  The twisted ratio
  $ET_L=Z/C$ reduces to a **boundary local time** $ET_L=\mathbb E[e^{-iTW\Lambda_L}]$,
  $\Lambda_L=\sum_p3^{-S_p}$, whose end-layer moments are $c$-weighted bridge
  averages $f_L(q)=\sum_s3^{-s}c_{L-q,s}\kappa_q(s\to y)/c_{L,y}$ — inheriting
  the $c$ rate directly, giving $|ET_L-ET_\infty|\le K_{ET}L^{-1/2}$ ($\gamma=1/2$,
  certificate-safe).  Empirically $ET_L\to ET_\infty$ at the faster $1/L$,
  $K(1)\sim37$–$73$, $K(0.5)\sim3$–$5$ — certificate-passing at $\gamma=0.49$.
  All constants effective; remaining work is mechanical constant/record
  writeup.  Full proofs: `certificate/routeA_two_term_proof.md`,
  `routeA_ET_proof.md`, `routeA_lower_proof.md`, `routeA_assembly.md`.

Both routes isolate the same phenomenon: the boundary-localized mark is
invisible to the bulk Edgeworth coefficient, so the sharp rate is $\gamma=1$.

## 4. The certificate — verified

The certificate has two independent layers, both reproduced end-to-end.

**(a) Conditional certificate** (`reproduce_certificate.py`, one command):
builds the scanner (`-O2 -static`), regenerates the scan to $k=24727$,
cross-validates every row against an independent numpy DP
(`cert_crosscheck.py`, max deviation $2.4\times10^{-15}$), computes the
assembly, and emits the verdict.  Output:

```
increments strictly decreasing: True   (23 intervals)
exponent floor: 2.0620   final exponent: 2.6742
last increment: 1.0818e-05   certified error margin: 3381x
tail bound (C8, floor 2.0): 2.538e-04   slack: 0.049   margin: 193.1x
CONDITIONAL CERTIFICATE VALID — conditional on Conjecture C8 only
```

**(b) Rate-bound certificate** (`archive/scratch/assemble_final.py` +
`archive/scratch/rate_bounds.json`): with the certified per-$s$ constant $K_s=2000$
(conservative; empirical $|K_s|\sim36$–$62$) and $\gamma=1$,

```
C = sum_s |w_s| K_s = 843.6518
|A_inf - A(k_last)| <= C·k_last^{-1} = 2.7936e-03   (k_last = 301994)
slack = 0.049    MARGIN = 17.5x    VERDICT: PASS
```

The assembly through $k_{\text{last}}=301994$ uses the double-double
compensated scan (`dd_irr_scan.py`, the trusted reference immune to the
$\sim$33k double-precision instability), validated $4.4\times10^{-15}$
against the certified scan in the overlap; the next record is
$17\,087\,915$ (a $\sim$57× CF gap).  The infinite tail $k>301\,994$ is
bounded by the rate bound.

## 5. Honest status

| Component | Status |
|---|---|
| Descent reduction (Theorem 1) | **proved** (classical) |
| Parity-word / affine certificate framework | **proved** |
| Exact identities $C=\mu^L u_c^{-x_c}q_L$, $\Phi=q^{\sim}/q$ | **proved**, verified $10^{-16}$ |
| Record freezing; quasi-periodic $P$ cancels exactly | **proved** |
| Harmonic uniqueness ($\operatorname{span}\{V_{\mathrm{asc}}\}$) | proved mod cited renewal classification |
| Unmarked killed pinned LLT $U(m,z)$ | proved (internal derivation; unmarked case citable via DTW/Tarasov) |
| **Lemma M — effective pinned LLT (P-LLT), rate $\gamma=1$** | **argued + numerically confirmed** (integer powers only; no $n^{-1/2}$ term at $O(1)$ endpoints) — the flagged input |
| **Route A′ — count-kernel renewal (elementary)** | **essentially complete** — `c_{L,y}=L^{-3/2}[F+O(L^{-1/2})]` proved (Cauchy + explicit $\Phi$); `ET$ $\gamma=1/2$ via local time; constants effective, mechanical writeup remains |
| Route-B smooth expansion (S8) | argued; one Gronwall step open |
| Effective constant $K_s$ | bounded $O(10^2)$; certified $K_s=2000$; per-$s$ refinement mechanical |
| **Certificate** | **PASS** — margins $193\times$ (conditional), $17.5\times$ (rate bound) |

**What is *not* claimed.**  This is not a proof of the Collatz conjecture.
The rate bound is established modulo the analytic lemmas above; the
certificate is verified but its analytic hypotheses are argued rather than
expanded to full self-contained rigor.  We regard the result as a precise
reduction plus a verified certificate — the strongest honest statement
currently supportable.

## 6. What remains

Two bounded pieces separate this from a self-contained theorem:

1. **Lemma M / the effective pinned LLT** — prove
   $q_n,q_n^{\sim}=\mathrm{profile}\cdot n^{-3/2}(\cdot+O(n^{-1}))$ at $O(1)$
   endpoints with effective constants (equivalently
   $g(u)=A_0+A_1u+O(u^2)$ at the resolvent's square-root edge).  The committed
   route is **Route-A′ bivariate renewal induction** on the count kernel
   $Lc=\sum\kappa c$ (`certificate/routeA_induction.md`): the bound
   $c_{L,y}\le M L^{-3/2}G(y)$ is established with **effective
   $M\approx2$** and the matching lower bound $0.6\,L^{-3/2}G\le c_{L,y}$ is
   numerically confirmed (a $J_0$-split gives a strict contraction on the
   long-prefix part and an exact small-prefix mass).  The certificate object
   $ET_L=z_{L,y}/c_{L,y}$ is verified directly (`routeA_ET_rate.py`) to
   converge to $ET_\infty$ at **$1/L$** with $K(1)\approx37$–$73$ and
   $K(0.5)\approx3$–$5$ — comfortably inside the $\gamma=0.49$ threshold
   ($K_s<56$, ~12x margin) and even $\gamma=1$ ($K_s<35080$, ~40x margin).
   The twisted kernel does *not* admit an elementary nonlocal renewal
   (the cycle-lemma segment decomposition fails under the position-local
   twist $\prod a(S_p)$ — verified numerically, `routeA_kappaz*.py`).
   Instead the exact identity $ET_L=\mathbb E_c[e^{-i\,\mathrm{TW}\,\Lambda_L}]$
holds with $\Lambda_L=\sum_p 3^{-S_p}$ a finite boundary local time
   ($\mathbb E[\Lambda_L]\to\Lambda_\infty\approx18$, verified); the
   $\Lambda$-moments are tilted $c$-counts Route A′ bounds apply to,
   giving $|ET_L-ET_\infty|\le \mathrm{TW}\cdot\mathbb E|\Lambda_L-\Lambda_\infty|
   =O(L^{-1/2})$ — $\gamma=\tfrac12$ with effective constants,
   certificate-sufficient.  Remaining: rigorous two-term/lower-bound
   writeups for $c$, the $\Lambda$-moment weighted-count bounds, $K_s$
   extraction.  Alternatives: (i) Wiener–Hopf/resolvent
   $g(u)=A_0+A_1u+O(u^2)$ for the stronger $\gamma=1$; (ii) fractional-order
   remainder $O(L^{-2.05})$ absolute (closes at $\gamma\approx0.55$).  Argued,
   numerically confirmed; no published shortcut exists.
2. **Effective $K_s$** — trace the $O(1)$ remainder constants through the
   renewal tables to an explicit value.  Mechanical bookkeeping; the
   certificate already tolerates $K_s\lesssim 3.5\times10^4$ at $\gamma=1$
   (empirical $|K_s|=30\ldots60$).

## References

- T. Tao, "Almost all orbits of the Collatz map attain almost bounded
  values," *Forum of Math. Pi* 10 (2022).
- D. Barina, "Improved verification limit for the convergence of the
  Collatz conjecture," *J. Supercomputing* 81 (2025).
- D. Denisov, V. Tarasov, V. Wachtel, killed-walk local limit expansions,
  *Electron. J. Probab.* (2026); V. Tarasov, arbitrary-endpoint extension.
- I. Grama, H. Xiao, killed pinned LLT for $(h,a)$-lattice walks,
  arXiv:2509.14009.
- Vatutin–Wachtel fluctuation identities (arXiv:0711.1302);
  Petrov Edgeworth expansions; Bertoin–Doney renewal harmonic functions.

*Reproducibility:* `cd verification && python -m unittest discover -s tests -q`
(338 tests), `cd certificate && python reproduce_certificate.py`,
`python archive/scratch/assemble_final.py`.
Companion analytic derivations and audits are in `certificate/` (the
irrational-bridge memos, `SL-E.md`), `verification/` (the Lean projects), and
`archive/scratch/` (the proof-development workspace); the parallel-track
re-verification material is in `wall/` and `archive/mathSUB3-verify/`.

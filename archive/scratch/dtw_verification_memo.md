# DTW Thm 3 (arXiv:2401.09929) verification for CF-record two-valued walk
(Agent bb2c1de9 findings — condensed; originally cross-referenced against a local text extract of the Denisov-Tarasov-Wachtel paper arXiv:2401.09929, no longer redistributed here)

## HEADLINE
Thm 3 r=1 gives P(Z_n=y,tau>n)=U_1(y)a_n^{(2)}+O((1+y)^2/n^2), relative
O(n^{-1/2}) -> gamma=0.5. CONFIRMED modulo lattice-offset verification.

## (a) Does Thm 3 r=1 apply? YES, modulo ONE gap.
- r=1 needs E|X|^4<inf: |Y|<=1 bounded -> ALL moments. OK.
- tau_0=inf{S_n<=0} matches our kill. OK.
- "uniformly in x" genuine (Sec 6.2, split at x=sqrt n).
- GAP: increments on coset -d/k+Z (offset), not Z. T_n=kZ_n has span k not 1;
  Z_n on (1/k)Z span 1/k offset 0 BUT rotating Z-coset -nd/k+Z (period k).
  Agent: "almost certainly routine — proof is pointwise, Fourier uses |f| only".
  MUST verify line-by-line. In T-coords endpoint x=ky_s=O(k) makes (1+x)^2/n^2
  ~O(1) useless; in Z-coords endpoint y_s=O(1) good but offset/coset issue.

## (b) U_1 = -sqrt(2/pi)*V(y) (up to 1/sigma factor)
V = renewal function of strict ascending ladder heights chi^+. For two-valued
walk chi^+ has finite support -> V finite recurrence -> V(y)=y/E chi^+ + b +
O(e^{-eps y}), computable via WH roots of r s w^{u+v} - w^v + (1-r)s = 0.
|U_1| bounded below on y in [0.5,8]. sigma=sqrt(r(1-r))~0.48 — TRACK 1/sigma.

## (c) a_n^{(j)} = (-1)^n binom(j-3/2,n) ~ beta_j n^{1/2-j}
- a_n^{(1)} ~ 1/sqrt(pi n);  a_n^{(2)} ~ -1/(2 sqrt(pi)) n^{-3/2}.
- leading: U_1 a^{(2)} ~ V(y)/(sqrt(2) pi) n^{-3/2} (times 1/sigma).

## (d) TWISTED/Feynman-Kac kernel: NOT COVERED.
Thm 3 rests on Spitzer identity (44) n*b_n(x)=... which BREAKS under
position-dependent weight a(V). <0|(D_fK)^L|x> needs NEW work: perturbation of
killed semigroup, or h-transform (only if D_f constant-per-step = genuine
exponential tilt, which position-dep a(V) is NOT). => genuine gap.

## (e) Uniformity over r->rho
- Per fixed (k,d): constants continuous in r, uniform on compact r-interval.
- Over CF family k->infty: use normalized Z-scale (span 1/k, endpoint O(1)).
  |f|^2=1-4r(1-r)sin^2(t/2) spectral gap NONdegenerate in Z-coords.
- CAVEAT: span is k in T-coords -> Edgeworth/concentration constants degenerate
  like 1-O(1/k^2); must work in Z-scale throughout.

## REMAINDER-CONSTANT CHAIN (for effective K_s)
Prop 9 (Edgeworth) <- cumulant ratios + Cramer bound on |f|;
Lemmas 22-24 (R/H GF classes); Lemma 27 |q_j|<=C(1+x)^j (renewal bounds);
Lemmas 28-29 induction; base = [20] Lemma 20 b_n(x)<=C(1+x)n^{-3/2}
(EXTERNAL constant needing own quantification).
All inputs explicit for two-point law -> explicit constant PLAUSIBLE but
labor-intensive. Bottleneck: [20] Lemma 20 + Edgeworth remainder.

## BOTTOM LINE
Untwisted kernel: gamma=0.5 CONFIRMED (form). Twisted kernel: OPEN (perturbation).
Uniformity over refining (1/k)Z lattice + endpoint O(k)-lattice-units: the
quasi-lattice subtlety — needs the companion normal-deviations paper OR direct
verification. Effective constants: extractable in principle, laborious.

# WALL_WHY — where and why the pointwise wall stands (literature-confirmed)

Distilled 2026-12-19. The wall is: **no positive integer realizes an infinite
cone word**, equivalently `min_r(N) -> infinity`, equivalently every positive
integer coefficient-crosses. This file records the precise reason it is hard,
cross-confirmed by the external literature.

## The closed/open asymmetry (THE reason)

Collatz obstructions split into two kinds with completely different tractability:

* **Cycles (CLOSED orbits).** A cycle obeys an EXACT Diophantine equation
  `2^L - 3^K = small-nonzero-integer`. This is a linear form in logarithms
  `Lambda = (K+L) log 2 - K log 3`, and Baker/Rhin transcendence theory gives
  a strong lower bound `|Lambda| > K^{-13.3}` (Rhin 1987; Laurent-Mignotte-
  Nesterenko 1995). Comparing the upper and lower bounds constrains K, and
  continued-fraction computation of log3/log2 finishes the job. Result: NO
  m-cycles for small/medium m (Steiner 1977 m=1; Simons-de Weger 2005; Hercher
  2023 excludes all m <= 91). Cycles are EXCLUDABLE.

* **Divergent orbits (OPEN orbits).** A divergent orbit never closes, so it
  produces NO exact equation. The only Diophantine input available is the same
  lower bound `|N log 2 - q log 3| > N^{-13.3}` on the resonance gap -- but this
  bound TENDS TO ZERO as N grows. Multiple independent sources state the verdict
  verbatim: "Baker-type bounds ... but the right-hand side tends to 0 as
  K,L -> infinity. Therefore Baker's theorem alone cannot exclude the critical
  drift case."

So the single tool that defeats cycles is powerless against divergence, for a
structural reason: **the bound that keeps needles open is the same bound that
decays to zero and lets survivors through.** This is exactly the
"self-defending wall" identified in WALL_MAP.md, now confirmed externally.

## Why the statistical/2-adic methods also stop at the wall

* Equidistribution of parity vectors mod 2^k (Terras periodicity:
  `E_k(y)=E_k(x) iff x=y mod 2^k`) makes realizers effectively random. The
  least realizer is then a random extremum -- uncontrollable. (Confirmed
  empirically here: 50% lift fraction, uniform residues, maxdev-independent.)
* The newest 2-adic density-zero results (e.g. Eltgroth 2026) prove the
  potentially-divergent set has 2-adic Haar measure zero, and STILL state
  explicitly: "does not claim a full proof that no individual positive integer
  diverges. Instead, it isolates the remaining gap." Density zero != empty.
  The integers are DENSE in Z_2, so a measure-zero 2-adic set can still contain
  positive integers; measure arguments cannot exclude them.
* Assani-Ebbighausen / Terras / Korec / Tao give density-1 results for descent
  (coefficient or ordinary), but density approaches are capped and never chain
  to convergence.

## The irreducible core (sharp restatement)

The wall is equivalent to a single statement about joint distribution:

  No single integer's orbit-counting sequence `a_k` can satisfy
  `a_k >= ceil(k*gamma)` for ALL k,
  where gamma = log_3 2.

Every sufficient structural lever is dead (odd-run forcing, mechanical/Sturmian
structure, small-realizer structure) because escape makes divergent words
super-critical and structureless. The only remaining levers are:
  (i)  Diophantine/2-adic transcendence -- decays to zero, self-defeating;
  (ii) a genuine NEW invariant or monovariant for the Collatz map -- none known;
  (iii) closing the open orbit approximately -- no known mechanism.

## THE key structural fact (added after ergodic-rigidity literature scan)

Every standard route provably stops at the wall, for reasons now understood:

  * Baker/Rhin Diophantine: lower bound decays to zero (closed/open asymmetry).
  * Terras equidistribution: realizers are random extrema.
  * Furstenberg x2 x3 measure rigidity (Rudolph): binary windows of orbits ARE
    asymptotically x2 x3 invariant, so rigidity applies -- BUT a rigorous
    analysis (rStation) shows this CANNOT constrain odd-step density: bias-p
    Bernoulli measures converge to Lebesgue for EVERY p in (0,1), so rigidity
    is compatible with super-critical bias. And crucially: "rigidity controls
    b_d given a bounded window, while the parity of T^d(x) is the digit given
    ALL d lower digits. Orbits of zero entropy are untouched, and INTEGRALITY
    IS NEVER USED."
  * 2-adic density/ergodicity: integers are dense in Z_2, measure-zero != empty.

### THE common thread — INTEGRALITY IS NEVER USED

Every failing approach works purely in the 2-adic / parity / measure-theoretic
world and never exploits that the orbit consists of actual positive INTEGERS
with Archimedean magnitude. The parity word is necessary information but not
sufficient: a super-critical parity word is perfectly consistent with a 2-adic
integer orbit, and measure rigidity cannot distinguish integrality.

CONSEQUENCE (the sharpening): a successful attack MUST exploit the integrality /
Archimedean structure of the orbit ESSENTIALLY. The only constraints we have
that use the actual integer VALUES are the coupling constraints:
  finite correction budget R_inf < inf, escape, power-saving sparsity, laminar
  structure, rotation constraints.
These are the ONLY game in town. The obstruction is that they are all necessary
CONSEQUENCES of divergence and hence mutually self-consistent -- existence
cannot contradict itself. Deriving a contradiction requires an EXTERNAL theorem
about the Collatz integrality structure, which does not yet exist.

This is the precise location and shape of the frontier.

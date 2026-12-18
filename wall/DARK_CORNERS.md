# DARK_CORNERS.md — complete inventory of remaining unknowns
## compiled after the spectral constant extraction session
## ordered by attackability

## MEASURED THIS SESSION (new solid ground)

**c* = 0.54 bits per unit noise** [V — spectral2.c, machine-precision]:
the noise-at-floor tail in the meander ensemble is exactly exponential,
P(n > z) ~ 2^{-0.54z}, increments constant +0.54 over ten octaves (z=6..16).
First precise quantitative constant of the theory. The enumeration
acceleration was confirmed as a finite-length censoring artifact.

**Contact saturation** [V — contactscale.c, up to T=1600]: mean total floor
contacts of a surviving meander CONVERGE to ~6.1 — independent of T.
The conditioned walk is transient: survivors touch the floor O(1) times
EVER, then escape permanently. contacts/sqrt(T) decays to 0.
STRUCTURAL CONSEQUENCE: infinite floor recurrence is measure-zero even
among survivors — the entire noise-escalation case (D2) requires the orbit
to behave unlike ANY typical meander in the strongest sense. Sharpest yet
quantification of how exceptional a divergent orbit must be.

## THE OPEN DARK CORNERS

### 1. Why 0.54? — the constant derivation problem [attackable, high value]
SHARPENED by derivec.c measurement: height-1 odd counts are geometric with
q ~ 0.6, which predicts rate -3log2(0.6) = 2.21 — four times FASTER than
the measured 0.54. Conclusion: deep noise is NOT made of height-1 extremes;
it is assembled from multi-height occupation (heights 2-4, vastly more
numerous, weighted 1/9, 1/27...). The constant is therefore the solution of
a VARIATIONAL problem: minimize the large-deviation cost over occupation
profiles {k_h} subject to sum_h 3^{-h} k_h = z. Classical entropy
ingredients (Cramer rate of the density deviation, meander level
occupation) — concrete, solvable in principle, never assembled. A matching
derivation would be the first a priori constant of the theory.

### 2. The stretched-law constant c = 1.44-1.54 [the central unexplained number]
The contact model does NOT explain it: contacts are O(1) in the meander,
so coin-flip costs can't produce 2^{c√N}. Therefore the stretched law must
come from the density/deviation economics — the cost of the initial
density deviation before diffusion takes over. THE BREADCRUMB: the
discrepancy between the independent-bit proxy (exponential cost, linear
exponent) and reality (stretched, sqrt exponent) is itself a measurement
of how real orbit extremes differ from the proxy. Quantifying the actual
large-deviation optimization — how a length-N survivor minimizes its
density cost — is a concrete variational problem, untouched.

### 3. R1' — the rational-slope reduction [proof residual]
The only gap in the Noise Locking Theorem. Sturmian-lazy walk to
two-point centered walk, via convergents + uniformity. Extraction work.

### 4. The two-measure reconciliation [technical unknown]
Uniform-cone enumeration vs tilted-meander simulation give different tail
shapes at fixed z (partly censoring, partly endpoint mixture). The exact
relation is needed for the final theorem applied to the uniform cone.

### 5. The envelope scaling form [measurement-open]
Universal noise envelope growth: units-linear (extreme-value scaling over
exponential tail) vs bits-linear (measured over small censored range).
Decidable by large-scale simulation measuring max-noise scaling in T —
determines the effective independence structure of floor events across
words. Cheap, decisive.

### 6. The inflation case interior [genuinely dark]
Eventually-floor-free words: what do they look like statistically?
Density in the cone? Nothing measured. The Mahler-type residual class
has never even been sampled.

### 7. The quasi-periodic mean constant [small puzzle]
Locked mean formula 1.585(1-{tγ})+1.0 — the +1.0 offset is empirical,
never derived. Probably a lattice-assembly constant; small but exact.

### 8. THE WALL [unchanged]
The pointwise series question. Everything above is either measure-side
or quantitative scaffolding. The wall now has its exact form: does the
series sum 3^{-X_s} converge along the one deterministic orbit — with
the new sharpening that convergence is the generic behavior and
divergence requires measure-zero recurrence structure.

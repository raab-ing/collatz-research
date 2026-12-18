# ANOMALY_LEDGER.md — every inconsistency hunted, its resolution, what it opened
## compiled in the anomaly-hunt session

## ANOMALY 1 — champions violate confinement constantly [RESOLVED INTO CLARIFICATION]
Data (oddity_density.py): seed 27: 8 cone violations; 703: 28; 270271: 93;
898696369947: 161 violations, worst margin -25. Windowed odd-densities decay
from 0.80 toward 0.59-0.60 — champions live SUBCRITICALLY most of their lives.
RESOLUTION: margin W - gamma*t is exactly the log-value-contraction
(identity: log2(value ratio) = alpha*(W - gamma*t), exact since alpha*gamma=1).
Violating the cone is just DESCENDING — not dying. Cone confinement models the
NON-DESCENT problem (min_r), not the lifetime problem. FOR DIVERGENCE the
framework stands: a divergent orbit has margin -> +infinity, hence is
eventually confined — the noise machinery applies to the wall.
OPENED LEAD: the lifetime problem (records, hitting 1) is NOT the cone
problem — it needs its own anchor. Nobody in this program has built it.

## ANOMALY 2 — hazard books [BALANCED, one quantified constant]
closuretest.c: hazard-integral reconstruction of survival overestimates death
by EXACT constant 1.863 at every time — the discrepancy lives entirely in the
initial cluster (t<25), caused by correlated survival during consecutive
height-1 steps. 1.863 is the measured correlation correction of the initial
cluster — a constant of the theory, unexplained but precise.

## ANOMALY 3 — contact counts 21 vs 6 [RESOLVED — pure selection]
selecttest.c: survivors average 6.09 contacts; late-dying paths average
11.83 before death. Selection inversion quantified: survivor ensemble has
HALF the contacts of the doomed. Contacts are lethal — survival is
contact-avoidance. The naive integration over alive paths (21) counts the
doomed majority.

## ANOMALY 4 — survival decay T^{-1/2} [NO ANOMALY — classical]
Exactly the meander exponent. Confirms the tilted ensemble is the centered
meander — a consistency CHECK passed, not a surprise.

## ANOMALY 5 — kill rate 0.38 vs 0.5 [NO ANOMALY — measure-dependent]
Tilted meander kill rate = 1-gamma = 0.369 (measured 0.38) exactly —
the 0.5 was uniform-ensemble. Books balance per-measure.

## ANOMALY 6 — THE STRETCHED LAW [STILL OPEN — SHARPENED BY THE HUNT]
The cone-confined fraction of uniform words is exponential (~0.9^N), so if
survival equaled confinement, min_r would grow ~1.11^N — LINEAR exponent.
Measured: 2^{c sqrt N}, vastly smaller. Resolution direction exposed by
Anomaly 1: real orbits need NOT be confined — survival is cheaper than the
cone charges. THE OPEN PROBLEM, sharpened: what is the actual death-cost
economics of the real orbit process? Champions pay density early (0.80
window) and decay subcritical — the lifetime is purchased by initial
inflation, then ground down. The stretched law exponent must come from
THIS variational structure, not from cone entropy. UNTOUCHED.

## ANOMALY 7 — q=0.6 vs c*=0.54 [OPEN — variational target]
Height-1-only picture overestimates noise decay rate 4x. Deep noise is
multi-height assembled. Deriving 0.54 = variational entropy problem.

## SMALL ODDITIES [unexplained, recorded for the record]
- locking mean constant +1.0 in 1.585(1-{tg})+1 — empirical, exact fit
- epoch-length histogram wild oscillations (127@4, 716@5) — lattice phases
- high-noise continuations track the lattice BETTER (0.498 vs 0.522) —
  weak inversion, no explanation
- the 1.863 initial-cluster constant (Anomaly 2) — measured, not derived

## POSTSCRIPT — the lifetime-problem first probe (lifetimemech.py)
Survival fractions of odd seeds <100k: P(life>50)=0.73, >100: 0.236,
>150: 0.017, >200: 0.0004, >300: 0. The log-inverse tail increments
accelerate — but this is exactly the finite-range CENSORING artifact seen
twice before (noise tails, envelope): small samples cannot measure lifetime
tails. The probe design needed: fixed seed sample large enough to leave
survivors at the target T, or importance sampling. The dark corner is lit
(problem confirmed unanchored, diffusive first-passage frame is the right
candidate: log-value performs a random walk, death = hitting 0, the
quadratic record scaling tau ~ 0.45(log x)^2 is diffusion scaling) but
the quantitative constant extraction needs the better probe.


## Verification commands (post-reorganization layout)

- Full Python suite: `cd verification && python -m unittest discover -s tests -q`
  (338 tests passing, re-verified 2026-12-17 after reorganization)
- Certificate reproduction: `cd certificate && python reproduce_certificate.py`
  (verified 2026-12-17: crosscheck PASS, verdict VALID, margin 193x)
- Lean build: `cd verification/lean_cst && lake build`

## Scan/assembly pipeline reproduction

- Full extension pipeline: `cd certificate && python cst_scan_extend.py` —
  regenerates scan input, builds scanner (use -static, see below), runs scan,
  computes assembly track, prints exponent analysis. Artifacts in
  certificate/data/cst-memory-family-scan-ext.csv and
  certificate/data/cst-assembly-track-ext.json.
- Assembly track alone from existing scan csv: see cst_scan_extend.py `assembly()`.

## Scanner build requirement (certification-critical)

The scanner segfaults under -O1/-O2 when dynamically linked: the runtime loads
libstdc++-6.dll from Git-bash's mingw (PATH shadowing), not the compiler's —
ABI mismatch in the ifstream constructor, NOT a code bug. Fix: build with
`-static` (verified: -O2 -static reproduces the validated scan with 0/616
mismatched rows). The -Og dynamic build results were genuine — all historical
scan data validated. For any certification work use static builds.

## Scanner artifact postmortem (2026-12-13) — critical for long scans

The C++ scan binaries (cst_memory_family_scan and derivatives) produce
numerically corrupted count/complex DPs at lengths beyond ~33000
(deterministic, bitwise-reproducible, length-triggered not period-triggered,
affects even the pure positive count DP). Verified facts:

- Independent numpy vectorized DP and double-double exact-rescale DP agree
  with each other to 10 significant digits at all lengths — correct arithmetic
  is known. The scanner diverges from it (e.g. boundary-class probability
  0.0648 vs correct 0.1315 at pos 35187 in the 1054/665 rational scan).
- Rounding noise does NOT amplify in correct-arithmetic implementations;
  single-lane perturbations in numpy contract super-exponentially (to 1e-102
  over 1500 steps). The scanner corruption mechanism is unresolved but is a
  numerics-meets-dynamics instability specific to the sequential arithmetic,
  NOT a logic difference (the same logic emulated in Python matches numpy).
- CONSEQUENCE: never trust scanner output beyond length ~30000. Use
  cert_crosscheck.py-style numpy implementations for long scans instead.
- The certificate scan (lengths <= 24727) is below onset AND directly
  cross-validated: cert_crosscheck.py reproduces all 868 rows within 2.4e-15,
  wired into reproduce_certificate.py step 3 permanently.

### Open numerics puzzle (parked — no impact on results)

The exact amplification mechanism in the sequential C++ scan arithmetic is
narrowed but unexplained. Established facts: (i) perturbations of any single
lane — boundary or offset — contract super-exponentially under the numpy DP;
(ii) yet two trajectories started 2e-16 apart at pos 33000 diverge to 5e-7 by
pos 34200 under IDENTICAL numpy logic (~x6 per 100 steps, difference vector
concentrated at offset +1/+2 above the moving boundary); (iii) hence the
divergence is powered by continuously re-injected per-step rounding noise
interacting with the boundary-death discontinuity, not by an unstable
deterministic direction; (iv) the deep tail (weights 150+ above boundary,
masses ~1e-35) carries enormous pre-existing relative corruption in the
sequential arithmetic — ratio vs correct arithmetic grows ~x100 per 100
steps — plausibly the reservoir feeding the boundary region through the
weight-increment flow. Why numpy's noise does not similarly amplify (it
doesn't — double-double agreement) is the unexplained part. Practical rule
stands: scanner output untrustworthy beyond length ~30000, use numpy DP.


### CORRECTION/REFINEMENT (later same day): instability is dynamical, not implementational

The count/scan DP corruption is NOT specific to the C++ sequential arithmetic.
Double-double validation of the numpy scan at 19/12 pos 41500 showed the numpy
scan itself corrupted there (char +0.247-1.058i vs correct -0.402-0.229i,
boundary probability halved 0.063 vs correct 0.132 — same halving signature).
The noise-powered amplification is a property of the normalized boundary-riding
DP dynamics in double precision; onset length depends on arithmetic details
(C++ ~33k at 1054/665, numpy somewhere before 41.5k at 19/12) but no
double-precision implementation is immune at long lengths. THE REFERENCE
IMPLEMENTATION is dd_rat_scan.py: double-double compensated accumulation with
exact power-of-2 rescaling, validated against pre-artifact scan rows.
The certificate cross-validation argument remains valid but for the right
reason: two INDEPENDENT double-precision implementations (C++ sequential,
numpy vectorized) agree throughout k <= 24727 — noise-powered amplification
diverges implementations from each other (different noise realizations), so
agreement to 2.4e-15 certifies correctness in that range independent of any
onset analysis.

## mathSUB3 merge + wind-down reorganization (2026-12-17) — navigation

The mathSUB/mathSUB2/mathSUB3 sibling workspaces are fully dissolved into the
topic layout (certificate/, wall/, verification/, archive/). Key entry points:
- wall/COLLATZ_MASTER.md — consolidated state of the mathSUB3 parallel track
  (reduction, meander bounds, density bounds, status-tagged results)
- archive/session-notes/INVENTORY.md — hand-verified file-by-file inventory of
  the pre-reorganization tree (2026-12-16); flags the missing
  assembly-positivity-to-descent implication
- 1337-collatz is an EXTERNAL third-party project (Cinna Davis, MIT license,
  github.com/1337isnot1337/collatz) consulted during research — not part of
  this repository; our analysis of it is wall/SIBLING_PROJECT_1337.md
- wall/chim_verify/ — chimera verification suite; large scan .txt outputs on
  disk untracked; analysis code/docs tracked
- wall/OPENAI_MACHINERY.md — Witt-jet/adelic machinery assessment
- certificate/irrational-bridge-*.md, certificate/SL-E.md — the mathSUB/
  mathSUB2 analytic inputs
- verification/collatz-verify/ — the mathSUB Lean project

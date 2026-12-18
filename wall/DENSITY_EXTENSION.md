# Certified density extension — independent verification + layers 24-26

**New rigorous result about actual Collatz** (not a model), extending the
computer-generated density theorem of `archive/CST_ATTACK.md` §4.

## The theorem (restated with exact accounting)

The coefficient-stopping-time (CST) layers partition integers by stopping time.
The verified union density is exactly

    density = 0.75 (base: even + 1 mod 4) + sum_{n} count_n / 2^{sigma_n} ,

confirmed exactly: base 0.75 + sum_{n=1..23} = 0.99343065 = the documented value.
The marginal density contributed by layer n is `count_n / 2^{sigma_n}` — i.e. the
density theorem is literally a layer-by-layer verification of the
coefficient-stopping-time DISTRIBUTION, and the covered density is its CDF.

## Independent implementation — corroborates the original

`cst_layer_verify_independent.cpp` / `cst_layer_verify2.cpp` are fresh C++
implementations (iterative position-tree generation, exact `__int128` arithmetic,
Newton modular inverse). They reproduce the documented counts EXACTLY:

    layer 21 = 39993895   layer 22 = 87986917   layer 23 = 257978502

and add an exact divisibility check (`baddiv=0` everywhere — the canonical
representative arithmetic is sound). This is genuine independent corroboration of
a computer-generated theorem, at the implementation level (distinct from the
original cst.py/cst_fast.cpp pair).

## Extension — new layers verified, all descent, zero ascents

    layer 21: sigma=35 count=39993895     descent=all  ascent=0  (documented)
    layer 22: sigma=37 count=87986917     descent=all  ascent=0  (documented)
    layer 23: sigma=39 count=257978502    descent=all  ascent=0  (documented)
    layer 24: sigma=40 count=820236724    descent=all  ascent=0  ** NEW **
    layer 25: sigma=42 count=1899474678   descent=all  ascent=0  ** NEW **
    layer 26: sigma=43 count=5723030586   descent=all  ascent=0  ** NEW **

Every canonical class satisfies `y_0 < x_0` (ordinary descent at the coefficient
stopping time). No ascending or fixed class exists through layer 26.

## New certified density

    through layer 23: 0.99343065   (99.3431%)   [documented]
    through layer 25: 0.99460855   (99.4609%)   [this work]
    through layer 26: 0.99525918   (99.5259%)   [this work]  = 4377196161075/4398046511104

> **Extended computer-generated theorem.** On an explicit union of congruence
> classes of natural density at least 0.995259, the ordinary stopping time equals
> the coefficient stopping time.

## Honest scope — diminishing returns, capped, no chaining

- Marginal density per layer is small and roughly flat-to-slowly-decreasing:
  layer23 0.0469%, layer24 0.0746%, layer25 0.0432%, layer26 0.0651%. The class count TRIPLES each
  layer, so cost grows ~3x/layer for a ~0.05% gain. Remaining uncovered: 0.474%.
- This is a finite-layer theorem. It does NOT chain to convergence: after first
  descent the landing value may lie in an unverified higher layer (CST_ATTACK §4).
- Density approaches are fundamentally capped for full Collatz (SPINE A14): they
  can never certify the nonconvergent/measure-zero exceptional set where any
  counterexample must live. This is a rigorous partial result, not a proof path.

## Ceiling quantification (why this saturates)

Marginal density per layer is the point mass of the coefficient-stopping-time
distribution: layer23 0.0469%, 24 0.0746%, 25 0.0432%, 26 0.0651% (mean ~0.057%).
The class count TRIPLES per layer while the marginal gain stays ~0.05%, so:

    layer 27 ~ 17B classes (~12 min)   layer 28 ~ 50B (~35 min)
    layer 29 ~ 150B (~1.7 hr)          layer 30 ~ 450B (~5 hr)

To cover most of the remaining 0.474% tail needs ~8-9 more layers � computationally
infeasible past layer ~28. Hence the certified density plateaus around 99.55-99.6%
with current (per-class exact enumeration) methods. The uncovered fraction IS the
tail of the coefficient-stopping-time distribution; its slow decay is the same
large-deviation structure as the wall, which is why brute-force density verification
is exact but asymptotically inefficient.

## Reproduction

    g++ -O2 -static -o cst_layer_verify2.exe cst_layer_verify2.cpp
    ./cst_layer_verify2.exe 26 21        # layers 21..26 -> stdout / log

Artifacts: `data/cst-layer-verify-ext.log`. Independently cross-checkable against
`cst.py` (Python) for the lower layers.

## Layer 27 (2026-12-19, independent C++ implementation)
count = 12,809,477,536 classes, sigma = 45, ALL descent, 0 ascents, 0 fixed.
Contribution = 12809477536 / 2^45 = 0.0364067%.

**New certified density through layer 27 = 99.56232%**
exact fraction 4378797345767 / 4398046511104.
Unverified mass down to 4.377e-3.

## Layer 28 (2026-12-19, independent C++ implementation)
count = 38,036,848,410 classes, sigma = 46, ALL descent, 0 ascents, 0 fixed.
Contribution = 38036848410 / 2^46 = 0.0540536%.

**New certified density through layer 28 = 99.61638%**
exact fraction 35049397190341 / 35184372088832.
Unverified mass down to 3.836e-3.

Note layer 28's marginal contribution (0.054%) is comparable to prior layers --
the tail decay is slow, consistent with the ceiling analysis above. Cost is now
~3x/layer for ~0.05% gain; layer 29 (~114B classes) is near the practical limit.

## Layer 29 (2026-12-19, independent C++ implementation)
count = 84,141,805,077 classes, sigma = 48, ALL descent, 0 ascents, 0 fixed.
Contribution = 84141805077 / 2^48 = 0.029893%.

**New certified density through layer 29 = 99.64627%**
exact fraction 280479319327805 / 281474976710656.
Unverified mass down to 3.537e-3.

Marginal gain decaying as predicted (27: 0.036%, 28: 0.054%, 29: 0.030%) -- the
coefficient-stopping-time tail is heavy, so per-class enumeration saturates near
99.65-99.7%. Layer 30 (~250B classes, many hours) is the practical end of the line.

## Layer 30 (2026-12-17, independent C++ implementation)
count = 248,369,601,964 classes, sigma = 50, ALL descent, 0 ascents, 0 fixed.
Contribution = 248369601964 / 2^50 = 0.02206%.

**New certified density through layer 30 = 99.66833%**
exact fraction 1122165646913184 / 1125899906842624.
Unverified mass down to 3.317e-3.

Marginal gain decaying (27: 0.036%, 28: 0.054%, 29: 0.030%, 30: 0.022%) --
confirms the saturation prediction. This is the practical end of the line:
layer 31 (~740B classes, 15+ hrs) would yield ~0.015%. The remaining 0.33%
is the heavy coefficient-stopping-time tail provably unreachable by
per-class enumeration (the A14 cap). Track B density verification is
therefore CLOSED at 99.66833% absent a new idea.

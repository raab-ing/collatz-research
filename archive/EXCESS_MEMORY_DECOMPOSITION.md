# Excess-memory decomposition and the edge-meander architecture

Status: validated structural theorem (exact arithmetic) + numerical architecture
evidence. Not yet a proof of convergence.

## 1. The integer excess coordinate

For prefix length `t`, let `m_t` be the minimum positive weight:

```
m_0 = 0,   m_t = floor(t/alpha) + 1   (t >= 1),   alpha = log2(3).
```

Write the weight as

```
W_t = m_t + E_t.
```

Then coefficient positivity `3^{W_t} >= 2^t` is **exactly** equivalent to the
integer condition

```
E_t >= 0.
```

The excess evolves by `E_t - E_{t-1} = b_t - u_t`, where
`u_t = m_t - m_{t-1} in {0,1}` is the mechanical boundary word

```
u = 11011011010110110101...
```

a Sturmian/mechanical word of density `rho = 1/alpha`. The height satisfies

```
H_t = alpha W_t - t = alpha E_t + delta_t,
delta_t = alpha m_t - t = alpha (1 - {t/alpha})  in (0, alpha).
```

Therefore each memory summand is exactly

```
2^{-H_t} = 3^{-E_t} 2^{-delta_t},
```

and since `delta_t in (0, alpha)`, the rotation factor is bounded:

```
1/3 < 2^{-delta_t} < 1.
```

Artifact: `cst_excess_memory.py`, `data/cst-excess-memory.json`
(507 paths, zero failures, max error 2.7e-15).

## 2. What this buys

Memory is a **base-3 weighted local time of an integer lattice excess walk**,
modulated by a bounded deterministic rotation factor:

```
Y = sum_{t: b_t=1} 3^{-E_t} 2^{-delta_t}.
```

Consequences:

1. For tightness and moment control, the rotation factor can be replaced by
   constants: `Y/3 < sum 3^{-E_t} < Y` over one-positions. The probabilistic
   core is a weighted occupation measure of a zero-drift lattice walk bridge.
2. The excess walk is downward skip-free on the integers, so boundary contacts
   `E_t = 0` are genuine regeneration levels (unlike the irrational height 0,
   which is never hit).
3. The pair `(E_t, theta_t)` with `theta_t = {t/alpha}` is a random walk over
   an irrational rotation — a skew product. The phase `2^{-delta_t}` is exactly
   what carries the resonance phase information.
4. The hidden "number system" is the mixed base-2/3 boundary expansion:
   excess in base 3, boundary offset in the rotation `theta`.

## 3. Edge-meander architecture (numerically supported)

Exact uniform sampling of positive parent bridges (`cst_edge_middle_test.cpp`):

```
length n   mid-half mean fraction   corr(left quarter, right quarter)
  484          0.143                      0.008
 2592          0.067                     -0.001
 4700          0.050                      0.001
```

Quantiles of total memory are stable across lengths (median ~11.9,
90% ~22, 99% ~34), and mean/variance converge along strict layers:

```
s=3 prefix: mean -> ~13.54, variance -> ~43.2   (k = 15241)
increments decaying summably along arithmetic strict layers
```

This supports the decomposition

```
Y_bridge ~ Y_left + Y_right + negligible middle,
```

with `Y_left`, `Y_right` asymptotically independent copies of the memory
functional of the infinite positive meander (the h-transformed height walk).
That functional is precisely the lattice analogue of the exponential
functional studied by Véchambre (arXiv:1507.02949) for spectrally one-sided
Levy processes conditioned positive — where self-decomposability makes the
characteristic function nonvanishing.

## 4. Remaining proof targets (in order)

1. **Meander memory finiteness/moments**: for the h-transformed positive
   height walk, `Y_edge = sum_t b_t 2^{-H_t}` is a.s. finite with controlled
   moments. (Lattice analogue of Véchambre; transience gives a.s. finiteness,
   moments need ladder-height renewal tail control.)
2. **Bridge-to-meander edge convergence**: the bridge's left edge converges
   locally to the meander; memory tail integrability must be uniform so the
   convergence transports to the full additive functional including the phase
   factor `2^{-delta_t}`.
3. **Middle vanishing**: memory contributed in the middle time fraction tends
   to zero in probability, uniformly. (Brownian excursion occupation near
   level 0 vanishes linearly in band width; lattice boundary layer needs a
   discrete local-time estimate — Hong–Sun 2024 is the closest literature.)
4. **Nonvanishing**: the limiting memory characteristic
   `Phi_infty(s)` never vanishes — potentially via infinite divisibility /
   self-decomposability of the edge convolution, or via explicit dominance
   using the ninth-root terminal arithmetic.
5. Assembly into the weighted resonance nonvanishing proof.

## 5. Scope caution

These artifacts validate the exact algebra and provide strong numerical
evidence for the architecture. No convergence proof is claimed yet.

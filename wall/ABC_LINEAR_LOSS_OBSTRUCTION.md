# abc-quality of Collatz tuples IS the min_r landscape — a self-referential obstruction
(2026-12-19; corrected after removing an overclaimed "fatal reversal")

## Exact measurement (independent of any conjecture)

For real Collatz orbits at first crossing, build the memo zero-sum tuple and compute
height H = N log2 + log y, radical R, terms n = w+1. Exact factorization shows:

  champions/small seeds are POLYNOMIALLY small in crossing time (27~N^0.8, 10087~N^2,
  63728127~N^3); R is O(log N); and  (H - R)/n ~ 1.0  already at moderate N.

So real Collatz tuples force additive abc loss A(n)/n >= ~1.0 (LINEAR, not sublinear).
This is exact and independent. It confirms what the memo itself already acknowledged:
sublinear-loss higher-abc is impossible; linear strength is forced.

## The squeezed window

Theoretical asymptotic: since R is logarithmic in N for polynomially small realizers,
  (H - R)/n -> log2/gamma = log3  as N -> infinity.
So the forced additive-loss constant climbs toward log3. The memo needs kappa < log3.
Hence the crack is squeezed into the narrowing window [~1.0, log3).

## The self-referential obstruction (the deep point)

Does the ratio actually REACH log3, closing the window? That requires the existence of
arbitrarily long-surviving polynomially-small seeds. But "small seeds survive long" is
EXACTLY the min_r question the crack is trying to settle:

  - If min_r grows fast (no divergence), small seeds do NOT survive long, so the
    highest-quality tuples do not exist, so abc is NOT forced to kappa >= log3 —
    but then there is nothing to prove.
  - If a divergent / long-surviving small seed exists, its tuple has quality -> log3,
    forcing kappa >= log3 — but then abc cannot rule it out, so the crack fails.

In other words: the abc-quality landscape of Collatz affine tuples is literally the
min_r landscape repackaged. The additive-loss constant the theorem must allow is
determined by the very survivorship behavior the crack is trying to prove. The higher-abc
approach is therefore self-referentially entangled with the problem; it does not provide
INDEPENDENT purchase. This is the same circularity that the wall analysis (D cap Z+)
identifies, now manifest inside the abc framing.

## Status of the OpenAI higher-abc direction (honest, corrected)

- NOT a clean disproof. The window [~1.0, log3) is narrow but not proven empty.
- NOT a live crack either: the required theorem strength is entangled with the answer,
  so the approach is circular rather than independently informative.
- The compressibility clearing stands (Collatz configs are high-complexity), but it does
  not help, because the obstruction is the self-reference, not compressibility.
- Compounding independent problem (memo-noted): low multiplicative rank O(logN/loglogN)
  puts the tuples in the degenerate exceptional regime regardless.

## Bottom line
The higher-abc reduction is elegant but self-defeating in a precise sense: the quality
it needs to forbid is the quality the champions already have, and whether it can forbid
more is exactly the question. The honest frontier remains critical-density / integrality
methods (Lopez-Stoll: divergence requires liminf density exactly gamma; integrality is
the only tool that can tip the geometrically-neutral critical balance).

# Structure of the higher-abc reduction — circularity dissolved into a dichotomy
(2026-12-19, following COMPRESSIBILITY_TEST.md)

## The key measurement

Linear complexity of exponent/parity words:
- actual Collatz orbit words:    L/n ~ 0.503
- random same-density words:     L/n ~ 0.497   (indistinguishable)
- low-order recurrence control:  L/n ~ 0.018   (compressible)

High linear complexity is GENERIC for pseudorandom dense binary words. It uses NO
Collatz-specific structure. An orbit word is exactly as complex as a random word.

## Why this dissolves the circularity concern

Initial worry: to USE high-complexity in a proof, one must PROVE Collatz exponent
configurations are high-complexity, which seemed to require understanding orbit
structure as deeply as the problem itself (circular).

Resolution: high complexity is generic, not Collatz-specific. The reduction does NOT
need a Collatz-specific complexity theorem. It only needs the trivial implication
"pseudorandom => high-complexity". So verifying premise (b) of the reduction carries
NO circularity. What remains is a clean STRUCTURE-vs-RANDOMNESS dichotomy for a
hypothetical divergent orbit:

  HORN 1 (pseudorandom): the divergent orbit's exponent configuration is
     high-complexity. Then a complexity-sensitive higher-abc theorem (which must
     exempt only COMPRESSIBLE tuples, per the binary-identity witness) applies and
     forbids it.  => blocked IF the abc theorem exists. No circularity.

  HORN 2 (structured): the divergent orbit's exponent configuration is compressible /
     low-complexity. Then it is a rigid algebraic object (positions with arithmetic /
     recurrence structure). abc does NOT apply, but the object is far more constrained
     and attackable by other means (valuation-run machinery, periodicity constraints).

The circularity is thus replaced by a genuine proof partition. The residual difficulty:
  (1) Horn 1 needs the complexity-sensitive abc theorem -- DOES NOT EXIST (harder than abc).
  (2) Horn 2 needs an independent exclusion of structured divergent orbits -- OPEN, but a
      different and possibly more tractable problem, attackable with existing machinery.

## Honest caveat on the exceptional-locus boundary
The exact boundary of the abc exceptional locus is defined by the (nonexistent) proof,
not by linear complexity. Orbit words are not low-linear-complexity, but whether they
avoid the full exceptional hypersurface is unknowable until the theorem exists. This is
irreducible uncertainty given the missing theorem, not a flaw in the reduction logic.

## Horn 2 is the promising near-term attack surface
Because it may NOT require the abc theorem. If compressible/structured exponent
configurations can be excluded from divergence directly (e.g. a periodic or
low-recurrence parity pattern forces geometric scaling inconsistent with integrality),
then horn 2 closes independently. Uses VALUATION_RUN_THEOREM machinery. See below.

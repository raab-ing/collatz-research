# Valuation-Run Theorem and the LTE machinery (Track A — 2026-12-19)

Genuine new rigorous integrality results. These are the FIRST non-circular
integrality constraints on the coefficient/Collatz orbit structure found in this
program. They do not crack the wall (circularity, below), but they are exact
theorems and they are the correct *kind* of tool — they use integer magnitude/2-adic
valuation essentially, which is the only direction that can ever work.

## Theorem 1 (valuation-run law). 
For odd x0 ≡ 3 (mod 4), the number of consecutive initial fast steps (a_i=1, the
step x -> (3x+1)/2) is EXACTLY
    r = v2(x0 + 1) - 1 .
Proof: write x0+1 = 2^s u, u odd, s = v2(x0+1) >= 2. During the fast run the exact
solution of x_{j+1} = (3x_j+1)/2 is x_j = 2^{s-j} u 3^j - 1. For j <= s-2 the leading
term is 0 mod 4 so x_j ≡ 3 mod 4 (fast step continues); at j = s-1, x_{s-1} =
2u3^{s-1}-1 ≡ 1 mod 4, so a >= 2 and the run ends. Hence run length = s-1. QED.
Verified 0 mismatches on all x0 ≡ 3 mod 4 up to 20000; matches every champion.

## Theorem 2 (exact fast-step affine law).
For a fast step (a_i = 1):   x+1 -> 3(x+1)/2  EXACTLY. With y = x+1, the fast run is
pure scaling y -> 3y/2 repeated until v2(y) is exhausted. (drop steps a>=2 break the
clean scaling).

## Theorem 3 (post-run drop controlled by LTE).
If x0+1 = 2^s u (u odd) so the initial run has length s-1, then the drop immediately
after the run is
    a = 1 + v2(u 3^s - 1).
For u=1 this is exactly governed by Lifting-the-Exponent:
    v2(3^s - 1) = 1            if s odd
                = 2 + v2(s)    if s even   (verified to s=12).
So the post-run drop size is an exact arithmetic function of the 2-adic structure,
not a random quantity.

## Necessary-condition coupling (run length vs post-run drop)
Non-crossing over one run+drop cycle requires net factor 3^{r+1}/2^{r+a} >= 1, i.e.
    a <= 0.585 r + 1.585 .
Empirically: SHORT runs (r=1..3) often violate this (drop up to 11) => those seeds
cross immediately; LONG runs (r>=5) show small drops (mostly a=2). Interpretation is
CIRCULAR for the wall, however: a divergent seed simply is one whose every cycle
satisfies the coupling. The coupling is a genuine necessary condition but it is
satisfied by construction on any divergent orbit — it cannot self-certify.

## Why this does not crack the wall (honest circularity statement)
These are necessary conditions. Every one is consistent with divergence because a
divergent orbit satisfies them by definition. To crack the wall one needs a constraint
that is VIOLATED by some integer — i.e. an external theorem, using integer magnitude,
that is independent of the divergence assumption. The valuation/LTE machinery is the
right type of object (it uses integrality essentially) but so far it only re-expresses
the orbit structure; it does not yet produce the independent contradiction.

## The precise open crack target (unchanged)
Show the 2-adic divergent set D (nonempty measure-zero Cantor set in Z_2) contains no
positive integer:  D ∩ Z_+ = ∅ .  The valuation machinery above is the beginnings of
an integrality calculus on D. The missing ingredient is a theorem that propagates
these local valuation constraints into a GLOBAL impossibility for integers.

## Theorem 4 (run+drop renormalization). 
If x0 + 1 = 2^s u with u odd, then exactly one fast run (length s-1) followed by the
next drop maps
    x0  ->  x' = oddpart(u * 3^s - 1) .
Verified 999/999 cases and all champions. This collapses a whole run+drop cycle into a
single exact arithmetic operation — a renormalization of the orbit into macroscopic
integer operations. Note the net magnification over the cycle is ~(3/2)^s / 2^a with
a = v2(u3^s-1), so net growth per cycle requires a < 0.585 s. Divergence = the
renormalized iteration sustaining net-positive cycles forever. Still circular for the
wall (a divergent orbit's cycles satisfy it by construction) but it is a much sharper
integrality formulation than the raw step dynamics, and it is exactly the kind of
object (oddpart / 2-adic valuation iteration) where integrality is essential.

## Status of Track A
Genuine integrality machinery now exists (Thm 1-4). It re-expresses divergence as a
precise arithmetic iteration. It does NOT yet yield the contradiction. The missing
ingredient remains a GLOBAL propagation theorem: that no positive integer can sustain
the net-positive-cycle condition forever. This is now a well-posed target about the
iteration of x -> oddpart(u3^s - 1), and it is exactly Collatz-hard, but reformulated
in maximally integrality-native terms.

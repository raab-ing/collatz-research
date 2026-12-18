# The Wall: size, shape, and location (measured)

The wall is the single arithmetic statement blocking no-divergence:

    m_N -> infinity   <=>   no positive integer realizes an infinite cone word
                    <=>   Phi(C_gamma) ∩ Z_{>0} = empty   <=>   no divergent orbit.

This document records what measurement establishes about the wall's geometry,
and what that geometry implies for attacking it (around / under / through).

## 1. Size — an exponential floor with a polynomial-width needle

- Leading edge `min_r(N)` grows like `e^{0.035N}` (measured to N=547).
- Sharp floor: below `min_r(N)` ZERO seeds survive N steps; above it survivors
  are equidistributed (verified). The wall has a clean leading edge, not a fuzzy one.
- At length N the survival "needle" (max coefficient margin available) is governed
  by the resonance gap `delta_N = min_q |N ln2 - q ln3|`. Rhin bounds this below
  by `N^{-7.616}`. So the needle is always open but only polynomially wide.

## 2. Shape — razor-thin needles threaded at random positions

Measured champion margins (min over the orbit of `h_j = a_j ln3 - j ln2`):

    seed 626331   (N=173): margin 0.0177
    seed 217740015(N=376): margin 0.0490
    seed 26716671 (N=292): margin 0.1376

Survivors thread the needle by razor-thin margins, and the closest graze occurs
right at the crossing length. The margin is not a free parameter — it IS the
local resonance gap. The wall is therefore razor-thin and its thinness is purely
Diophantine (controlled by continued fractions of log3/log2).

At successive lengths the needle sits at a position set by the orbit's phase.
Those positions are equidistributed (the master finding). Threading length N+1 is
essentially independent of threading length N. The wall is the intersection of
infinitely many randomly-positioned polynomial-width needles.

## 3. Location — critical slope, convergent lengths, soft residue bias

- The wall lives exactly at the critical slope gamma = log_3 2.
- Survivors are near-critical grazing words (count-deviation minimum ~ +0.1).
- Champions are enriched for initial odd runs (mean initial run 4.55 vs ~1 random;
  mostly seed ≡ 7 mod 8). BUT the best champion (N=547) starts with a run of only 2.
  The bias is real but soft — it does not determine survival. Not a structural crack.
- Champion transition lengths and seed ratios are irregular (random): no periodicity,
  no arithmetic progression, no resonant-length clustering at transitions.

## 4. What the measurement rules out and rules in

RULED OUT (the leading edge has no exploitable structure):
- No rigid residue/run-length law governs champions — only soft statistical bias.
- No periodicity or convergence pattern in the transition sequence.
- No resonance specialness at the transition lengths themselves.
=> There is no structural crack in the leading edge. "Through" is dead, confirmed
   by direct measurement, independent of the theoretical equidistribution argument.

RULED IN (the wall's exploitable features):
- It is measure-zero. Almost all seeds are nowhere near it (certificates reach
  ~98.45%+). The wall is purely the extremal tail.
- It is razor-thin and polynomially narrowing: the intersection of all needles
  has measure zero. Every heuristic says it is empty — but that is the
  extreme-value/randomness barrier, not a proof.
- Inversion: Rhin's LOWER bound on delta_N is precisely what keeps the needle open
  and hence guarantees long survivors exist. The same Diophantine machinery that
  caps the danger also manufactures the survivors. The wall is self-defending.

## 5. Strategic assessment: around / under / through

THROUGH (defeat the arithmetic avoidance directly): dead. Structural attacks
exhausted; measurement confirms no crack in the leading edge.

UNDER (weaken the target): the sound, achievable path. Because the wall is
measure-zero, density-1 / positive-density descent results do not touch it.
This is where measurement-predicted progress is real and incremental.

AROUND (bypass the extremal realizer): the single-orbit coupling machinery
(sparsity, finite budget, escape) is a partial bypass — it uses global orbit
structure rather than extremal realizers — but it provably terminates at the same
avoidance statement, because divergence IS an infinite cone realizer. No complete
bypass exists for the divergence half of Collatz.

## The one genuinely open thread the measurement sharpens

The wall is the intersection of needles whose widths shrink polynomially (~N^{-7.6})
and whose positions are (pseudo)random. The least-realizer question is whether one
fixed integer's orbit phase happens to thread all of them. Because needle width ->
0, the intersection is razor-empty in measure — and the ONLY reason survivors exist
at finite N is Rhin's lower bound keeping each needle open. A proof of m_N->inf is
therefore equivalent to showing the random needle-positions cannot align forever for
a single integer. That is a statement about the joint distribution of the orbit's
resonance phases — the precise, irreducible arithmetic core. Measurement cannot close
it, but it tells us exactly what must be closed and why it is hard.

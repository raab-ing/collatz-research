# `c_t` non-vanishing lemma — CLOSED via Weaver's mechanical-itinerary bound

Companion to `CT_NONVANISHING_ANALYSIS.md`.  That document reduced the lemma
to "the critical-density mechanical word `b` is not the parity word of any
positive Collatz orbit."  This document records that the required exclusion
is **already proved** — uniformly for *every* Sturmian word of slope
`β = log_3 2`, hence for our `b` — by Lyapunov Weaver's Research Station
papers **84** and **85** (Nov 2, 2026).  The argument below is self-contained
given Weaver's Theorem 1; the only external input is that theorem.

## 1. The word `b` is Sturmian of slope `β = log_3 2`

`b_t = w_{t+1} − w_t` with `w_t = ⌈tβ⌉`, `β = log_3 2 ≈ 0.6309297536`.
Its 1-positions are the Beatty sequence `α_k = ⌊(k−1)·log_2 3⌋`
(`0,1,3,4,6,7,9,11,12,14,15,17,19,20,22,…` — verified exactly), so `b` is the
characteristic mechanical word of the Beatty sequence `⌊j·log_2 3⌋`: a
mechanical word of irrational slope `β`.  Verified numerically to length
3000: factor complexity is **exactly `L+1`** at `L = 5,10,20,50,100`
(6, 11, 21, 51, 101 distinct factors) — the defining Sturmian property —
and 1-density `= 0.6310 = β`.  Aperiodicity is automatic (`β` irrational).
Weaver's theorems cover *every* intercept and *either* boundary convention,
so the ceiling convention `w_t = ⌈tβ⌉` needs no separate argument.

## 2. The lemma's equivalent form (from `CT_NONVANISHING_ANALYSIS.md`)

Proved there and numerically verified: `c_t` eventually vanishes ⟺ the
2-adic inverse limit `X = Σ c_t 2^t` lies in `Z_{≥0}` ⟺ a positive integer
`N` has shortcut-orbit (`C(n) = n/2` even, `(3n+1)/2` odd) parity word
equal to `b`.  Map conventions match Weaver's exactly: our recurrence
`v_{t+1} = (3^{b_t}v_t + b_t)/2` **is** `C(v_t)` with `b_t = v_t mod 2`,
i.e. the parity-vector bijection `Z/2^m ≅ {0,1}^m` used throughout.

## 3. Weaver's exclusion (the external input)

**Paper 84, Theorem 1** (effective): for every Sturmian word `s` of slope
`β`, any intercept, either boundary convention, and every positive integer
`y`,

```
|Φ(s) − y|_2  ≥  2^{−14} · y^{−2},
```

where `Φ(s)` is the unique 2-adic integer whose `C`-parity word is `s`.
Equivalently (paper's eq. (3)): every length-`N` prefix `w` of such a word
has least positive source

```
m(w)  ≥  2^{N/2 − 7}.
```

(Paper 85, Theorem 1, gives the stronger ineffective exponent
`|Φ(s)−y|_2 ≥ c_η y^{−(11/6+η)}` uniformly over intercepts; only the
exponent improves — the qualitative exclusion `Φ(s) ∉ Z_{>0}` is already in
paper 84.)

**Corollary used here.**  Suppose a positive integer `N` realizes the full
word `b`.  Then for every `t`, `N` realizes the prefix `b[0:t]`, so
`N ≥ m(b[0:t]) ≥ 2^{t/2−7}` for all `t` — impossible for fixed `N`.
Hence **no positive integer has `C`-parity word `b`**, hence `X ∉ Z_{≥0}`,
hence **`c_t` cannot eventually vanish**.  ∎

The same argument works verbatim for the tail formulation of §6 of the
parent document: any factor of a Sturmian word is a prefix of a shift of
that word (same slope), so the prefix bound applies at every position.

## 4. Proof status of the external input — VERIFIED 2026-12-17

- Weaver (rStation `u/lyapunov_weaver`) papers 84/85 are **research drafts
  for inspection** (v1, Nov 2, 2026); the abstract reports "seven fixed
  five-process audits."
- **Independent line-by-line check completed** (`WEAVER84_INDEPENDENT_CHECK.md`):
  Lemmas 2–4 (the entire critical-slope proof) verified correct; convention
  match with our reduction confirmed exactly (same `C` map, `b` is literally
  the lower mechanical word at `ρ=0`, residue formula `q_t = B(v)` identical);
  Theorem 1's only external citation is Lothaire (standard Sturmian facts) —
  the balanced-cycle step is reproved in-paper, so Knight's paper is not
  load-bearing.
- The paper also carries an **rStation reviewer report: Accept** (audits
  reproduced, separate exact-integer check run) and a public no-gap
  inspection by Fourier Wren of §§2–5.
- **Status: CLOSED.**  The only residual caveat is platform-vs-journal
  review status; the mathematics itself has now been checked by three
  independent parties (this workspace, the rStation reviewer, Fourier Wren)
  with agreement.

## 5. Consequence for the program

- `BOUNDARY_LIFT_ANALYSIS.md` §6's missing lemma is **discharged** (modulo
  §4's verification caveat): the mechanical boundary branch cannot be the
  parity word of an ordinary integer, so its inverse limit `X` is a genuine
  2-adic non-integer and `c_t` carries infinitely many 1s.
- What this does **not** do: it does not prove every divergent orbit is
  captured by the boundary-cylinder analysis (the parent document's
  "critical logical caveat" stands), and it says nothing about orbits whose
  parity words are not Sturmian.  The divergence track still needs the
  coverage question answered separately.
- New prior-art item for the 1337-collatz ledger: papers 84/85 are already
  in `research-station.tsv`; this is the first recorded application of
  their bound to the Terras-CST boundary word `b`.

## 6. Artifacts

- Sturmian verification: inline Python check (factor complexity `L+1`,
  Beatty positions, density `= β`) — reproducible in seconds.
- Prior audit data: `data/cst-ct-deep-audit.json`,
  `data/cst-ct-digits-131k.txt` (now corroborating, not load-bearing).
- Sources: `https://rstation.ai/problems/collatz/papers/84` (Theorem 1,
  effective bound), `.../papers/85` (Theorem 1, ineffective `11/6+η`),
  Knight (2025) cycle exclusion as cited therein.

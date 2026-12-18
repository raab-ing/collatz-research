# The orbit is 3-free — a conserved class (and why it doesn't break the wall)

## Theorem (verified to 2·10⁴ seeds, all residues mod 4,6,8,9,12,18)

For the accelerated map `T(n) = n/2` (even), `(3n+1)/2` (odd):

  `3 ∤ n  ⟹  3 ∤ T^t(n)` for all `t ≥ 0`.

*Proof.* Even `n`: `T(n)=n/2`; if `3 | n/2` then `3 | n` (3 odd). Odd `n`:
`T(n)=(3n+1)/2`; `3n+1 ≡ 1 (mod 3)`, and `2` is a unit mod 3, so `3 ∤ (3n+1)/2`.
∎ — the odd branch is the key: `3n+1 ≡ 1 (mod 3)` for *every* `n`, so an odd
step always lands in a non-multiple of 3.

Consequences:

- `T` restricts to a **self-map on `{n : 3 ∤ n}`**; every orbit reaches this
  set in finitely many steps (a div-3 orbit leaves at its first odd step).
- **Collatz ⟺ every orbit in `{3∤n}` reaches 1** — a genuine reduction of the
  seed space (density `2/3`), though the restricted dynamics is still Collatz.
- Mod-3 class is a *shadow of the parity word*: odd step `→ ≡ 2 (mod 3)`;
  even step flips `1 ↔ 2`. Deterministic given the parity sequence.

## Why it does not break the wall

`{3∤n}` is the **unique** conserved class: for any modulus `m ≠ 3`, odd `n`
gives `T(n) ≡ (3n+1)/2 (mod m)` hitting `0` for `n ≡ −3^{-1} (mod m)` — no
universal avoidance. Verified: the orbit visits *every* non-multiple-of-3
residue mod 4,6,8,9,12,18 — no second filtration exists.

The reduction is orthogonal to the obstruction: `min_r` lives on parity words
mod `2^N`; the mod-3 class is a separate, already-determined shadow. It
simplifies the seed space but not the descent/parity analysis — the same
least-realizer wall (`STAR_MINR.md`, `TAU_CHI_REDUCTION.md`) is untouched.

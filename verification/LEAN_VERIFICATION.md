# Lean verification status

Lean project: `lean_cst/`  
Toolchain: `leanprover/lean4:v4.36.0`  
Build command:

```bash
cd lean_cst
~/.elan/bin/lake build
```

Current build status: **passes**.

## Formally proved modules

### `LeanCST/Affine.lean`

- `affine_margin_identity`: exact affine descent-margin algebra
  \[
  2^k(y-x)=q-(2^k-3^d)x
  \]
  from \(2^k y=3^d x+q\).
- `descent_iff_margin_positive`: exact sign equivalence between descent and
  the margin numerator.

### `LeanCST/Correction.lean`

- `runFrom_append`, `run_append`: exact decomposition of parity-word execution.
- `length_runFrom`, `weight_runFrom`: exact additive length/weight laws.
- `correction_runFrom`: exact correction evolution from an arbitrary affine
  state.
- `correction_concat`: exact concatenation law
  \[
  q_{PB}=3^{w_B}q_P+2^{|P|}q_B.
  \]


### `LeanCST/Block.lean`

- `evalBlock_eq_affine`: exact rational affine evaluation of a finite parity
  word,
  \[
  T^W(x)=rac{3^{w(W)}x+q(W)}{2^{|W|}}.
  \]
  This is the rational affine nucleus underlying inverse-realizer and carry
  arithmetic.

### `LeanCST/Completion.lean`

- `positive_110_block_end_zero`, `positive_110_block_end_one`,
  `positive_110_block_end`: finite power-arithmetic nucleus of the theorem
  that repeated `11z` blocks preserve coefficient positivity.  This supports
  the exponential completion-population lower bound documented in
  `archive/TRANSFER_OPERATOR_ANALYSIS.md` and `archive/CST_ATTACK.md`.

### `LeanCST/TwoAdic.lean`

- `eq_zero_of_forall_two_pow_dvd`: ordinary integers are separated in the
  2-adic inverse limit.
- `eq_of_forall_two_pow_dvd_sub`: uniqueness of an ordinary integer compatible
  with an infinite inverse-congruence chain.
- `no_positive_negative_fixed_point`: sign obstruction for negative-coefficient
  affine fixed equations.

## Not yet formalized

The following remain unformalized and must not be treated as Lean-verified:

1. finite lattice-path enumeration and the critical population \(F_L(r,w)\);
2. weight-state Fourier phase equality;
3. final-bit odd pairing cancellation;
4. any matrix-cocycle/transfer-operator inequality;
5. 2-adic inverse-limit convergence as a topological object;
6. the full ultimately-periodic realizer theorem (only its separatedness and
   sign-obstruction nuclei are currently formalized);
7. inverse renewal, Diophantine approximation, and minimum-realizer bounds.

No axioms or unproved assumptions are intentionally introduced.  The project is
dependency-free and uses only the pinned Lean toolchain.

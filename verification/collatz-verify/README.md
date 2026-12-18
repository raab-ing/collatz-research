# Collatz Verification Project

A Lean 4 + Mathlib scaffold for machine-verifying a proof of the Collatz
conjecture.  The reduction machinery, finite-case verification, and audit
pipeline are **already fully proved** — the only hole is the mathematical
core, which is exactly your proof.

> **What this does:** checks that a proof you write is logically valid,
> with the correctness guarantee backed by Lean's kernel.
>
> **What it does not do:** find or invent any part of the proof.  Lean is
> a verifier, not a prover.  Also note that validity is always relative to
> the *formal statement* — see "Is the statement right?" below.

## Layout

```
collatz-verify/
├── lean-toolchain              pins Lean v4.36.0 (already installed via elan)
├── lakefile.toml               project config, depends on Mathlib v4.36.0
├── Main.lean                   batch runner executable (empirical testing)
├── CollatzVerify.lean          root library module
├── CollatzVerify/
│   ├── Basic.lean              collatz function, iterates, ReachesOne — all proved
│   ├── Statements.lean         CollatzConjecture statement, stopping time — all proved
│   ├── Descent.lean            ★ reduction machinery — all proved, NO sorry
│   ├── Compute.lean            verified computation + soundness — all proved
│   ├── Examples.lean           finite cases as theorems — all proved
│   └── Proof.lean              ★★ YOUR PROOF GOES HERE (currently one sorry)
└── README.md
```

## First-time setup (already done if you received this pre-built)

```sh
cd collatz-verify
export PATH="$HOME/.elan/bin:$PATH"   # or add elan to your PATH permanently
lake exe cache get                    # download prebuilt Mathlib (one time, ~GB)
lake build                            # build everything
```

The toolchain is pinned by `lean-toolchain`, so the correct Lean version
is selected automatically inside this directory.

## Where the proof goes

Open `CollatzVerify/Proof.lean`.  Three options:

* **Option A — least work.**  Prove `collatz_odd_descent`:

  ```lean
  ∀ n : ℕ, n % 2 = 1 → 1 < n → ∃ k : ℕ, 0 < k ∧ collatz^[k] n < n
  ```

  "every odd n > 1 eventually drops below itself."  Everything else —
  the even case, the strong induction, the final assembly — is already
  proved in `Descent.lean` and wired up.

* **Option B.**  Prove descent for all n > 1 directly.

* **Option C.**  Ignore the skeleton entirely, write your own proof of
  `collatz_conjecture` (keeping that name so the audit finds it), adding
  your own files under `CollatzVerify/` and importing them.

Nothing outside `Proof.lean` needs to change unless your proof wants it to.

## How you know the proof is valid

After `lake build`:

1. **The build succeeds.**  Any logical gap is a compile error —
   Lean does not accept unsound steps, full stop.

2. **The axiom audit is clean.**  The last line of `Proof.lean` runs

   ```lean
   #print axioms Collatz.collatz_conjecture
   ```

   and the build log prints the result.  Read it:

   | output | meaning |
   |---|---|
   | contains `sorryAx` | **incomplete** — a `sorry` is still in the chain |
   | `propext, Classical.choice, Quot.sound` only | **valid proof** (standard axioms of Lean+Mathlib) |
   | also `Lean.ofReduceBool` | you used `native_decide` somewhere in the chain — fine for finite computations, but it additionally trusts Lean's compiler; avoid it in the main proof if you want kernel-only assurance |

   Right now the output is `[propext, sorryAx, Classical.choice, Quot.sound]`
   — the `sorryAx` is precisely your missing piece.  When it disappears,
   you're done.

3. **(Optional, heavy) independent re-check.**  The toolchain ships
   `leanchecker`, a small type checker independent of Lean's kernel:

   ```sh
   lake env leanchecker CollatzVerify.Proof
   ```

   This re-verifies the compiled proof objects from scratch, including the
   entire Mathlib dependency chain — expect it to take a long time on first
   use.  This is strictly optional; it guards against kernel bugs, not
   against gaps in your proof (those are already excluded by step 1).

## Verified finite computation

`Compute.lean` provides checkers whose correctness is proved, so finite
evidence can be used as lemmas inside your proof:

```lean
-- single value: kernel-verified
example : ReachesOne 6 := ⟨8, by decide⟩

-- batch: every n in [1, 101) reaches 1 — this is a theorem
theorem reachesOne_of_lt_101 {n : ℕ} (h1 : 1 ≤ n) (h2 : n < 101) : ReachesOne n :=
  checkRange_sound (lo := 1) (len := 100) (fuel := 1000) (by native_decide) h1 (by omega)
```

If your proof uses a finite verification of some initial segment or a finite
set of residue classes, this is the mechanism — already connected to the
mathematical statement by the soundness theorems.

## Empirical testing (not part of the proof)

```sh
lake exe collatzverify 100000    # check [1, 100000), report longest trajectory
```

Fast native computation for exploring and sanity-testing conjectures before
formalizing.  Prints longest stopping time and highest peak in the range.

## Is the statement right?

Machine verification is only as meaningful as the formalization.
`Proof.lean` proves:

```lean
theorem collatz_conjecture : ∀ n : ℕ, 0 < n → ∃ k : ℕ, collatz^[k] n = 1
```

where `collatz n = if n % 2 = 0 then n / 2 else 3 * n + 1` and `collatz^[k]`
is the k-fold iterate.  Convince yourself this *is* the Collatz conjecture
(it is the standard form) — that judgment is yours, not the machine's.

## Practical notes

* Incremental rebuilds are seconds-to-a-minute; only files you touch
  (and their dependents) recompile.  Full-Mathlib files take ~40 s each
  on first build because the import is large.
* The build emits a benign warning suggesting `module` at the top of files;
  the project intentionally uses compatibility mode — you may ignore it.
* If you use `native_decide` in auxiliary finite computations, keep it out
  of the final theorem's dependency chain if kernel-only trust matters to
  you — check with `#print axioms`.
* Use `#eval` / the batch executable freely while exploring; they affect
  nothing logically.

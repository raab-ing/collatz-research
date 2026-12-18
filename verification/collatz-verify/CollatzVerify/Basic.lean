import Mathlib

/-!
# Core definitions for the Collatz problem

This file contains the fundamental definitions shared by every other file:
the Collatz function, its iterates, and the predicate "reaches 1".

Nothing in this file is axiomatic or assumed: every definition is ordinary
computable Lean code, and every theorem is fully proved.
-/

namespace Collatz

/-- The Collatz function: `n / 2` if `n` is even, `3 * n + 1` if `n` is odd.

Note that `collatz 0 = 0`, so the interesting dynamics happen on positive
integers. -/
def collatz (n : ℕ) : ℕ :=
  if n % 2 = 0 then n / 2 else 3 * n + 1

/-- The Collatz function applied to an even number is halving. -/
theorem collatz_even {n : ℕ} (h : n % 2 = 0) : collatz n = n / 2 := by
  simp [collatz, h]

/-- The Collatz function applied to an odd number is `3n + 1`. -/
theorem collatz_odd {n : ℕ} (h : ¬ n % 2 = 0) : collatz n = 3 * n + 1 := by
  simp [collatz, h]

/-- The Collatz function applied to `2k` gives `k`. -/
theorem collatz_two_mul (k : ℕ) : collatz (2 * k) = k := by
  rw [collatz_even (by omega)]
  omega

/-- The Collatz function preserves positivity. -/
theorem collatz_pos {n : ℕ} (hn : 0 < n) : 0 < collatz n := by
  unfold collatz
  split <;> omega

/-- Iterates of the Collatz function preserve positivity. -/
theorem iterate_pos {n : ℕ} (hn : 0 < n) (k : ℕ) : 0 < collatz^[k] n := by
  induction k with
  | zero => exact hn
  | succ k ih =>
    rw [Function.iterate_succ_apply']
    exact collatz_pos ih

/-- For even `n ≥ 2`, one step strictly decreases the value. -/
theorem collatz_lt_of_even {n : ℕ} (h2 : 2 ≤ n) (he : n % 2 = 0) : collatz n < n := by
  rw [collatz_even he]
  omega

/-- `n` reaches 1 under iteration of the Collatz function.

`collatz^[k] n` is Mathlib's notation for the `k`-fold iterate of `collatz`
applied to `n`; `collatz^[0] n = n`, so `ReachesOne 1` holds trivially. -/
def ReachesOne (n : ℕ) : Prop :=
  ∃ k : ℕ, collatz^[k] n = 1

/-- Reaching 1 is preserved by prepending Collatz steps. -/
theorem reachesOne_of_iterate {n : ℕ} {k : ℕ} (h : ReachesOne (collatz^[k] n)) :
    ReachesOne n := by
  obtain ⟨j, hj⟩ := h
  exact ⟨j + k, by rw [Function.iterate_add_apply]; exact hj⟩

/-- If `n` reaches 1 in `k` steps, then `collatz^[j] n` reaches 1 for any `j ≤ k`. -/
theorem reachesOne_iterate_of_le {n : ℕ} {k j : ℕ} (hjk : j ≤ k)
    (h : collatz^[k] n = 1) : ReachesOne (collatz^[j] n) := by
  refine ⟨k - j, ?_⟩
  have hkj : (k - j) + j = k := by omega
  rw [← hkj, Function.iterate_add_apply] at h
  exact h

/-- 1 reaches 1 trivially. -/
theorem reachesOne_one : ReachesOne 1 :=
  ⟨0, rfl⟩

end Collatz

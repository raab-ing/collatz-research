import Mathlib
import CollatzVerify.Basic

/-!
# The descent framework

This file contains the *complete, fully verified* reduction of the Collatz
conjecture to its hard mathematical content:

> **Descent lemma.** Every `n > 1` eventually reaches a smaller value.

If you prove `collatz_descent` (or even just the odd case),
the theorems in this file turn it into a proof of the full conjecture —
no further work needed.

Nothing in this file uses `sorry` or any extra axiom.
-/

namespace Collatz

/-- One step of the even case already descends. -/
theorem descends_of_even {n : ℕ} (h2 : 2 ≤ n) (he : n % 2 = 0) :
    ∃ k : ℕ, 0 < k ∧ collatz^[k] n < n := by
  refine ⟨1, Nat.one_pos, ?_⟩
  simp only [Function.iterate_one]
  exact collatz_lt_of_even h2 he

/-- **Odd-to-general reduction.**
    If every odd `n > 1` descends, then every `n > 1` descends,
    because even numbers descend in a single halving step. -/
theorem descent_of_odd_descent
    (hodd : ∀ n : ℕ, n % 2 = 1 → 1 < n → ∃ k : ℕ, 0 < k ∧ collatz^[k] n < n) :
    ∀ n : ℕ, 1 < n → ∃ k : ℕ, 0 < k ∧ collatz^[k] n < n := by
  intro n hn
  by_cases he : n % 2 = 0
  · exact descends_of_even (by omega) he
  · exact hodd n (by omega) hn

/-- Auxiliary strong induction, encoded as ordinary induction on the bound `m`. -/
private theorem reachesOne_of_descent_aux
    (descent : ∀ n : ℕ, 1 < n → ∃ k : ℕ, 0 < k ∧ collatz^[k] n < n) :
    ∀ m n : ℕ, n < m → 0 < n → ReachesOne n := by
  intro m
  induction m with
  | zero =>
    intro n hlt _
    omega
  | succ m ih =>
    intro n hlt hn
    by_cases h1 : n = 1
    · subst h1
      exact reachesOne_one
    · have hgt : 1 < n := by omega
      obtain ⟨k, hk0, hdec⟩ := descent n hgt
      have hpos : 0 < collatz^[k] n := iterate_pos hn k
      have hm : collatz^[k] n < m := by omega
      exact reachesOne_of_iterate (ih _ hm hpos)

/-- **The main reduction.**
    The Collatz conjecture follows from the descent lemma.
    This theorem is fully proved; only `descent` is the open mathematical input. -/
theorem collatz_conjecture_of_descent
    (descent : ∀ n : ℕ, 1 < n → ∃ k : ℕ, 0 < k ∧ collatz^[k] n < n) :
    ∀ n : ℕ, 0 < n → ReachesOne n :=
  fun n hn => reachesOne_of_descent_aux descent (n + 1) n (by omega) hn

/-- **The full pipeline.**  Prove descent for odd numbers only;
    this theorem does everything else. -/
theorem collatz_conjecture_of_odd_descent
    (hodd : ∀ n : ℕ, n % 2 = 1 → 1 < n → ∃ k : ℕ, 0 < k ∧ collatz^[k] n < n) :
    ∀ n : ℕ, 0 < n → ReachesOne n :=
  collatz_conjecture_of_descent (descent_of_odd_descent hodd)

end Collatz

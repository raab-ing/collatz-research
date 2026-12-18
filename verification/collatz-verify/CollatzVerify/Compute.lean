import Mathlib
import CollatzVerify.Basic

/-!
# Verified computation

A boolean checker for individual trajectories, with a *proof of soundness*
connecting it to the mathematical statement.  This lets you verify finite
cases by computation and have the result count as a theorem.

Two computation engines are available:

* `decide` — pure kernel reduction.  Slow but maximally trusted.
* `native_decide` — compiled native code.  Fast, but the result additionally
  depends on the correctness of the Lean compiler (it adds the axiom
  `Lean.ofReduceBool` to the proof).  Use it for large finite checks at your
  own discretion; it is never needed for the main conjecture proof itself.
-/

namespace Collatz

/-- Bounded Collatz checker: `true` iff `n` reaches 1 within `fuel` steps. -/
def reachesWithin : ℕ → ℕ → Bool
  | 0, n => n == 1
  | fuel + 1, n => n == 1 || reachesWithin fuel (collatz n)

/-- **Soundness of the checker**: if it answers `true`, the mathematics agrees. -/
theorem reachesWithin_sound :
    ∀ {fuel n : ℕ}, reachesWithin fuel n = true →
      ∃ k : ℕ, k ≤ fuel ∧ collatz^[k] n = 1 := by
  intro fuel
  induction fuel with
  | zero =>
    intro n h
    simp only [reachesWithin, beq_iff_eq] at h
    subst h
    exact ⟨0, Nat.zero_le 0, rfl⟩
  | succ fuel ih =>
    intro n h
    simp only [reachesWithin] at h
    cases hb : (n == 1) with
    | true =>
      rw [beq_iff_eq] at hb
      subst hb
      exact ⟨0, Nat.zero_le _, rfl⟩
    | false =>
      have h' : reachesWithin fuel (collatz n) = true := by
        simp only [hb, Bool.false_or] at h
        exact h
      obtain ⟨k, hkle, hk⟩ := ih h'
      refine ⟨k + 1, by omega, ?_⟩
      rw [Function.iterate_succ_apply]
      exact hk

/-- The checker implies the mathematical predicate. -/
theorem reachesOne_of_reachesWithin {fuel n : ℕ} (h : reachesWithin fuel n = true) :
    ReachesOne n :=
  let ⟨k, _, hk⟩ := reachesWithin_sound h
  ⟨k, hk⟩

/-- Range checker: verifies every `n` in `[lo, lo + len)` within `fuel` steps each. -/
def checkRange (fuel lo : ℕ) : ℕ → Bool
  | 0 => true
  | len + 1 => reachesWithin fuel lo && checkRange fuel (lo + 1) len

/-- **Soundness of the range checker.** -/
theorem checkRange_sound {fuel lo : ℕ} :
    ∀ {len n : ℕ}, checkRange fuel lo len = true → lo ≤ n → n < lo + len → ReachesOne n := by
  intro len
  induction len generalizing lo with
  | zero =>
    intro n _ hlo hn
    omega
  | succ len ih =>
    intro n h hlo hn
    simp only [checkRange] at h
    rw [Bool.and_eq_true] at h
    obtain ⟨hfirst, hrest⟩ := h
    by_cases hEq : n = lo
    · subst hEq
      exact reachesOne_of_reachesWithin hfirst
    · exact ih hrest (by omega) (by omega)

end Collatz

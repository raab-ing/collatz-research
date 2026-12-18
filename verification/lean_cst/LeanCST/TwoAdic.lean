/-
Basic separatedness of ordinary integers in the 2-adic inverse limit.
-/

namespace Cst

/-- If every power of two divides an integer difference, that difference is zero.

This is the ordinary-integer uniqueness principle behind inverse-limit
parity-word realizers. -/
theorem eq_zero_of_forall_two_pow_dvd (z : Int)
    (h : ∀ L : Nat, (2 : Int) ^ L ∣ z) : z = 0 := by
  by_cases hz : z = 0
  · exact hz
  · exfalso
    let n : Nat := z.natAbs
    have hnpos : 0 < n := Int.natAbs_pos.mpr hz
    have hdvdint : (2 : Int) ^ n ∣ z := h n
    have hdvdnat : 2 ^ n ∣ n := by
      have hnn := (Int.natAbs_dvd_natAbs).mpr hdvdint
      simpa [n] using hnn
    have hle : 2 ^ n ≤ n := Nat.le_of_dvd hnpos hdvdnat
    have hlt : n < 2 ^ n := Nat.lt_two_pow_self
    omega

/-- Two ordinary integers compatible at every binary precision are equal. -/
theorem eq_of_forall_two_pow_dvd_sub (x y : Int)
    (h : ∀ L : Nat, (2 : Int) ^ L ∣ x - y) : x = y := by
  have hz : x - y = 0 := eq_zero_of_forall_two_pow_dvd (x - y) h
  omega

/-- A positive integer cannot satisfy a negative-coefficient affine fixed equation. -/
theorem no_positive_negative_fixed_point
    (x q delta : Int) (hx : 0 < x) (hq : 0 < q) (hd : delta < 0)
    (h : delta * x = q) : False := by
  have hprod : delta * x < 0 := Int.mul_neg_of_neg_of_pos hd hx
  omega

end Cst

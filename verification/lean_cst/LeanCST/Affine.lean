/-
Dependency-free exact algebra for accelerated Collatz parity blocks.
This file is intentionally small: no unproved arithmetic input is assumed.
-/

namespace Cst

/-- Exact descent-margin algebra for one affine parity block.

If `2^k y = 3^d x + q`, then the signed descent margin is exactly
`2^k (y-x) = q - (2^k-3^d)x`. -/
theorem affine_margin_identity
    (x y q : Int) (d k : Nat)
    (h : (2 : Int) ^ k * y = (3 : Int) ^ d * x + q) :
    (2 : Int) ^ k * (y - x) = q - ((2 : Int) ^ k - (3 : Int) ^ d) * x := by
  calc
    (2 : Int) ^ k * (y - x)
        = (2 : Int) ^ k * y - (2 : Int) ^ k * x := Int.mul_sub _ _ _
    _ = ((3 : Int) ^ d * x + q) - (2 : Int) ^ k * x := by rw [h]
    _ = q - ((2 : Int) ^ k - (3 : Int) ^ d) * x := by
      have hsub :
          ((2 : Int) ^ k - (3 : Int) ^ d) * x
            = (2 : Int) ^ k * x - (3 : Int) ^ d * x :=
        Int.sub_mul _ _ _
      omega

/-- The exact realizer-floor criterion in affine form.

Given the affine identity, descent is equivalent to strict negativity of the
scaled margin numerator.  This is the algebraic nucleus of the
minimum-realizer obstruction. -/
theorem descent_iff_margin_positive
    (x y q : Int) (d k : Nat)
    (h : (2 : Int) ^ k * y = (3 : Int) ^ d * x + q) :
    y - x < 0 ↔ q - ((2 : Int) ^ k - (3 : Int) ^ d) * x < 0 := by
  have hm := affine_margin_identity x y q d k h
  have hmod : 0 < (2 : Int) ^ k := Int.pow_pos (show 0 < (2 : Int) by decide)
  constructor
  · intro hy
    have hprod : (2 : Int) ^ k * (y - x) < 0 :=
      Int.mul_neg_of_pos_of_neg hmod hy
    omega
  · intro hq
    have hprod : (2 : Int) ^ k * (y - x) < 0 := by omega
    exact Int.neg_of_mul_neg_right hprod hmod

end Cst

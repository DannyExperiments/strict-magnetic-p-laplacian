import Std

theorem vanishingHessianDiagonal (a b c : Int)
    (zeroSquaredNorm : a*a + b*b + c*c = 0) : a + c = 0 := by
  have aNonneg : 0 ≤ a*a := by simpa [Int.pow_succ] using Int.sq_nonneg a
  have bNonneg : 0 ≤ b*b := by simpa [Int.pow_succ] using Int.sq_nonneg b
  have cNonneg : 0 ≤ c*c := by simpa [Int.pow_succ] using Int.sq_nonneg c
  have aSquare : a*a = 0 := by omega
  have cSquare : c*c = 0 := by omega
  rcases Int.mul_eq_zero.mp aSquare with ha | ha <;>
    rcases Int.mul_eq_zero.mp cSquare with hc | hc <;> omega

theorem noNonzeroTraceAtZeroHessian (a b c field : Int)
    (zeroSquaredNorm : a*a + b*b + c*c = 0) (trace : a + c = -field)
    (nonzero : field ≠ 0) : False := by
  have := vanishingHessianDiagonal a b c zeroSquaredNorm
  omega

#print axioms noNonzeroTraceAtZeroHessian

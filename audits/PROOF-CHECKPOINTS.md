# Verification notes

- Check the curl and chiral signs separately: on a real Gaussian in the positive symmetric gauge, \(D_1-iD_2\) annihilates the function. The current integrates to zero for compact supports.
- The exact defect splits into two pointwise nonnegative terms. Vanishing \(H\) at positive modulus imposes the extra magnitude equation only when \(p>2\).
- The sequence is normalized on one bounded square without a boundary condition; no assumption about total mass localization on the plane enters. Positivity of the limiting modulus is required only on some strictly interior disk.
- Strong magnetic gradient convergence on a smaller disk follows from the first-order elliptic estimate; naive weak lower semicontinuity of \(H\) is not used.
- The Bochner identity contradicts the simultaneous constant squared gradient and nonzero constant Laplacian on that disk. The gap is uniform over all integer tiles by magnetic translation, yielding strictness for the global infimum.
- This is a complete analytic proof of the indexed yes/no problem. No numerical certificate, explicit value of the improved constant, or Lean formalization is asserted.


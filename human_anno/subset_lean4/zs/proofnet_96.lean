import Mathlib.Algebra.Group.Defs

variable {G : Type*} [Group G] (x y : G)

theorem comm_iff_conj_eq_iff_commutator_one :
  x * y = y * x ↔ y⁻¹ * x * y = x ↔ x⁻¹ * y⁻¹ * x * y = 1 :=
sorry

import Mathlib.GroupTheory.Sylow

variable {G : Type*} [Group G]
variables {p q r : ℕ} [hp : Fact (Nat.Prime p)] [hq : Fact (Nat.Prime q)] [hr : Fact (Nat.Prime r)]
variable (hord : Fintype.card G = p * q * r)
variable (hpq : p < q) (hqr : q < r)

theorem exists_normal_sylow_of_order_pqr :
  ∃ s : {x // x = p ∨ x = q ∨ x = r}, (Sylow x G).nonempty ∧ (Sylow x G).some.normal :=
sorry

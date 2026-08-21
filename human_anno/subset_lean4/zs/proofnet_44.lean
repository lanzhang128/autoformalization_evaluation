import Mathlib.GroupTheory.OrderOfElement
import Mathlib.GroupTheory.Sylow

theorem group_of_order_p2_has_normal_subgroup_p {G : Type*} [Group G] {p : ℕ} [hp : Fact (Nat.Prime p)]
  (hG : Fintype.card G = p ^ 2) :
  ∃ (H : Subgroup G), Fintype.card H = p ∧ H.Normal :=
sorry

import Mathlib.GroupTheory.Index

variable {G : Type*} [Group G] (H K : Subgroup G) (hHK : H ≤ K)

theorem index_mul_index_eq_index (hHK : H ≤ K) : 
  Subgroup.index H * Subgroup.index K = Subgroup.index H :=
sorry

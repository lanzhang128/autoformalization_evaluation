import GroupTheory.Subgroup.Basic

variable {G : Type*} [Group G] (H : Subgroup G)

theorem subgroup_generated_by_nonidentity : H = Subgroup.closure (H \ {1}) :=
sorry

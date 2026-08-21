import Mathlib.Topology.Bases
import Mathlib.Topology.Separation
import Mathlib.Topology.CompactOpen

variable {X : Type*} [TopologicalSpace X]

theorem locally_compact_Hausdorff_nhds
  (x : X) (hT2 : T2Space X) (h : LocallyCompactSpace X)
  (U : Set X) (hxU : x ∈ U) (hU : IsOpen U) :
  ∃ (V : Set X), x ∈ V ∧ IsOpen V ∧ (closure V).Compact ∧ closure V ⊆ U :=
sorry

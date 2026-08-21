import Mathlib.Topology.Basic
import Mathlib.Topology.ContinuousFunction.Basic
import Mathlib.Topology.SubsetProperties

open Set

variable {E : Type*} [TopologicalSpace E]
variable {F : Type*} [TopologicalSpace F]

def graph (f : E → F) (E' : Set E) : Set (E × F) := {p | ∃ x ∈ E', p = (x, f x)}

theorem continuous_iff_graph_compact
  {E : Type*} [TopologicalSpace E] [CompactSpace E]
  {f : E → ℝ} :
  ContinuousOn f univ ↔ IsCompact (graph f univ) :=
sorry

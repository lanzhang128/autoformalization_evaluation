import Mathlib.Topology.Sequences

theorem abs_convergent_of_convergent {α : Type*} [LinearOrderedField α] [TopologicalSpace α] [OrderTopology α]
  (s : ℕ → α) (a : α) (h : Filter.Tendsto s Filter.atTop (nhds a)) :
  Filter.Tendsto (fun n => |s n|) Filter.atTop (nhds |a|) :=
sorry

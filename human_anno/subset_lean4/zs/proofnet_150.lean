import Mathlib.Topology.Basic
import Mathlib.Topology.Connected

open Set

theorem connected_prod_diff_proper_subsets
  {X Y : Type*} [TopologicalSpace X] [TopologicalSpace Y]
  {A : Set X} {B : Set Y}
  (hA : A ⊂ univ) (hB : B ⊂ univ)
  (hX : IsConnected (univ : Set X)) (hY : IsConnected (univ : Set Y)) :
  IsConnected ((univ : Set (X × Y)) \ (A ×ˢ B)) :=
sorry

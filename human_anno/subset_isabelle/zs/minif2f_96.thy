theory isabelle_96
imports Main
begin

definition N :: "nat set" where
  "N = {n. n > 0}"

theorem exists_strictly_increasing_function:
  "∃f. (∀n∈N. f n ∈ N) ∧
       (∀m n. m ∈ N ⟶ n ∈ N ⟶ m < n ⟶ f m < f n) ∧
       f 1 = 2 ∧
       (∀n∈N. f (f n) = f n + n)"
  sorry

end
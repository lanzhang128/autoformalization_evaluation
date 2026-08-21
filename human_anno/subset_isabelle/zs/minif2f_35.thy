theory isabelle_35
imports Main
begin

definition seq :: "nat ⇒ nat" where
  "seq n = (if n = 1 then 4 else if n = 2 then 7 else (seq (n - 1) + seq (n - 2)) mod 10)"

definition S :: "nat ⇒ nat" where
  "S n = (∑i∈{1..n}. seq i)"

lemma smallest_n_for_Sn_gt_10000:
  "S 1998 ≤ 10000 ∧ S 1999 > 10000 ∧ (∀n<1999. S n ≤ 10000)"
  sorry

end
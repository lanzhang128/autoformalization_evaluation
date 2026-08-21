theory isabelle_6
imports Main
begin

lemma largest_n_unique_k:
  "let S = {n::nat. n > 0 \<and> (\<exists>!k::nat. (8/15) < (n / (n + k)) \<and> (n / (n + k)) < (7/13))} in
    Max S = 112"
  sorry

end
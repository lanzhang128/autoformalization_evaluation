theory isabelle_92
imports Main
begin

lemma no_such_function:
  "\<not> (\<exists>f :: nat \<Rightarrow> nat. \<forall>n. f (f n) = n + 1987)"
  sorry

end
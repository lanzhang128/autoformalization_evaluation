theory isabelle_61
imports Complex_Main
begin

lemma exists_integers_a_b_c:
  "\<exists>a b c::nat. a > 1 \<and> b > 1 \<and> c > 1 \<and>
    (\<forall>N::real. N \<noteq> 1 \<longrightarrow>
      root a (N * root b (N * root c N)) = root 36 (N powr 25)) \<and>
    b = 3"
  sorry

end
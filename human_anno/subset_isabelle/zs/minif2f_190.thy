theory isabelle_190
imports Main
begin

lemma cakewalk_final_step:
  "let n = 11; total_steps = 139 in ((1 + (total_steps - 1)) mod n) + 1 = 7"
  by (simp add: Let_def)

end
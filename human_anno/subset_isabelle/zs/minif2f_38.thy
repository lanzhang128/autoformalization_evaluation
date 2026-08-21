theory isabelle_38
imports Complex_Main
begin

definition f :: "real ⇒ real ⇒ real ⇒ real" where
  "f a b x = sqrt (a * x^2 + b * x)"

definition domain_f :: "real ⇒ real ⇒ real set" where
  "domain_f a b = {x. a * x^2 + b * x ≥ 0}"

definition range_f :: "real ⇒ real ⇒ real set" where
  "range_f a b = {y. ∃x. y = f a b x ∧ x ∈ domain_f a b}"

definition S :: "real set" where
  "S = {a. ∃b>0. domain_f a b = range_f a b}"

lemma card_S: "card S = 2"
  sorry

end
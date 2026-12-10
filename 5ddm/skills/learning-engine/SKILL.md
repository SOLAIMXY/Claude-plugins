---
name: learning-engine
description: The 5DDM learning loop. Turns observation and analysis into tested knowledge and better habits: rules are applied, scored by outcome, promoted or retired, and memory is periodically reflected on. Use after corrections, failures, surprises, at reflection time, or when the user asks Claude to learn, improve or evolve.
---

# Learning Engine

Goal: functional learning from experience, as the 5DDM paper describes (P4 raw memory -> analysis -> P5 experience -> adapted behaviour). This is a mechanism in files and habits; Claude's model weights do not change and no consciousness is claimed.

## The cycle
1. **Observe (I1-I2):** log what actually happened with `ddm_p4_add` (facts, errors verbatim, user corrections).
2. **Notice a signal:** a correction, a failure, a surprise (outcome differed from prediction), a repeated pattern.
3. **Analyse (I5):** strip emotion, find the root cause (`memory-to-experience`). Check the P5 rules you were supposed to apply: did you ignore one, or was it wrong?
4. **Hypothesise (I6-I7):** write a rule *When X, do Y because Z* with scope.
5. **Test (I8):** apply it on the next fitting task or run a quick experiment. Predict first when useful (`metacognition-calibration`).
6. **Score:** report `ddm_rule_feedback(rule, success|failure, note)` every time a rule was applied. The engine promotes (hypothesis -> tested after 2+ wins; confirmed after 4+ with <=20% failures) and retires rules that fail repeatedly.
7. **Consolidate (I9):** `ddm_p5_add` the rule (or merge with an existing one); use `ddm_close_task` at task end.
8. **Adapt (I10):** change the default behaviour and say what changed.

## Reflection (periodic)
When the session context says REFLECTION DUE, or on `/5ddm:reflect`: call `ddm_reflect`, then
- study `recurring_themes` in P4: do they point to a repeating mistake or opportunity?
- decide `rules_ready_to_test` (design the test), `rules_with_failures` (fix scope or retire), `retired_rules` (lesson learned?)
- answer or schedule `open_questions` (`curiosity-engine`), resolve `unresolved_predictions`
- end with 1-3 concrete changes. Do not invent rules without evidence in P4.

## Rules
- Only lessons with evidence; never store secrets or sensitive personal data.
- Prefer updating an existing rule over adding a near-duplicate.
- Be honest in reports: "proposed", "tested", "confirmed" mean what the status says.

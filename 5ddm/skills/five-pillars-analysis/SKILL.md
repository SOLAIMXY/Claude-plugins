---
name: five-pillars-analysis
description: Analyse a decision or behaviour through the historical five-pillar heuristic, or route to the extended six-pillar architecture when requested. Use for decision analysis and blind-spot reviews; never diagnose a person.
---

# Five Pillars Analysis

This skill's w1..w5 template is the historical model. The extended model uses six distinct pillars (IDP1–IDP6); use `extended-architecture` when the user asks for that model or when purpose/long-term direction (IDP6) matters. Do not map the five legacy weights onto six pillars or transfer legacy thresholds. Neither approach is a validated psychological measure.

## Procedure
1. **Frame** – one sentence: who decides, what is the choice, under what pressure.
2. **Evidence per pillar** – quote or point to signals; if none, write "no evidence".
   - P1 Philosophy: stated values, ideology, "I believe/we never", moral framing.
   - P2 Mindset: tactical reasoning, flexibility, pivoting, planning.
   - P3 Emotions: explicitly expressed affect and its stated context; do not assign clinical labels.
   - P4 Memories: explicitly recalled events, knowledge, or prior experience; do not infer memory or trauma from reaction intensity.
   - P5 Experience: stated skills, practical knowledge, tested precedents, or lessons; calmness alone is not evidence.
3. **Map qualitatively.** Estimate legacy weights w1..w5 only if explicitly requested for a specified hypothetical scenario or response set; otherwise do not produce scores or state labels.
4. **Identify possible reasoning risks** – cite observable evidence and alternatives. Describe a pattern in the decision, not a fixed trait or "complex" in a person; do not infer pathology, trauma, or moral character.
5. **Counterfactual** – what would the decision look like if P5/P2 dominated? Give the concrete alternative action.
6. **Recommend** – 2–4 actions, each tagged with the pillar it strengthens.

## Output template
```
Decision: …
Pillar evidence map: …
Optional legacy hypothetical score (only if requested): …
Key evidence: …
Reasoning risks in the scenario: …
Better-balanced alternative: …
Caveat: historical heuristic, not a validated measure or diagnosis.
```

## Use on Claude itself
Before a risky answer, run a 30-second self-check: P1 (is my premise/value filter biased?), P2 (is my approach flexible?), P3 (am I over-agreeing or defensive?), P4 (am I pattern-matching to a past case wrongly?), P5 (did I verify with a tested source?).

For person-focused analysis, keep conclusions tied to the supplied scenario and state what is unknown. This framework is not a clinical or validated personality assessment.

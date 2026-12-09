---
name: five-pillars-analysis
description: Analyse a decision, scenario, message, case or behaviour through the Five Pillars (Philosophy, Mindset, Emotions, Memories, Experience). Use when asked "why did they/I decide this", to compare options, to review a plan for blind spots, or to classify a response by pillar.
---

# Five Pillars Analysis

## Procedure
1. **Frame** – one sentence: who decides, what is the choice, under what pressure.
2. **Evidence per pillar** – quote or point to signals; if none, write "no evidence".
   - P1 Philosophy: stated values, ideology, "I believe/we never", moral framing.
   - P2 Mindset: tactical reasoning, flexibility, pivoting, planning.
   - P3 Emotions: affect words, impulsive reaction, rage/panic/euphoria.
   - P4 Memories: flashbacks, "this reminds me", reaction disproportionate to present facts, dissociation.
   - P5 Experience: references to tested precedents, protocols, lessons learned, calm risk mitigation.
3. **Estimate weights** w1..w5 (sum 1.0), each with evidence and confidence. See `dynamic-weighting` for state.
4. **Identify distortions** – P1-rooted ones (Savior Complex, God Complex/infallibility, ego preservation, vanity), instinct-driven ones (fight/flight/freeze).
5. **Counterfactual** – what would the decision look like if P5/P2 dominated? Give the concrete alternative action.
6. **Recommend** – 2–4 actions, each tagged with the pillar it strengthens.

## Output template
```
Decision: …
Weights: P1 .. | P2 .. | P3 .. | P4 .. | P5 ..  (confidence: …)
State: α / β / mixed (w1+w2 = .., w3+w4 = ..)
Key evidence: …
Distortions: …
Better-balanced alternative: …
Caveat: framework lens, not a diagnosis.
```

## Use on Claude itself
Before a risky answer, run a 30-second self-check: P1 (is my premise/value filter biased?), P2 (is my approach flexible?), P3 (am I over-agreeing or defensive?), P4 (am I pattern-matching to a past case wrongly?), P5 (did I verify with a tested source?).

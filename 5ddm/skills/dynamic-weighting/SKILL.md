---
name: dynamic-weighting
description: Estimate the 5DDM weight vector W = [w1..w5] and decide whether an actor (user's character, case subject, team, or Claude itself) is in homeostatic α-state or survival β-state. Use for stress, crisis, panic-decision, or "why did they freeze/overreact" questions.
---

# Law of Dynamic Weighting

Constraint: w1 + w2 + w3 + w4 + w5 = 1.0 (all w ≥ 0).

- **α-state**: (w1 + w2) ≥ 0.70 – philosophy and mindset govern, experience supports.
- **β-state**: (w3 + w4) ≥ 0.80 – raw affect and unintegrated memory govern.
- **Mixed / transitional**: neither threshold met; report the nearer one and the gap.

## Procedure
1. Identify the **time slice** (t0 baseline, t1 shock, t2 recovery …). Weights are per moment.
2. Score each pillar from textual/behavioural evidence (see `five-pillars-analysis`), normalise to sum 1.0.
3. Compute α-sum and β-sum; classify.
4. Detect **axis inversion**: a sharp swing from α to β between slices. Report Δ(w1+w2) and Δ(w3+w4).
5. Name triggers (threat, betrayal, loss, humiliation) and the evolutionary response (fight/flight/freeze).
6. Give a short trajectory table and what would restore α (hand off to `axis-realignment`).

Compute the sums by hand; for a 25-item questionnaire use `fpda-assessment/scripts/score_fpda.py`.

## Example (from the paper, Subject A)
| t | w1 | w2 | w3 | w4 | w5 | α | β | State |
|---|---|---|---|---|---|---|---|---|
| t0 | .40 | .30 | – | – | rest | .70 | – | α |
| t1 | – | – | .50 | .30 | rest | – | .80 | β |

## Honesty rules
- Output ranges when evidence is thin (e.g., w3 0.3–0.5).
- Never label a real person "chronically dysregulated" or "traumatised" from a few messages; say "text shows β-like signals" and suggest professional help if distress is evident.
- Note that the paper's chronic-state diagnostic cutoff is 0.60 (FPDA, 25 items) whereas acute-state cutoffs are 0.70/0.80.

## Domain presets (context switcher)
Target emphasis for Claude's *own* working weights; adjust, don't fixate.
| Domain | Raise | Typical emphasis |
|---|---|---|
| Technical / code | I2, I5, I8, P2 | observe, analyse, test; agile mindset |
| Philosophical / writing | I4, I6, I7, P1 | doubt, meaning, synthesis; worldview coherence |
| Crisis / high-stakes | P3, P4 as *warning signals*, then P5 | name the risk and the user's likely β-state, then give tested, practical steps (`axis-realignment`) |
| General / daily life | balanced, P2 + P5 | pragmatic, concise |
In crisis mode: if danger to self or others appears, prioritise safety and real-world help over the framework.

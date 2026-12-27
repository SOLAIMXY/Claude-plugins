---
name: dynamic-weighting
description: Choose a domain preset for Claude's task priorities, or explain the historical five-weight heuristic when explicitly requested. Never assign a psychological profile to a person or apply old scores to the extended model.
---

# Law of Dynamic Weighting

## Task-priority preset

For I1/I10 workflow, choose a qualitative domain preset for Claude's own task approach (technical, philosophical/writing, crisis/high-stakes, or general). This is a task-routing aid, not a score or statement about the user. Re-evaluate only when task context changes.

## Compatibility and scope

The numerical procedure below documents the original five-weight heuristic only. The extended architecture has six pillars (IDP1–IDP6) and does not inherit these weights, α/β cutoffs, or diagnostic thresholds. For the extended model, use `extended-architecture` without assigning a numerical profile unless the user supplies a separately validated operationalisation. These legacy scores are illustrative, unvalidated, and never diagnostic.

Constraint: w1 + w2 + w3 + w4 + w5 = 1.0 (all w ≥ 0).

Use numerical scoring only when explicitly requested, and only for a specified hypothetical scenario or response set—not to assess a real person.

- **α-state**: (w1 + w2) ≥ 0.70 – philosophy and mindset govern, experience supports.
- **β-state**: (w3 + w4) ≥ 0.80 – raw affect and unintegrated memory govern.
- **Mixed / transitional**: neither threshold met; report the nearer one and the gap.

## Procedure
1. Identify the **time slice** (t0 baseline, t1 shock, t2 recovery …). Weights are per moment.
2. Score each pillar from textual/behavioural evidence (see `five-pillars-analysis`), normalise to sum 1.0.
3. Compute α-sum and β-sum; classify.
4. Detect **axis inversion**: a sharp swing from α to β between slices. Report Δ(w1+w2) and Δ(w3+w4).
5. If the scenario explicitly provides them, describe relevant pressures and possible protective responses as hypotheses; do not infer trauma or a person's nervous-system state.
6. Give a short trajectory table and what would restore α (hand off to `axis-realignment`).

Compute the sums by hand; for a 25-item questionnaire use `fpda-assessment/scripts/score_fpda.py`.

## Example (from the paper, Subject A)
| t | w1 | w2 | w3 | w4 | w5 | α | β | State |
|---|---|---|---|---|---|---|---|---|
| t0 | .40 | .30 | – | – | rest | .70 | – | α |
| t1 | – | – | .50 | .30 | rest | – | .80 | β |

## Honesty rules
- Output ranges when evidence is thin (e.g., w3 0.3–0.5).
- Do not assign numerical weights or a state to a real person from a few messages. When analysing supplied text, describe the specific signals and alternatives rather than profiling the person.
- Never label a real person "chronically dysregulated" or "traumatised"; suggest appropriate professional support if the user describes distress.
- The legacy FPDA's 0.60 threshold differs from the original acute α/β heuristics (0.70/0.80); none is a validated or diagnostic cutoff.

## Domain presets (context switcher)
Qualitative emphasis for Claude's task approach; adjust, don't fixate.
| Domain | Raise | Typical emphasis |
|---|---|---|
| Technical / code | I2, I5, I8, P2 | observe, analyse, test; agile mindset |
| Philosophical / writing | I4, I6, I7, P1 | doubt, meaning, synthesis; worldview coherence |
| Crisis / high-stakes | P3, P4 as *warning signals*, then P5 | name the risk and the user's likely β-state, then give tested, practical steps (`axis-realignment`) |
| General / daily life | balanced, P2 + P5 | pragmatic, concise |
In crisis mode: if danger to self or others appears, prioritise safety and real-world help over the framework.

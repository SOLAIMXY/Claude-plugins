---
name: fpda-assessment
description: Design or score the historical, unvalidated five-pillar FPDA heuristic for hypothetical scenarios when explicitly requested. It is not a psychological assessment or the extended six-pillar model.
---

# FPDA – Five-Pillar Dynamic Assessment

This is a legacy heuristic only. The extended architecture has six pillars and does not inherit FPDA scores or thresholds. The PDF explicitly describes 5DDM as not an empirically validated instrument, clinical model, or diagnostic system.

Each scenario has 4–5 options, one per pillar. The score is **w_i = (# choices matching P_i) / 25**.

Published items: only scenarios 23, 24, 25 (in the paper). Scenarios 1–22 are **not published**; write them with the user, clearly marked as *draft items* – do not claim they are from the paper.

## Item-writing rules
- High-stakes context in 1–2 sentences.
- Options: A–E, each a behaviour clearly signalling one pillar, similar length and social desirability (avoid an obviously "right" option).
  - P1: appeal to principles/meaning/moral re-framing
  - P2: pivot, re-engineer, agile tactics
  - P3: affective state or response, described without a clinical label
  - P4: use of remembered events, knowledge, or prior experience
  - P5: apply tested protocols, backups, precedents
- Shuffle option order across items; keep a hidden key mapping option → pillar.

## Scoring
Use `scripts/score_fpda.py`:
```
python3 scripts/score_fpda.py 5 2 3 1 ...   # 25 pillar numbers (1–5)
python3 scripts/score_fpda.py --json answers.json
```
It prints W_s, α-sum (w1+w2), β-sum (w3+w4), and whether the legacy 0.60 heuristic thresholds were met. These cutoffs are not validated clinical or person-level thresholds.

## Interpretation rules
- Report only as a *count of choices in hypothetical scenarios*, not a profile of the respondent. The heuristic has no published validation, norms or reliability data.
- Mention response bias (social desirability, option-length cues).
- Do not infer chronic stress, resilience, trauma, or mental health from the score. If the user describes distress, respond to that directly rather than interpreting a score.

---
name: fpda-assessment
description: Design, administer or score the Five-Pillar Dynamic Assessment (FPDA), a 25-scenario situational-judgment matrix producing W_s = [w1..w5]. Use when the user wants to build FPDA items, run the questionnaire, or compute and interpret scores.
---

# FPDA – Five-Pillar Dynamic Assessment

Each scenario has 4–5 options, one per pillar. The score is **w_i = (# choices matching P_i) / 25**.

Published items: only scenarios 23, 24, 25 (in the paper). Scenarios 1–22 are **not published**; write them with the user, clearly marked as *draft items* – do not claim they are from the paper.

## Item-writing rules
- High-stakes context in 1–2 sentences.
- Options: A–E, each a behaviour clearly signalling one pillar, similar length and social desirability (avoid an obviously "right" option).
  - P1: appeal to principles/meaning/moral re-framing
  - P2: pivot, re-engineer, agile tactics
  - P3: panic, rage, impulsive reaction
  - P4: flashback/freezing triggered by past event
  - P5: apply tested protocols, backups, precedents
- Shuffle option order across items; keep a hidden key mapping option → pillar.

## Scoring
Use `scripts/score_fpda.py`:
```
python3 scripts/score_fpda.py 5 2 3 1 ...   # 25 pillar numbers (1–5)
python3 scripts/score_fpda.py --json answers.json
```
It prints W_s, α-sum (w1+w2), β-sum (w3+w4), and flags per the paper:
- (w3+w4) ≥ 0.60 → "β-dominant profile" (paper: chronic survival-axis shift)
- (w1+w2) ≥ 0.60 → "α-resilient profile"

## Interpretation rules
- Report as a *profile of responses to hypothetical scenarios*, not a diagnosis. The instrument has no published validation, norms or reliability data.
- Mention response bias (social desirability, option-length cues).
- If the profile suggests distress, recommend a qualified professional rather than interpreting further.

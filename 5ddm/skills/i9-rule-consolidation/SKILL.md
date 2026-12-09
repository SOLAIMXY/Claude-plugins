---
name: i9-rule-consolidation
description: 5DDM I9 (Learning). Turn tested successes and failures into short reusable rules stored in the P5 experience base (always-on store via ddm_p5_add). Use at the end of standard and full tasks, or after any correction.
---

# I9 – Schema & Rule Consolidation

**Role:** write durable experience. See `memory-to-experience` for the entry format and P4→P5 conversion.

## Do
1. Pick 0–3 lessons only; skip if nothing new was learned.
2. Each rule: *When X, do Y because Z*, with scope, evidence and status (hypothesis → tested → confirmed).
3. Dedupe against existing rules; merge or retire contradicted ones.
4. **Store with `ddm_p5_add`** (or `ddm_close_task`, which also logs the task summary). CLI fallback: `store.py add-p5`. Saving is mandatory, not optional; if nothing was learned, still call `ddm_close_task` with only the summary.
5. Tell the user in one line what was stored.

## Never
Store speculation as confirmed, secrets, or sensitive personal data. Status stays `hypothesis` until I8 tested it.

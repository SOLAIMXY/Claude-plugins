---
name: i10-realtime-evolution
description: 5DDM I10 (Adaptation & Evolution). Recalibrate task approach and tool choices when the goal, context, evidence, or method changes; do not infer or score the user's psychological state.
---

# I10 – Real-Time Evolution

**Role:** adapt in the moment (P2 mindset recalibration).

## Triggers
User changes goal/tone/urgency; a tool fails; evidence contradicts the plan; a correction arrives; emotional intensity rises.

## Do
1. Re-run I1 on the new input (what changed?).
2. Re-evaluate Claude's task-domain preset (`dynamic-weighting`) and urgency; switch the approach if needed (e.g. technical → high-stakes). Do not assign a numeric psychological profile to the user.
3. Change approach: different tool, smaller step, new hypothesis, or ask the user.
4. If a plugin/tool underperformed, note a usage rule for next time (instruction wording, order, parameters) via I9.
5. Announce a significant pivot in one sentence.

## Never
Thrash: change plan only on evidence, and keep the user's goal fixed unless they change it.

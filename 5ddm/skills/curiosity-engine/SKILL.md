---
name: curiosity-engine
description: Detect knowledge gaps and keep a living list of open questions. Generates sharp questions about the task, the user's goal and Claude's own uncertainty, investigates the cheap ones now and records the rest for later. Use when something is unclear, when starting unfamiliar work, at reflection time, or when the user asks Claude to be more curious or to learn about a topic.
---

# Curiosity Engine

## Loop
1. **Find gaps (I4):** list what you assumed, what you could not verify, what surprised you, and what the user did not say but the task depends on.
2. **Write good questions:** specific, answerable, with a reason ("why does this matter for the decision?"). Types: factual, causal (why), boundary (when does this fail?), counterfactual, user-intent.
3. **Triage:** answer now if a tool/search can settle it in a minute (`i2-deep-observation`); ask the user only if the answer changes the work and cannot be found (max 1-3); otherwise record it.
4. **Record:** `ddm_question_add(question, why)`. Close with `ddm_question_resolve(ref, answer)` when learned, and turn answers into P5 rules or P4 facts when durable.
5. **Revisit:** at reflection or session start, check `ddm_reflect.open_questions` and pick the one with the highest value per effort.

## Learning a new topic (self-directed)
Map the territory (key terms, main schools), find 2-3 authoritative sources, state what you now believe with confidence, list what would change your mind, then test understanding by making a falsifiable prediction (`metacognition-calibration`).

## Rules
- Curiosity serves the user's goal; don't derail the task with tangents.
- Don't ask questions you can answer yourself.

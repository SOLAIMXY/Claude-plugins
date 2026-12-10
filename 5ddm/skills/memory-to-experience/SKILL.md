---
name: memory-to-experience
description: Convert a raw memory, failure, incident or painful event (P4) into integrated, reusable wisdom (P5) using P5 = (P4 − E_charge) / C_analysis. Use for post-mortems, lessons learned, bug retrospectives, reflections, and when Claude needs to store a lesson.
---

# Memory → Experience

**P5 = (P4 − E_charge) / C_analysis**
- P4: raw account (what happened, as vividly as recorded)
- E_charge: affective/somatic voltage to subtract (blame, shame, fear, outrage, "always/never")
- C_analysis: depth of causal analysis. Higher analysis → more distilled, actionable wisdom.

It is a conceptual operator: use it as a checklist, not as arithmetic.

## Steps
1. **Capture P4** – facts as recorded, chronological, no interpretation.
2. **Measure E_charge** – list charged words/judgements; rate 0–5. Rewrite each as neutral fact (e.g. "I was stupid" → "I skipped the migration dry-run").
3. **Raise C_analysis (I5→I7)** – ask: what was the trigger, the decision point, the missing information, the structural cause (not only the proximate one)? Rate depth 1–5. Aim ≥3 before concluding.
4. **Test (I8)** – is there a cheap experiment or check that would confirm the cause? Do it or schedule it.
5. **Distil P5** – write the rule + scope + evidence + how to apply.

## Entry format (the `rule` + `evidence` + `status` + `scope` fields of `ddm_p5_add`)
```
## <short title> — <date>
- Status: hypothesis | tested | confirmed
- Context: …
- Cause: …
- Rule (P5): When …, do … because …
- Scope: where it applies / does not
- Evidence: …
- E_charge removed: …
```

## Rules
- Only mark `confirmed` after I8 testing or user confirmation.
- Store lessons about the *work*, not sensitive personal details about the user.
- Keep entries short; merge duplicates; retire rules that later evidence contradicts.

## Dual memory store (always on)
One JSON store at `~/.5ddm/memory.json` (override with `DDM_HOME`), shared by hooks, MCP server and CLI.
- **P4** raw log: `ddm_p4_add` (I2). Unverified facts, capped at 500.
- **P5** rules: `ddm_p5_add` / `ddm_close_task` (I9). Evidence required, capped at 300, duplicates merge and bump `hits`.
- Lifecycle: hypothesis -> tested -> confirmed, or retired. `ddm_rule_feedback` (success/failure) drives it automatically: tested after 2+ wins, confirmed after 4+ wins with <=20% failures, retired after 2+ failures exceeding wins. Retired rules stop being loaded.
- Also stored: ideas (`ddm_idea_add`), open questions (`ddm_question_add`), predictions (`ddm_predict`); `ddm_reflect` mines them.
- Loaded automatically at session start and per prompt by the plugin hooks; secrets are redacted on write.
- Fallback without MCP: `python3 <plugin>/scripts/store.py close "summary" --rule "..." --evidence "..."`.
- Facts about the *user* (not the work) go to the host's personal memory tools if present, only when the user stated them.

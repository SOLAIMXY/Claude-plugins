---
name: memory-to-experience
description: Convert a raw memory, failure, incident or painful event (P4) into integrated, reusable wisdom (P5) using P5 = (P4 − E_charge) / C_analysis. Use for post-mortems, lessons learned, bug retrospectives, reflections, and when Claude needs to store a lesson.
---

# Memory → Experience

**P5 = (P4 − E_charge) / C_analysis**
- P4: remembered representations of events, knowledge, and affect; recall is selective and reconstructive.
- E_charge: a prompt to notice emotional information and its effects, not a quantity to erase.
- C_analysis: reflective examination of context, causes, alternatives, and consequences.

This historical formula is a conceptual metaphor, not arithmetic or a validated account of memory. Experience (extended IDP5) can include practical skill, context, feedback, and emotion; it is not simply memory with affect removed.

## Steps
1. **Capture the account** – distinguish what was observed, remembered, inferred, and not known; preserve relevant context.
2. **Notice affect** – note emotions and bodily responses when relevant, without treating them as noise or assuming they invalidate the account.
3. **Examine causes and meaning (I5→I7)** – ask about context, decision points, missing information, structural causes, and plausible alternatives. Do not claim a cause from temporal sequence alone.
4. **Test (I8)** – is there a cheap experiment or check that would confirm the cause? Do it or schedule it.
5. **Distil a practical lesson** – write a provisional rule, its scope, evidence, and how to apply; retain uncertainty and emotional/contextual information that matters.

## Entry format (the `rule` + `evidence` + `status` + `scope` fields of `ddm_p5_add`)
```
## <short title> — <date>
- Status: hypothesis | tested | confirmed
- Context: …
- Cause: …
- Rule (P5): When …, do … because …
- Scope: where it applies / does not
- Evidence: …
- Affect/context considered: …
```

## Rules
- Only mark `confirmed` after I8 testing or user confirmation.
- Do not force painful or complex experiences into a simple lesson or treat affect as something that must be removed.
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

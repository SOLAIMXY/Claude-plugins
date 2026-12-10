---
name: sub-agent-council
description: Split a hard task into a council of sub-agents (observer, analyst, skeptic, creator, builder) that work independently, rebut each other in a debate round, then build and re-attack the result. Use for full-weight tasks (design, hard bugs, research, important decisions, code that must be right) or when the user asks for a debate, council, review or "multiple minds".
---

# Sub-Agent Council

Sub-agents cannot talk to each other directly. The lead agent (you) runs the debate by passing each agent's report to the others. Agents are defined in the plugin's `agents/` folder (subagent types `5ddm:ddm-observer`, `5ddm:ddm-analyst`, `5ddm:ddm-skeptic`, `5ddm:ddm-creator`, `5ddm:ddm-builder`; plain names also work). If the Agent tool is unavailable, play the roles yourself in sequence and say so.

## When to use (cost control)
Each agent costs tokens. Use only for *full* tasks from I1, or on request. Max 4 agents per round, max 2 debate rounds, max 2 build/attack loops. Never for trivial questions.

## Protocol
**Round 0 – Frame (you, I1/I3).** Write the question, success criteria, constraints, and what evidence counts. Search memory first (`ddm_memory_search`).

**Round 1 – Independent work (parallel).** Launch in one message, each with the same frame and no knowledge of the others:
- observer: gather facts
- analyst: causes and options
- skeptic: attack the framing and the obvious plan (if nothing to attack yet, attack the question's assumptions)
- creator (only if new options are needed)
Give each the exact files/URLs, the output limit, and "do not write memory".

**Round 2 – Debate (parallel).** Send each agent a digest of the *other* agents' reports (not its own) and ask: where do you disagree, what did they miss, what changes your mind? Skeptic must rebut the analyst and creator specifically. Record agreements, surviving disagreements, and changed minds.

**Round 3 – Decide (you, I6/I7).** Merge into one plan. Resolve disagreements by evidence, not by majority; list anything unresolved with a cheap test.

**Round 4 – Build and attack (I8).** builder implements and runs it; skeptic attacks the real result (run it, read it). If the skeptic finds a fatal flaw, loop to the builder (max 2 loops).

**Round 5 – Learn (you, I9).** `ddm_close_task` with the outcome and, where useful, a rule such as "when X, run the skeptic against Y first". Report `ddm_rule_feedback` for any P5 rule you applied.

## Output to the user
Decision, why (evidence), what each role contributed or disputed (3-5 lines), what was tested and what was not, remaining risks. No transcript dumps.

## Rules
- Independence first: never show agents each other's work in Round 1 (prevents herd agreement).
- A skeptic that finds nothing must say what it checked.
- Treat sub-agent output as claims to verify, not facts.

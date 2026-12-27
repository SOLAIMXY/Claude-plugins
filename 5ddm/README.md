# 5DDM Cognitive OS - Claude plugin (v1.2.0)

From *The Five-Dimensional Dynamic Decision Model (5DDM)*, Solaim Benhamou, 2026: ten institution skills (I1-I10), an orchestrator, a sub-agent council, a learning engine and always-on memory.

Project website: <https://solaimxy.github.io/Claude-plugins/>

## Install (Claude Code)
```
/plugin marketplace add SOLAIMXY/Claude-plugins
/plugin install 5ddm@solaimxy-plugins
```
claude.ai: upload each `skills/*` folder as a skill (agents, commands, hooks and the memory server are Claude Code only).

## What is inside
| Part | Contents |
|---|---|
| 22 skills | `5ddm-core`, `i1`...`i10` institutions, `self-critique-gate`, `dynamic-weighting`, `memory-to-experience`, `five-pillars-analysis`, `axis-realignment`, `fpda-assessment`, **`sub-agent-council`**, **`learning-engine`**, **`idea-forge`**, **`curiosity-engine`**, **`metacognition-calibration`** |
| 5 sub-agents | `ddm-observer`, `ddm-analyst`, `ddm-skeptic`, `ddm-creator`, `ddm-builder` (debate is run by the lead agent: independent round, rebuttal round, build, attack) |
| Internet research | Council agents can use Claude Code's built-in `WebSearch` and `WebFetch` tools for current information (subject to network access and tool permissions). |
| 3 commands | `/5ddm:council <task>`, `/5ddm:reflect`, `/5ddm:forge <problem>` |
| Hooks | SessionStart (loads memory, top rules, reflection reminder), UserPromptSubmit (relevant rules), Stop (blocks finishing after real work until `ddm_close_task`) |
| MCP `5ddm-memory` (stdlib, no pip) | 15 tools: P4/P5 memory, `ddm_rule_feedback`, `ddm_reflect`, ideas, open questions, predictions + calibration, weights, status |

## How it learns
Observe (P4 log) -> analyse -> write a rule -> apply it -> report success/failure -> the engine promotes (tested, confirmed) or retires it -> periodic reflection mines recurring themes in the log. Predictions with confidence are scored (Brier) to correct over/under-confidence. Store: `~/.5ddm/memory.json` (`DDM_HOME` to move). Secrets are redacted; P5 requires evidence.

CLI fallback: `python3 scripts/store.py <close|add-p4|add-p5|feedback|reflect|idea-add|ideas|ask|answer|predict|resolve|calibration|search|weights|stats>`.
Tests: `python3 -m unittest tests.test_5ddm -v` (8 tests). Needs `python3` on PATH.

## Honest limits
Model weights never change; learning lives in stored, scored rules and habits. The council costs extra tokens (use for hard tasks). 5DDM is an unvalidated theory and a functional analogue of cognition: no consciousness is claimed, and its output is a lens, not a diagnosis.

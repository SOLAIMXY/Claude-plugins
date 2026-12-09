# 5DDM Cognitive OS - Claude plugin

From *The Five-Dimensional Dynamic Decision Model (5DDM)*, Solaim Benhamou, 2026: ten institution skills (I1-I10), an orchestrator, a verification gate and always-on dual memory (P4 raw log, P5 validated rules).

## Install (Claude Code)
```
/plugin marketplace add SOLAIMXY/Claude-plugins
/plugin install 5ddm@solaimxy-plugins
```
claude.ai: upload each `skills/*` folder as a skill (hooks and memory server are Claude Code only).

## Always-on memory (no configuration)
- SessionStart hook: creates `~/.5ddm/memory.json`, loads top P5 rules and workflow.
- UserPromptSubmit hook: adds the reminder and P5 rules relevant to the prompt.
- Stop hook: after 4+ tool calls, blocks finishing once until `ddm_close_task` is called.
- MCP server `5ddm-memory` (stdlib Python, no pip): ddm_p4_add, ddm_p5_add, ddm_close_task, ddm_memory_search, ddm_weights, ddm_status.
- CLI fallback: `python3 scripts/store.py <close|add-p4|add-p5|search|weights|stats>`.
Needs `python3` on PATH. Secrets are redacted; P5 needs evidence and starts as `hypothesis`. `DDM_HOME` moves the store.

Tests: `python3 -m unittest tests.test_5ddm -v`

## Limits
Model weights do not change; "learning" = stored, tested rules read in later tasks. 5DDM is unvalidated theory: a lens, not a diagnosis.

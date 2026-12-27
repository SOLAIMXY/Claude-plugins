# 5DDM for Claude Code

**Give Claude a working memory that never switches off, a team of sub-agents that debate each other, and a loop that learns from its own successes and mistakes.**

A Claude Code plugin built from the paper *The Five-Dimensional Dynamic Decision Model (5DDM)* by Solaim Benhamou (2026). It turns the paper's ten "institutions" (I1-I10) and five pillars (P1-P5) into skills, agents, hooks and an MCP memory server.

Project website: <https://solaimxy.github.io/Claude-plugins/>

## Install (2 commands)

```
/plugin marketplace add SOLAIMXY/Claude-plugins
/plugin install 5ddm@solaimxy-plugins
```

Start a new session. If you see `5DDM Cognitive OS is ACTIVE` in the session context, it works.

## What you get

| Part | What it does |
|---|---|
| **Always-on memory** | Hooks load memory at session start and remind Claude on every prompt. Stored in `~/.5ddm/memory.json` (override with `DDM_HOME`). Secrets are redacted before saving. |
| **Two-tier memory** | P4 = raw observations. P5 = validated rules that need evidence. |
| **Learning loop** | Rules are applied, scored by outcome, promoted (hypothesis, tested, confirmed) or retired. Reflection is prompted every 15 records. |
| **Council of sub-agents** | `/5ddm:council` runs observer, analyst, skeptic, creator and builder through independent, rebuttal, build and attack rounds. |
| **Internet research** | Council agents can use Claude Code's `WebSearch` and `WebFetch` tools to look up and verify current information. |
| **Idea forge** | `/5ddm:forge` generates divergent ideas, then converges with cheap experiments. |
| **Calibration** | Falsifiable predictions with confidence and a Brier score. |
| **Self-critique gate** | A Stop hook blocks finishing a long task once until it is closed with a lesson or a summary. |
| **22 skills** | I1-I10, orchestrator, dynamic weighting, five-pillars analysis, axis realignment, FPDA scoring, curiosity engine and more. |

Commands: `/5ddm:council`, `/5ddm:reflect`, `/5ddm:forge`.

## Honest limits

- It is an orchestration layer in prompts, hooks and a memory file. **Model weights never change** and it makes **no claim of consciousness**; it is a functional analogue of the paper's ideas.
- The paper publishes no empirical validation. The weighting and FPDA scoring are transparent heuristics, a lens for reasoning, never a diagnosis.
- Requires Claude Code and Python 3 (standard library only). Hooks, MCP, agents and commands do not run in the claude.ai web or mobile apps.
- Internet research uses Claude Code's built-in tools and depends on your Claude Code version, network connectivity, and tool permissions.
- Tested: 8 unit tests, `claude plugin validate`, install and hook run. Long-session behaviour of the Stop hook has had little real-world testing, so please report issues.

## Develop

```bash
git clone https://github.com/SOLAIMXY/Claude-plugins
cd Claude-plugins/5ddm
python3 -m unittest tests.test_5ddm
```

## بالعربية

إضافة لـ Claude Code مبنية على ورقة 5DDM: ذاكرة تعمل دائماً، ومجلس وكلاء فرعيين يتناقشون وينقد بعضهم بعضاً، وحلقة تعلّم تُرقّي القواعد الناجحة وتُسقط الفاشلة، ومحرّك أفكار. التثبيت بالأمرين أعلاه. لا تغيّر أوزان النموذج ولا تدّعي وعياً، وهي أداة تنظيم تفكير تعمل مع Claude Code فقط.

## License

MIT

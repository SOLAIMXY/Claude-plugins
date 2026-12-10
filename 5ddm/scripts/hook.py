#!/usr/bin/env python3
"""Claude Code hook entry for the 5DDM plugin: always-on memory loading and closing.

Usage: hook.py session_start | user_prompt | stop   (hook JSON arrives on stdin)
Never crashes the session: any internal error exits 0 silently.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import store  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLI = f"python3 {os.path.join(ROOT, 'scripts', 'store.py')}"
CLOSE_MARKERS = ("ddm_close_task", "store.py close", "store.py\" close", "store.py add-p5", "ddm_p5_add")
MIN_TOOLS_FOR_CLOSE = 4


def emit(event, text):
    print(json.dumps({"hookSpecificOutput": {"hookEventName": event, "additionalContext": text}},
                     ensure_ascii=False))


def session_start(_data):
    store.init()
    st = store.stats()
    rules = store.fmt_rules(store.top_rules("", 8)) or "(no rules yet; the first tasks will create them)"
    emit("SessionStart", (
        "5DDM Cognitive OS is ACTIVE (memory is always on, not optional).\n"
        "Workflow: I1 triage -> I2 observe (log P4) -> I4 doubt -> I5 analyse -> I8 test -> I9 learn -> gate. "
        "Scale by task weight: light / standard / full (see skill 5ddm-core).\n"
        f"Memory: {st['P4']} P4 records, {st['P5']} P5 rules at {st['file']}.\n"
        "Tools: MCP ddm_p4_add, ddm_p5_add, ddm_close_task, ddm_memory_search, ddm_weights; "
        f"fallback CLI: {CLI} <close|add-p4|add-p5|search|weights>.\n"
        "REQUIRED: after any task with real work (4+ tool calls or code/files changed), call ddm_close_task "
        "(one line summary; add rule+evidence when something was learned). Lessons are hypothesis until tested.\n"
        f"Open questions: {st['open_questions']}; open predictions: {st['predictions_open']}; ideas saved: {st['ideas']}.\n"
        + ("REFLECTION DUE: run ddm_reflect (command /5ddm:reflect) at a calm moment, analyse the themes, "
           "then save/test rules.\n" if store.reflection_due() else "")
        + "Learning loop: after applying a P5 rule, report ddm_rule_feedback success/failure so rules promote or retire.\n"
        + f"Top P5 rules to apply when scope matches:\n{rules}"))


def user_prompt(data):
    prompt = str(data.get("prompt", ""))
    rel = store.top_rules(prompt, 3)
    rel = [r for r in rel if store._score(r, __import__("re").findall(r"\w{3,}", prompt.lower()))]
    text = "5DDM: triage weight (I1), doubt unverified claims (I4), test before claiming (I8), close with ddm_close_task."
    if rel:
        text += "\nRelevant P5 rules:\n" + store.fmt_rules(rel)
    emit("UserPromptSubmit", text)


def stop(data):
    if data.get("stop_hook_active"):
        return
    path = data.get("transcript_path")
    if not path or not os.path.exists(path):
        return
    tools, closed = 0, False
    with open(path, encoding="utf-8", errors="ignore") as f:
        for line in f:
            tools += line.count('"type":"tool_use"') + line.count('"type": "tool_use"')
            if any(m in line for m in CLOSE_MARKERS):
                closed = True
    if tools >= MIN_TOOLS_FOR_CLOSE and not closed:
        print(json.dumps({"decision": "block", "reason": (
            "5DDM gate: this session did real work but nothing was saved to memory. Before finishing, run the "
            "self-critique checklist (goal met, facts verified, tested or 'not tested' stated) and call "
            "ddm_close_task with a one-line summary and, if anything was learned, rule + evidence + status "
            f"(hypothesis/tested/confirmed). CLI fallback: {CLI} close \"<summary>\" --rule \"...\" --evidence \"...\"")}))


def main():
    ev = sys.argv[1] if len(sys.argv) > 1 else ""
    try:
        raw = sys.stdin.read()
        data = json.loads(raw) if raw.strip() else {}
        {"session_start": session_start, "user_prompt": user_prompt, "stop": stop}[ev](data)
    except Exception:
        pass


if __name__ == "__main__":
    main()

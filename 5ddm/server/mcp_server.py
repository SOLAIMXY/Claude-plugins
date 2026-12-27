#!/usr/bin/env python3
"""Dependency-free MCP stdio server exposing the always-on 5DDM memory and learning engine (stdlib only)."""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts"))
import store  # noqa: E402

S = {"type": "string"}
N = {"type": "number"}


def T(desc, props, req, fn):
    return (desc, props, req, fn)


TOOLS = {
    "ddm_p4_add": T("Log a raw, unjudged observation (P4). Call from I2.",
                    {"text": S, "source": S, "project": S}, ["text"],
                    lambda a: store.add_p4(a["text"], a.get("source", ""), a.get("project", ""))),
    "ddm_p5_add": T("Save a reusable rule (P5). Needs evidence. status: hypothesis|tested|confirmed. Call from I9.",
                    {"rule": S, "evidence": S, "scope": S, "status": S, "project": S}, ["rule", "evidence"],
                    lambda a: store.add_p5(a["rule"], a["evidence"], a.get("scope", ""),
                                           a.get("status", "hypothesis"), a.get("project", ""))),
    "ddm_close_task": T("MANDATORY at the end of real work: log summary to P4 and optionally a P5 rule.",
                        {"summary": S, "rule": S, "evidence": S, "status": S, "scope": S, "project": S}, ["summary"],
                        lambda a: store.close_task(a["summary"], a.get("rule", ""), a.get("evidence", ""),
                                                   a.get("status", "hypothesis"), a.get("scope", ""),
                                                   a.get("project", ""))),
    "ddm_rule_feedback": T("After applying a P5 rule, report outcome=success|failure. Rules auto-promote "
                           "(tested/confirmed) after repeated wins and are retired after repeated failures.",
                           {"rule": S, "outcome": S, "note": S}, ["rule", "outcome"],
                           lambda a: store.feedback(a["rule"], a["outcome"], a.get("note", ""))),
    "ddm_memory_search": T("Search P5 rules and P4 records. Call at I1 before starting work.",
                           {"query": S, "kind": S, "limit": {"type": "integer"}}, [],
                           lambda a: store.search(a.get("query", ""), a.get("kind", "all"), int(a.get("limit", 8)))),
    "ddm_reflect": T("Periodic reflection: recurring themes in P4, rules ready to test, failing/retired rules, open "
                     "questions, unresolved predictions. Resets the reflection clock.", {}, [],
                     lambda a: store.reflect()),
    "ddm_idea_add": T("Save an idea (kind: idea|hypothesis|experiment|analogy|product|story...).",
                      {"idea": S, "kind": S, "rationale": S, "status": S}, ["idea"],
                      lambda a: store.add_idea(a["idea"], a.get("kind", "idea"), a.get("rationale", ""),
                                               a.get("status", "new"))),
    "ddm_idea_list": T("List saved ideas, newest first, optionally filtered by keywords.",
                       {"query": S, "limit": {"type": "integer"}}, [],
                       lambda a: store.list_ideas(a.get("query", ""), int(a.get("limit", 10)))),
    "ddm_question_add": T("Record an open question or knowledge gap (curiosity engine).",
                          {"question": S, "why": S}, ["question"],
                          lambda a: store.add_question(a["question"], a.get("why", ""))),
    "ddm_question_resolve": T("Answer an open question by id or keywords.",
                              {"ref": S, "answer": S}, ["ref", "answer"],
                              lambda a: store.resolve_question(a["ref"], a["answer"])),
    "ddm_predict": T("Record a falsifiable prediction with confidence 0..1 to calibrate later.",
                     {"claim": S, "confidence": N}, ["claim", "confidence"],
                     lambda a: store.predict(a["claim"], a["confidence"])),
    "ddm_prediction_resolve": T("Resolve a prediction: outcome true/false.",
                                {"id": S, "outcome": S}, ["id", "outcome"],
                                lambda a: store.resolve_prediction(a["id"], a["outcome"])),
    "ddm_calibration": T("Brier score and confidence-vs-accuracy bins from resolved predictions.", {}, [],
                         lambda a: store.calibration()),
    "ddm_weights": T("Legacy five-pillar task-attention preset for a domain (sums to 1.0); not a person measure or an extended-model score.",
                     {"domain": S, "high_risk": {"type": "boolean"}}, [],
                     lambda a: store.weights(a.get("domain", "general"), bool(a.get("high_risk", False)))),
    "ddm_status": T("Memory statistics.", {}, [], lambda a: store.stats()),
}


def tool_list():
    return [{"name": n, "description": d, "inputSchema": {"type": "object", "properties": p, "required": r}}
            for n, (d, p, r, _) in TOOLS.items()]


def handle(msg):
    m, i = msg.get("method"), msg.get("id")
    if i is None:  # notification
        return None
    if m == "initialize":
        v = (msg.get("params") or {}).get("protocolVersion", "2024-11-05")
        return {"jsonrpc": "2.0", "id": i, "result": {"protocolVersion": v, "capabilities": {"tools": {}},
                                                      "serverInfo": {"name": "5ddm-memory", "version": "1.2.0"}}}
    if m == "ping":
        return {"jsonrpc": "2.0", "id": i, "result": {}}
    if m == "tools/list":
        return {"jsonrpc": "2.0", "id": i, "result": {"tools": tool_list()}}
    if m == "tools/call":
        p = msg.get("params") or {}
        t = TOOLS.get(p.get("name"))
        if not t:
            return {"jsonrpc": "2.0", "id": i, "error": {"code": -32602, "message": "unknown tool"}}
        try:
            store.init()
            out = json.dumps(t[3](p.get("arguments") or {}), ensure_ascii=False, indent=2)
            return {"jsonrpc": "2.0", "id": i, "result": {"content": [{"type": "text", "text": out}]}}
        except Exception as e:
            return {"jsonrpc": "2.0", "id": i,
                    "result": {"content": [{"type": "text", "text": f"error: {e}"}], "isError": True}}
    return {"jsonrpc": "2.0", "id": i, "error": {"code": -32601, "message": "method not found"}}


def main():
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            r = handle(json.loads(line))
        except Exception as e:
            r = {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": str(e)}}
        if r is not None:
            sys.stdout.write(json.dumps(r, ensure_ascii=False) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    main()

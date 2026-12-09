#!/usr/bin/env python3
"""Dependency-free MCP stdio server exposing the always-on 5DDM memory. Python 3.8+ stdlib only."""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts"))
import store  # noqa: E402

S = {"type": "string"}
TOOLS = {
    "ddm_p4_add": ("Log a raw, unjudged observation (P4). Call from I2.",
                   {"text": S, "source": S, "project": S}, ["text"],
                   lambda a: store.add_p4(a["text"], a.get("source", ""), a.get("project", ""))),
    "ddm_p5_add": ("Save a reusable rule (P5). Needs evidence. status: hypothesis|tested|confirmed. Call from I9.",
                   {"rule": S, "evidence": S, "scope": S, "status": S, "project": S}, ["rule", "evidence"],
                   lambda a: store.add_p5(a["rule"], a["evidence"], a.get("scope", ""),
                                          a.get("status", "hypothesis"), a.get("project", ""))),
    "ddm_close_task": ("MANDATORY at the end of real work: log summary to P4 and optionally a P5 rule.",
                       {"summary": S, "rule": S, "evidence": S, "status": S, "scope": S, "project": S}, ["summary"],
                       lambda a: store.close_task(a["summary"], a.get("rule", ""), a.get("evidence", ""),
                                                  a.get("status", "hypothesis"), a.get("scope", ""),
                                                  a.get("project", ""))),
    "ddm_memory_search": ("Search P5 rules and P4 records. Call at I1 before starting work.",
                          {"query": S, "kind": S, "limit": {"type": "integer"}}, [],
                          lambda a: store.search(a.get("query", ""), a.get("kind", "all"), int(a.get("limit", 8)))),
    "ddm_weights": ("Pillar attention weights for a domain (sum to 1.0).",
                    {"domain": S, "high_risk": {"type": "boolean"}}, [],
                    lambda a: store.weights(a.get("domain", "general"), bool(a.get("high_risk", False)))),
    "ddm_status": ("Memory statistics.", {}, [], lambda a: store.stats()),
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
                                                      "serverInfo": {"name": "5ddm-memory", "version": "1.0.0"}}}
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

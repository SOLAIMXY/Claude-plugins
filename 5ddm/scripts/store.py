#!/usr/bin/env python3
"""5DDM persistent memory (P4 raw log + P5 validated experience). Stdlib only.

Always-on store at $DDM_HOME (default ~/.5ddm)/memory.json. Used by hooks, the MCP
server and the CLI so every part reads and writes the same file.
"""
import argparse
import json
import os
import re
import sys
import time
from pathlib import Path

HOME = Path(os.environ.get("DDM_HOME") or (Path.home() / ".5ddm"))
FILE = HOME / "memory.json"
CAPS = {"P4": 500, "P5": 300}
STATUSES = ("hypothesis", "tested", "confirmed")
PILLARS = ["P1_philosophy", "P2_mindset", "P3_affect_signal", "P4_raw_memory", "P5_validated_experience"]

SECRET_RE = re.compile(
    r"(sk-[A-Za-z0-9_\-]{16,}|gh[pousr]_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|xox[baprs]-[A-Za-z0-9\-]{10,}"
    r"|-----BEGIN [A-Z ]*PRIVATE KEY-----|(?i:password|passwd|secret|token|api[_-]?key)\s*[:=]\s*\S+)"
)


def scrub(s, limit=3000):
    return SECRET_RE.sub("[REDACTED]", str(s or ""))[:limit].strip()


def _empty():
    return {"version": 1, "P4": [], "P5": []}


def load():
    try:
        d = json.loads(FILE.read_text(encoding="utf-8"))
        d.setdefault("P4", [])
        d.setdefault("P5", [])
        return d
    except FileNotFoundError:
        return _empty()
    except Exception:  # corrupt file: keep a copy, start fresh
        try:
            FILE.replace(FILE.with_suffix(".corrupt.json"))
        except OSError:
            pass
        return _empty()


def save(d):
    HOME.mkdir(parents=True, exist_ok=True)
    tmp = FILE.with_suffix(f".{os.getpid()}.tmp")
    tmp.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
    os.replace(tmp, FILE)


def init():
    if not FILE.exists():
        save(_empty())
    return FILE


def _norm(s):
    return re.sub(r"\W+", " ", s.lower()).strip()


def add_p4(text, source="", project=""):
    text = scrub(text)
    if not text:
        raise ValueError("text required")
    d = load()
    item = {"ts": int(time.time()), "text": text, "source": scrub(source, 300),
            "project": scrub(project, 200), "status": "unverified"}
    d["P4"].append(item)
    d["P4"] = d["P4"][-CAPS["P4"]:]
    save(d)
    return item


def add_p5(rule, evidence, scope="", status="hypothesis", project=""):
    rule, evidence = scrub(rule, 1500), scrub(evidence, 2500)
    if not rule:
        raise ValueError("rule required")
    if not evidence:
        raise ValueError("P5 requires evidence (what happened / what was tested)")
    if status not in STATUSES:
        raise ValueError(f"status must be one of {STATUSES}")
    d = load()
    key = _norm(rule)
    for it in d["P5"]:  # dedupe: update the existing rule
        if _norm(it["rule"]) == key:
            it.update(evidence=evidence, status=status, ts=int(time.time()),
                      hits=it.get("hits", 1) + 1, scope=scrub(scope, 300) or it.get("scope", ""))
            save(d)
            return it
    item = {"ts": int(time.time()), "rule": rule, "evidence": evidence, "scope": scrub(scope, 300),
            "project": scrub(project, 200), "status": status, "hits": 1}
    d["P5"].append(item)
    d["P5"] = d["P5"][-CAPS["P5"]:]
    save(d)
    return item


def _score(item, words):
    blob = " ".join(str(item.get(k, "")) for k in ("rule", "text", "scope", "project", "evidence")).lower()
    return sum(1 for w in words if w in blob)


def search(query="", kind="all", limit=8):
    d = load()
    words = [w for w in re.findall(r"\w{3,}", query.lower())]
    out = []
    for k in ("P5", "P4"):
        if kind in ("all", k):
            for it in d[k]:
                s = _score(it, words) if words else 1
                if s:
                    out.append((s, it.get("ts", 0), k, it))
    out.sort(key=lambda x: (x[0], x[1]), reverse=True)
    return [dict(it, kind=k) for _, _, k, it in out[:limit]]


def top_rules(query="", limit=8):
    d = load()
    words = re.findall(r"\w{3,}", query.lower())
    rank = {"confirmed": 2, "tested": 1, "hypothesis": 0}
    items = sorted(d["P5"], key=lambda it: (_score(it, words), rank.get(it["status"], 0), it.get("ts", 0)),
                   reverse=True)
    return items[:limit]


def stats():
    d = load()
    return {"file": str(FILE), "P4": len(d["P4"]), "P5": len(d["P5"]),
            "P5_confirmed": sum(1 for i in d["P5"] if i["status"] == "confirmed")}


def close_task(summary, rule="", evidence="", status="hypothesis", scope="", project=""):
    """Always records the task in P4; records a P5 rule when one was learned."""
    res = {"P4": add_p4(summary, source="close_task", project=project)}
    if rule.strip():
        res["P5"] = add_p5(rule, evidence, scope, status, project)
    else:
        res["P5"] = None
    return res


def fmt_rules(items):
    return "\n".join(f"- [{i['status']}] {i['rule']}" + (f" (scope: {i['scope']})" if i.get("scope") else "")
                     for i in items)


def weights(domain="general", high_risk=False):
    d = domain.lower()
    if high_risk:
        w = [.12, .12, .26, .24, .26]
    elif any(k in d for k in ("code", "software", "technical", "engineering")):
        w = [.12, .30, .08, .10, .40]
    elif any(k in d for k in ("philosophy", "writing", "creative", "ethics")):
        w = [.32, .22, .08, .12, .26]
    else:
        w = [.24, .24, .12, .12, .28]
    s = sum(w)
    return dict(zip(PILLARS, [round(x / s, 4) for x in w]))


def main(argv=None):
    p = argparse.ArgumentParser(prog="store.py")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("init")
    sub.add_parser("stats")
    a = sub.add_parser("add-p4"); a.add_argument("text"); a.add_argument("--source", default=""); a.add_argument("--project", default="")
    a = sub.add_parser("add-p5"); a.add_argument("rule"); a.add_argument("--evidence", required=True)
    a.add_argument("--scope", default=""); a.add_argument("--status", default="hypothesis"); a.add_argument("--project", default="")
    a = sub.add_parser("close"); a.add_argument("summary"); a.add_argument("--rule", default=""); a.add_argument("--evidence", default="")
    a.add_argument("--status", default="hypothesis"); a.add_argument("--scope", default=""); a.add_argument("--project", default="")
    a = sub.add_parser("search"); a.add_argument("query", nargs="?", default=""); a.add_argument("--kind", default="all"); a.add_argument("--limit", type=int, default=8)
    a = sub.add_parser("weights"); a.add_argument("--domain", default="general"); a.add_argument("--high-risk", action="store_true")
    ns = p.parse_args(argv)
    init()
    if ns.cmd == "init":
        r = {"ok": True, **stats()}
    elif ns.cmd == "stats":
        r = stats()
    elif ns.cmd == "add-p4":
        r = add_p4(ns.text, ns.source, ns.project)
    elif ns.cmd == "add-p5":
        r = add_p5(ns.rule, ns.evidence, ns.scope, ns.status, ns.project)
    elif ns.cmd == "close":
        r = close_task(ns.summary, ns.rule, ns.evidence, ns.status, ns.scope, ns.project)
    elif ns.cmd == "search":
        r = search(ns.query, ns.kind, ns.limit)
    else:
        r = weights(ns.domain, ns.high_risk)
    print(json.dumps(r, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        sys.exit(f"error: {e}")

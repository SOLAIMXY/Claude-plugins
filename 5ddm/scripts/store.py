#!/usr/bin/env python3
"""5DDM persistent memory and learning engine. Stdlib only.

Always-on store at $DDM_HOME (default ~/.5ddm)/memory.json, shared by hooks, MCP server and CLI.
Collections: P4 raw log, P5 rules (with wins/losses), ideas, open questions, predictions.
"""
import argparse
import json
import os
import re
import sys
import time
from collections import Counter
from pathlib import Path

HOME = Path(os.environ.get("DDM_HOME") or (Path.home() / ".5ddm"))
FILE = HOME / "memory.json"
CAPS = {"P4": 500, "P5": 300, "ideas": 300, "questions": 200, "predictions": 300}
STATUSES = ("hypothesis", "tested", "confirmed")
PILLARS = ["P1_philosophy", "P2_mindset", "P3_affect_signal", "P4_raw_memory", "P5_validated_experience"]
REFLECT_EVERY = 15  # P4 records between reflection reminders

SECRET_RE = re.compile(
    r"(sk-[A-Za-z0-9_\-]{16,}|gh[pousr]_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|xox[baprs]-[A-Za-z0-9\-]{10,}"
    r"|-----BEGIN [A-Z ]*PRIVATE KEY-----|(?i:password|passwd|secret|token|api[_-]?key)\s*[:=]\s*\S+)"
)
STOP = set("this that with from have were been will your they them their what when which there about into than "
           "then also only some such more most just like over after before using used file files task done made "
           "make does ddm close summary tool tools call called".split())


def scrub(s, limit=3000):
    return SECRET_RE.sub("[REDACTED]", str(s or ""))[:limit].strip()


def _empty():
    return {"version": 2, "P4": [], "P5": [], "ideas": [], "questions": [], "predictions": [],
            "meta": {"p4_total": 0, "last_reflect_total": 0, "seq": 0}}


def load():
    try:
        d = json.loads(FILE.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return _empty()
    except Exception:  # corrupt file: keep a copy, start fresh
        try:
            FILE.replace(FILE.with_suffix(".corrupt.json"))
        except OSError:
            pass
        return _empty()
    base = _empty()
    for k, v in base.items():
        d.setdefault(k, v)
    for k, v in base["meta"].items():
        d["meta"].setdefault(k, v)
    return d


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


def _words(s):
    return re.findall(r"\w{3,}", s.lower())


def _next_id(d):
    d["meta"]["seq"] += 1
    return d["meta"]["seq"]


def _push(d, key, item):
    d[key].append(item)
    d[key] = d[key][-CAPS[key]:]


def _score(item, words):
    blob = " ".join(str(item.get(k, "")) for k in
                    ("rule", "text", "scope", "project", "evidence", "idea", "question", "claim", "rationale")).lower()
    return sum(1 for w in words if w in blob)


# ---------- P4 / P5 ----------
def add_p4(text, source="", project=""):
    text = scrub(text)
    if not text:
        raise ValueError("text required")
    d = load()
    item = {"ts": int(time.time()), "text": text, "source": scrub(source, 300),
            "project": scrub(project, 200), "status": "unverified"}
    _push(d, "P4", item)
    d["meta"]["p4_total"] += 1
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
            it.update(evidence=evidence, ts=int(time.time()), hits=it.get("hits", 1) + 1,
                      scope=scrub(scope, 300) or it.get("scope", ""))
            if it["status"] == "retired" or STATUSES.index(status) > STATUSES.index(it["status"]):
                it["status"] = status
            save(d)
            return it
    item = {"ts": int(time.time()), "rule": rule, "evidence": evidence, "scope": scrub(scope, 300),
            "project": scrub(project, 200), "status": status, "hits": 1, "wins": 0, "losses": 0}
    _push(d, "P5", item)
    save(d)
    return item


def feedback(query, outcome, note=""):
    """Record whether applying a rule worked. Auto promotes or retires it."""
    if outcome not in ("success", "failure"):
        raise ValueError("outcome must be success or failure")
    d = load()
    key, words = _norm(query), _words(query)
    best, best_s = None, 0
    for it in d["P5"]:
        s = 10**6 if _norm(it["rule"]) == key else _score(it, words)
        if s > best_s:
            best, best_s = it, s
    if not best:
        raise ValueError("no matching P5 rule; save it first with ddm_p5_add")
    best["wins" if outcome == "success" else "losses"] = best.get("wins" if outcome == "success" else "losses", 0) + 1
    w, l = best.get("wins", 0), best.get("losses", 0)
    if l >= 2 and l > w:
        best["status"] = "retired"
    elif best["status"] != "retired":
        if w >= 4 and l / (w + l) <= 0.2:
            best["status"] = "confirmed"
        elif w >= 2 and w > 2 * l and best["status"] == "hypothesis":
            best["status"] = "tested"
    if note:
        best["evidence"] = scrub(best["evidence"] + f" | {outcome}: {scrub(note, 300)}", 2500)
    best["ts"] = int(time.time())
    save(d)
    return best


def top_rules(query="", limit=8):
    d = load()
    words = _words(query)
    rank = {"confirmed": 2, "tested": 1, "hypothesis": 0}
    items = [i for i in d["P5"] if i["status"] != "retired"]
    items.sort(key=lambda it: (_score(it, words), rank.get(it["status"], 0), it.get("wins", 0), it.get("ts", 0)),
               reverse=True)
    return items[:limit]


def search(query="", kind="all", limit=8):
    d = load()
    words = _words(query)
    out = []
    for k in ("P5", "P4"):
        if kind in ("all", k):
            for it in d[k]:
                s = _score(it, words) if words else 1
                if s:
                    out.append((s, it.get("ts", 0), k, it))
    out.sort(key=lambda x: (x[0], x[1]), reverse=True)
    return [dict(it, kind=k) for _, _, k, it in out[:limit]]


def close_task(summary, rule="", evidence="", status="hypothesis", scope="", project=""):
    """Always records the task in P4; records a P5 rule when one was learned."""
    res = {"P4": add_p4(summary, source="close_task", project=project)}
    res["P5"] = add_p5(rule, evidence, scope, status, project) if rule.strip() else None
    return res


# ---------- reflection ----------
def reflect():
    """Mine memory for recurring themes and rules awaiting a decision; resets the reflection clock."""
    d = load()
    docs = [set(w for w in re.findall(r"[a-z؀-ۿ]{4,}", it["text"].lower()) if w not in STOP)
            for it in d["P4"][-200:]]
    c = Counter(w for s in docs for w in s)
    out = {
        "recurring_themes": [{"term": w, "entries": n} for w, n in c.most_common(30) if n >= 3][:10],
        "rules_ready_to_test": [r["rule"] for r in d["P5"] if r["status"] == "hypothesis"
                                and (r.get("hits", 1) >= 2 or r.get("wins", 0) >= 1)],
        "rules_with_failures": [{"rule": r["rule"], "wins": r.get("wins", 0), "losses": r.get("losses", 0)}
                                for r in d["P5"] if r.get("losses", 0) >= 1 and r["status"] != "retired"],
        "retired_rules": [r["rule"] for r in d["P5"] if r["status"] == "retired"],
        "open_questions": [{"id": q["id"], "question": q["question"]} for q in d["questions"] if not q.get("answer")],
        "unresolved_predictions": [{"id": p["id"], "claim": p["claim"], "confidence": p["confidence"]}
                                   for p in d["predictions"] if p.get("outcome") is None],
        "stats": stats_of(d),
        "next_step": "Analyse these (I5), propose 1-3 rules or experiments, test (I8), then ddm_p5_add / ddm_rule_feedback.",
    }
    d["meta"]["last_reflect_total"] = d["meta"]["p4_total"]
    save(d)
    return out


def reflection_due():
    m = load()["meta"]
    return m["p4_total"] - m["last_reflect_total"] >= REFLECT_EVERY


# ---------- ideas / questions / predictions ----------
def add_idea(idea, kind="idea", rationale="", status="new"):
    idea = scrub(idea, 1500)
    if not idea:
        raise ValueError("idea required")
    d = load()
    for it in d["ideas"]:
        if _norm(it["idea"]) == _norm(idea):
            it.update(rationale=scrub(rationale, 1500) or it.get("rationale", ""), status=status, ts=int(time.time()))
            save(d)
            return it
    item = {"id": _next_id(d), "ts": int(time.time()), "idea": idea, "kind": scrub(kind, 40),
            "rationale": scrub(rationale, 1500), "status": scrub(status, 40)}
    _push(d, "ideas", item)
    save(d)
    return item


def list_ideas(query="", limit=10):
    d = load()
    words = _words(query)
    items = [i for i in d["ideas"] if not words or _score(i, words)]
    return items[-limit:][::-1]


def add_question(question, why=""):
    question = scrub(question, 800)
    if not question:
        raise ValueError("question required")
    d = load()
    item = {"id": _next_id(d), "ts": int(time.time()), "question": question, "why": scrub(why, 500), "answer": ""}
    _push(d, "questions", item)
    save(d)
    return item


def resolve_question(ref, answer):
    d = load()
    words = _words(str(ref))
    for it in d["questions"]:
        if str(it["id"]) == str(ref) or (words and not it.get("answer") and _score(it, words) >= max(1, len(words) // 2)):
            it["answer"] = scrub(answer, 1500) or "(resolved)"
            save(d)
            return it
    raise ValueError("no matching open question")


def predict(claim, confidence):
    c = float(confidence)
    if not 0 <= c <= 1:
        raise ValueError("confidence must be between 0 and 1")
    d = load()
    item = {"id": _next_id(d), "ts": int(time.time()), "claim": scrub(claim, 800), "confidence": c, "outcome": None}
    _push(d, "predictions", item)
    save(d)
    return item


def resolve_prediction(pid, outcome):
    d = load()
    if isinstance(outcome, str):
        outcome = outcome.strip().lower() in ("true", "1", "yes", "correct", "success")
    for it in d["predictions"]:
        if str(it["id"]) == str(pid):
            it["outcome"] = bool(outcome)
            save(d)
            return it
    raise ValueError("prediction id not found")


def calibration():
    d = load()
    done = [p for p in d["predictions"] if p.get("outcome") is not None]
    if not done:
        return {"resolved": 0, "note": "no resolved predictions yet"}
    brier = sum((p["confidence"] - (1 if p["outcome"] else 0)) ** 2 for p in done) / len(done)
    bins = {}
    for name, lo, hi in (("low<0.4", 0, 0.4), ("mid0.4-0.7", 0.4, 0.7), ("high>=0.7", 0.7, 1.01)):
        b = [p for p in done if lo <= p["confidence"] < hi]
        if b:
            bins[name] = {"n": len(b), "mean_confidence": round(sum(p["confidence"] for p in b) / len(b), 2),
                          "accuracy": round(sum(1 for p in b if p["outcome"]) / len(b), 2)}
    return {"resolved": len(done), "brier": round(brier, 3), "bins": bins,
            "reading": "brier 0 is perfect, 0.25 equals always guessing 50%; accuracy below mean_confidence = overconfident"}


# ---------- misc ----------
def stats_of(d):
    return {"file": str(FILE), "P4": len(d["P4"]), "P5": len(d["P5"]),
            "P5_confirmed": sum(1 for i in d["P5"] if i["status"] == "confirmed"),
            "P5_retired": sum(1 for i in d["P5"] if i["status"] == "retired"),
            "ideas": len(d["ideas"]), "open_questions": sum(1 for q in d["questions"] if not q.get("answer")),
            "predictions_open": sum(1 for p in d["predictions"] if p.get("outcome") is None)}


def stats():
    return stats_of(load())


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

    def add(name, *args, **opts):
        sp = sub.add_parser(name)
        for a in args:
            sp.add_argument(a)
        for k, v in opts.items():
            sp.add_argument("--" + k.replace("_", "-"), default=v)
        return sp

    add("init"); add("stats"); add("reflect"); add("calibration")
    add("add-p4", "text", source="", project="")
    add("add-p5", "rule", scope="", status="hypothesis", project="").add_argument("--evidence", required=True)
    add("close", "summary", rule="", evidence="", status="hypothesis", scope="", project="")
    add("feedback", "rule", "outcome", note="")
    sp = add("search", kind="all"); sp.add_argument("query", nargs="?", default=""); sp.add_argument("--limit", type=int, default=8)
    sp = add("weights", domain="general"); sp.add_argument("--high-risk", action="store_true")
    add("idea-add", "idea", kind="idea", rationale="", status="new")
    sp = add("ideas"); sp.add_argument("query", nargs="?", default="")
    add("ask", "question", why="")
    add("answer", "ref", "answer")
    add("predict", "claim", "confidence")
    add("resolve", "id", "outcome")
    ns = p.parse_args(argv)
    init()
    c = ns.cmd
    r = {
        "init": lambda: {"ok": True, **stats()}, "stats": stats, "reflect": reflect, "calibration": calibration,
        "add-p4": lambda: add_p4(ns.text, ns.source, ns.project),
        "add-p5": lambda: add_p5(ns.rule, ns.evidence, ns.scope, ns.status, ns.project),
        "close": lambda: close_task(ns.summary, ns.rule, ns.evidence, ns.status, ns.scope, ns.project),
        "feedback": lambda: feedback(ns.rule, ns.outcome, ns.note),
        "search": lambda: search(ns.query, ns.kind, ns.limit),
        "weights": lambda: weights(ns.domain, ns.high_risk),
        "idea-add": lambda: add_idea(ns.idea, ns.kind, ns.rationale, ns.status),
        "ideas": lambda: list_ideas(ns.query),
        "ask": lambda: add_question(ns.question, ns.why),
        "answer": lambda: resolve_question(ns.ref, ns.answer),
        "predict": lambda: predict(ns.claim, ns.confidence),
        "resolve": lambda: resolve_prediction(ns.id, ns.outcome),
    }[c]()
    print(json.dumps(r, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        sys.exit(f"error: {e}")

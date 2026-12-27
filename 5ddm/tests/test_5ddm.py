import json
import os
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PY = sys.executable


def run(args, env, stdin=""):
    return subprocess.run([PY] + args, input=stdin, capture_output=True, text=True, env=env)


class T(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        self.env = dict(os.environ, DDM_HOME=self.d)

    def cli(self, *a):
        r = run([os.path.join(ROOT, "scripts", "store.py"), *a], self.env)
        self.assertEqual(r.returncode, 0, r.stderr)
        return json.loads(r.stdout)

    def test_extended_reference_lists_60_unique_constructs(self):
        path = os.path.join(ROOT, "skills", "5ddm-core", "references", "extended-5ddm-model.md")
        with open(path, encoding="utf-8") as f:
            codes = re.findall(r"^\| (ID[A-Z]\d+) \|", f.read(), re.MULTILINE)
        expected = {
            f"{prefix}{number}"
            for prefix, count in {
                "IDM": 2, "IDV": 5, "IDB": 4, "IDI": 20,
                "IDP": 6, "IDD": 4, "IDS": 8, "IDR": 11,
            }.items()
            for number in range(1, count + 1)
        }
        self.assertEqual(len(codes), 60)
        self.assertEqual(set(codes), expected)

    def test_fpda_output_is_not_diagnostic_or_a_person_profile(self):
        path = os.path.join(ROOT, "skills", "fpda-assessment", "scripts", "score_fpda.py")
        result = run([path, *["1"] * 15, *["3"] * 10], self.env)
        self.assertEqual(result.returncode, 0, result.stderr)
        out = json.loads(result.stdout)
        self.assertEqual(out["flags"], ["legacy alpha heuristic threshold met (w1+w2 >= 0.60)"])
        self.assertIn("not a person-level or diagnostic assessment", out["note"])

    def test_p5_requires_evidence_and_scrubs(self):
        r = run([os.path.join(ROOT, "scripts", "store.py"), "add-p5", "rule", "--evidence", ""], self.env)
        self.assertNotEqual(r.returncode, 0)
        out = self.cli("add-p4", "key sk-abcdefghijklmnopqrstuv and password=hunter2")
        self.assertNotIn("hunter2", out["text"])
        self.assertNotIn("sk-abc", out["text"])

    def test_close_dedupe_search(self):
        self.cli("close", "did work", "--rule", "Always run tests", "--evidence", "bug shipped")
        r = self.cli("close", "again", "--rule", "always run tests", "--evidence", "second time", "--status", "tested")
        self.assertEqual(r["P5"]["hits"], 2)
        self.assertEqual(self.cli("stats")["P5"], 1)
        self.assertTrue(self.cli("search", "tests", "--kind", "P5"))

    def test_weights_sum_to_one(self):
        for args in (["--domain", "code"], ["--domain", "ethics"], ["--high-risk"], []):
            self.assertAlmostEqual(sum(self.cli("weights", *args).values()), 1.0, places=3)

    def test_mcp_roundtrip(self):
        msgs = [{"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-03-26"}},
                {"jsonrpc": "2.0", "method": "notifications/initialized"},
                {"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
                {"jsonrpc": "2.0", "id": 3, "method": "tools/call",
                 "params": {"name": "ddm_close_task", "arguments": {"summary": "s", "rule": "r1", "evidence": "e"}}}]
        r = run([os.path.join(ROOT, "server", "mcp_server.py")], self.env, "\n".join(map(json.dumps, msgs)) + "\n")
        out = [json.loads(x) for x in r.stdout.splitlines()]
        self.assertEqual([o["id"] for o in out], [1, 2, 3])
        self.assertEqual(len(out[1]["result"]["tools"]), 15)
        self.assertEqual(self.cli("stats")["P5"], 1)

    def test_hooks(self):
        h = os.path.join(ROOT, "scripts", "hook.py")
        ss = json.loads(run([h, "session_start"], self.env, "{}").stdout)
        self.assertIn("ACTIVE", ss["hookSpecificOutput"]["additionalContext"])
        tr = os.path.join(self.d, "t.jsonl")
        with open(tr, "w") as f:
            f.write('{"type":"tool_use"}\n' * 5)
        blocked = run([h, "stop"], self.env, json.dumps({"transcript_path": tr}))
        self.assertEqual(json.loads(blocked.stdout)["decision"], "block")
        self.assertEqual(run([h, "stop"], self.env, json.dumps({"transcript_path": tr, "stop_hook_active": True})).stdout, "")
        with open(tr, "a") as f:
            f.write('{"name":"ddm_close_task"}\n')
        self.assertEqual(run([h, "stop"], self.env, json.dumps({"transcript_path": tr})).stdout, "")

    def test_feedback_promotes_and_retires(self):
        self.cli("add-p5", "Run the linter first", "--evidence", "lint caught bug")
        self.cli("feedback", "run the linter first", "success")
        r = self.cli("feedback", "linter", "success")
        self.assertEqual(r["status"], "tested")
        for _ in range(2):
            r = self.cli("feedback", "linter", "success")
        self.assertEqual(r["status"], "confirmed")
        self.cli("add-p5", "Skip all tests", "--evidence", "felt fast")
        self.cli("feedback", "skip all tests", "failure")
        r = self.cli("feedback", "skip all tests", "failure")
        self.assertEqual(r["status"], "retired")
        out = run([os.path.join(ROOT, "scripts", "hook.py"), "session_start"], self.env, "{}").stdout
        self.assertNotIn("Skip all tests", out)

    def test_reflect_ideas_questions_calibration(self):
        for i in range(4):
            self.cli("add-p4", f"deploy pipeline failed on step {i}")
        r = self.cli("reflect")
        self.assertTrue(any(t["term"] == "deploy" for t in r["recurring_themes"]))
        self.cli("idea-add", "cache layer", "--kind", "experiment")
        self.assertEqual(len(self.cli("ideas", "cache")), 1)
        q = self.cli("ask", "why is build slow")
        self.assertEqual(self.cli("answer", str(q["id"]), "cold cache")["answer"], "cold cache")
        a = self.cli("predict", "tests pass", "0.9")
        b = self.cli("predict", "deploy ok", "0.8")
        self.cli("resolve", str(a["id"]), "true")
        self.cli("resolve", str(b["id"]), "false")
        cal = self.cli("calibration")
        self.assertEqual(cal["resolved"], 2)
        self.assertAlmostEqual(cal["brier"], round((0.01 + 0.64) / 2, 3), places=3)

    def test_reflection_due_flag(self):
        for i in range(16):
            self.cli("add-p4", f"entry {i}")
        out = run([os.path.join(ROOT, "scripts", "hook.py"), "session_start"], self.env, "{}").stdout
        self.assertIn("REFLECTION DUE", out)
        self.cli("reflect")
        out = run([os.path.join(ROOT, "scripts", "hook.py"), "session_start"], self.env, "{}").stdout
        self.assertNotIn("REFLECTION DUE", out)


if __name__ == "__main__":
    unittest.main()

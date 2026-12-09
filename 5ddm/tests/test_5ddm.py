import json
import os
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
        self.assertEqual(len(out[1]["result"]["tools"]), 6)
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


if __name__ == "__main__":
    unittest.main()

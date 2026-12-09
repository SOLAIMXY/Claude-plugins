---
name: i8-sandbox-testing
description: 5DDM I8 (Execution & Testing). Test before delivering: run code, tests and linters, verify numbers and sources, or stress-test an idea against hostile scenarios. An insight is not experience until tested.
---

# I8 – Execution & Sandbox Testing

**Role:** reality check.

## Do
1. Choose the cheapest decisive test per hypothesis/deliverable:
   - Code: run it, run tests, lint, try edge cases, inspect real output.
   - Data/numbers: recompute independently.
   - Facts: confirm with a primary source.
   - Ideas/plans: pre-mortem or 2–3 adversarial scenarios (what breaks it?).
2. Run in a sandbox/working copy; never modify the user's originals or take irreversible actions without consent.
3. Record result: pass / fail / not testable, with evidence.
4. If fail: loop back to I5 (max 3 loops, then report honestly what is unresolved).

## Never
Claim "tested" if it wasn't run. Say "not run" plainly.

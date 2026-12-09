# 5DDM Cognitive OS

A model-agnostic cognitive orchestration layer inspired by Solaim Benhamou's *The Five-Dimensional Dynamic Decision Model (5DDM)* (October 2026).

It provides ten cognitive stages (I1–I10), five working pillars (P1–P5), dynamic weighting (Ws), critical review, bounded testing, evidence-aware synthesis, and opt-in experience memory.

> **Scope:** This is an orchestration framework, not a change to Claude/ChatGPT model weights, autonomous model training, or evidence of consciousness. It cannot intercept every plugin call globally. The host agent must invoke its skill or MCP tools.

## Architecture

User task → I1 Perception → I2 Observation → I3 Modeling → I4 Critical Doubt → I5 Analysis → I6 Interpretation → I7 Comprehension → I8 Execution/Testing → I9 Learning → I10 Adaptation → evidence-aware response.

Pillars: P1 Philosophy, P2 Mindset, P3 Affect signal, P4 raw memory, P5 validated experience.

## Quick start

### Claude
Install `skills/5ddm-orchestrator/SKILL.md` as a Claude Skill. For tool-backed orchestration, run the MCP server in `server/`.

### ChatGPT
Deploy `server/server_http.py` as a remote MCP server over authenticated HTTPS, then connect it where custom MCP connectors are supported.

### Local MCP server
```bash
cd server
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python server.py
```

See `server/README.md` for transport and deployment details.

## Repository layout
- `skills/`: orchestrator plus ten stage-specific skill instructions.
- `server/`: MCP tools and local JSON memory implementation.
- `tests/`: logic tests.

## Memory and safety
P4 keeps unverified observations separate from P5 validated lessons. Persist lessons only with approval/evidence. Do not store credentials or sensitive personal data. Testing requires host-provided tools/sandbox; the server does not execute arbitrary user code.

The weighting rules are transparent heuristics, not clinical assessments or validated psychological diagnoses.

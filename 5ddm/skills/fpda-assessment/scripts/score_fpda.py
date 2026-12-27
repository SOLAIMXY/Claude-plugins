#!/usr/bin/env python3
"""Score the legacy, unvalidated FPDA heuristic for 25 hypothetical choices."""
import json
import sys


def score(answers):
    if len(answers) != 25:
        raise ValueError(f"Expected 25 answers, got {len(answers)}")
    if any(a not in (1, 2, 3, 4, 5) for a in answers):
        raise ValueError("Each answer must be a pillar id 1-5")
    w = [answers.count(i) / 25 for i in range(1, 6)]
    alpha, beta = w[0] + w[1], w[2] + w[3]
    flags = []
    if beta >= 0.60:
        flags.append("legacy beta heuristic threshold met (w3+w4 >= 0.60)")
    if alpha >= 0.60:
        flags.append("legacy alpha heuristic threshold met (w1+w2 >= 0.60)")
    if not flags:
        flags.append("neither legacy threshold met")
    return {"W_s": [round(x, 2) for x in w], "alpha_sum": round(alpha, 2),
            "beta_sum": round(beta, 2), "flags": flags,
            "note": "Unvalidated legacy five-pillar heuristic for hypothetical choices only; not a person-level or diagnostic assessment and not applicable to the extended six-pillar model."}


def main(argv):
    if len(argv) >= 3 and argv[1] == "--json":
        with open(argv[2], encoding="utf-8") as f:
            answers = json.load(f)
    else:
        answers = [int(x) for x in argv[1:]]
    print(json.dumps(score(answers), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main(sys.argv)
    except Exception as e:
        sys.exit(f"error: {e}")

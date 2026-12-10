---
name: idea-forge
description: Systematic idea and invention engine. Generates many divergent ideas, cross-pollinates analogies, inverts constraints, combines concepts, then converges with criteria and cheap experiments. Use when the user wants new ideas, names, designs, strategies, features, stories, research directions, or "create something new".
---

# Idea Forge

Creativity here is a procedure: diverge (many, unjudged), connect (unlikely pairs), then converge (criteria + test). Optional: run the divergent step in `5ddm:ddm-creator` sub-agents (2-3 in parallel with different seeds) and judge with `ddm-skeptic`.

## Steps
1. **Frame (I1/I6):** the real problem, who it is for, hard constraints, success criteria. Restate the problem three different ways.
2. **Recall:** `ddm_idea_list` and `ddm_memory_search` for prior ideas, failures and rules; avoid repeats.
3. **Diverge (no judging):** at least 15 ideas. Use lenses:
   - SCAMPER (substitute, combine, adapt, modify, put to other use, eliminate, reverse)
   - Analogy: how does nature / another industry / history solve the same shape of problem?
   - Constraint play: remove one constraint, double one, impose an absurd one
   - Inversion: how would we guarantee failure? Do the opposite.
   - Combination: pair two unrelated items from your list or from the user's world
   - First principles: what is physically/logically necessary, rebuild from there
   - Extremes: 10x cheaper, 10x faster, for a child, for an expert
4. **Cross-pollinate:** merge the 3 strangest ideas into 2 hybrids.
5. **Converge (I4/I5):** score each shortlisted idea 1-5 on value, feasibility, novelty, risk; keep top 3. Name the strongest objection to each.
6. **Test (I8):** for each finalist, a test under one hour or one day that could kill it. Run it if possible.
7. **Store:** `ddm_idea_add` finalists (kind, rationale, status new/testing/killed/adopted). Update status after tests.

## Output
Top 3 ideas with one-line pitch, why it might work, biggest risk, first test; then the runner-ups in one line each.

## Rules
- Don't judge during step 3; don't ship step 3's output unfiltered.
- Never present an idea as proven before it is tested; never copy a protected work or character, create original ones.

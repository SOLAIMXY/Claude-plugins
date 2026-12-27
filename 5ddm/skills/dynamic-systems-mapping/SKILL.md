---
name: dynamic-systems-mapping
description: Build a small, time-indexed map of possible reciprocal relations among selected extended 5DDM constructs. Use for feedback loops, change over time, person-context dynamics, or causal-model planning.
---

# Dynamic Systems Mapping

Use the extended model reference at `../5ddm-core/references/extended-5ddm-model.md`. This skill produces a transparent hypothesis map, not a causal finding or a complete 60-node network.

## Procedure

1. Define the outcome, unit of analysis, context, and time scale.
2. Select a sparse set of relevant constructs. Separate internal states, contexts/exposures, processes, social responses, and reflections.
3. Put candidate relations in temporal order. An outcome at time *t* may be an input at *t+1*; do not explain and measure the same-time outcome with itself.
4. Label each edge:
   - **Observed** — directly supported by supplied data or a cited source.
   - **Hypothesised** — proposed by the framework or a plausible mechanism, not verified here.
   - **Context-dependent** — expected to vary with specified conditions.
   - **Untested / contradicted** — not evaluated or inconsistent with available evidence.
5. Mark potential confounds, mediators, alternative directions, missing measurements, and plausible lags.
6. Suggest the smallest ethical observation, comparison, or study that could distinguish competing explanations.

## Output

```text
Scope and time scale:
Nodes selected:
Candidate edges: source(t) -> target(t+lag) [evidence status]
Feedback paths:
Alternatives / confounds:
Evidence that would change the map:
```

## Rules

- Do not draw or imply a dense all-to-all network; unlisted edges are unknown, not absent.
- Correlation, temporal order alone, or a plausible narrative does not prove causation.
- For each edge, state the population/context to which it might apply and what evidence supports it.
- Distinguish a person's internal state, what they express, and what an observer infers.
- Use scenarios or equations only when assumptions and parameter status are explicit; label toy values as illustrative, never empirical.
- Do not use the map to diagnose individuals or imply a validated psychological profile.

---
name: construct-operationalization
description: Turn an extended 5DDM construct or relation into a research-ready operational definition, candidate indicators, discriminant tests, and falsifiable validation plan. Use for measurement, questionnaire, study-design, or model-validation requests.
---

# Construct Operationalization

Use `../5ddm-core/references/extended-5ddm-model.md`. A named construct is a proposal, not proof of a separate faculty or scale.

## Specification checklist

For each construct or relation, state:

1. **Target and scope:** construct code/name, population, context, and time scale.
2. **Definition:** what is included and explicitly excluded.
3. **Role:** process, context/input, orientation, motivation, social interactivity, or manifestation.
4. **Candidate indicators:** multiple appropriate methods where possible (e.g. self-report, informant report, behavioural task, observation, physiological measure, longitudinal record); explain what each can and cannot capture.
5. **Neighbouring constructs:** likely overlap, discriminant distinction, confounds, and alternative explanations.
6. **Temporal model:** when an indicator is measured and how repeated observations distinguish within-person change from between-person differences.
7. **Falsifier:** what result would lead to revising, merging, or rejecting the proposed distinction or relation.

## Validation plan

Match the plan to the user's actual study stage. Possible stages include expert content review; cognitive interviewing and item refinement; reliability and construct-structure tests; discriminant and measurement-invariance evaluation; longitudinal or within-person testing; and held-out prediction against simpler baselines and established measures. Recommend preregistration, uncertainty reporting, missing-data handling, sensitivity checks, and independent replication when relevant.

## Output

```text
Construct / relation:
Operational definition and exclusions:
Candidate indicators and limitations:
Neighbouring constructs / confounds:
Time scale and sampling:
Discriminant or predictive test:
Evidence that would revise or reject it:
Limit: proposed measurement, not a validated instrument.
```

## Guardrails

- Do not convert the 60 labels mechanically into 60 scales or factors.
- Do not invent validated items, cutoffs, norms, or clinical interpretations.
- Keep evidential confidence, interpersonal trust, religious commitment, and value-based resolve distinct when studying IDI20.
- Separate IDD2 affiliation motive from IDS2 relationship behaviour; IDI13 execution process from IDR5 behaviour; IDS6 identity synthesis from IDR2/IDR4 outcomes.
- Do not call a construct “validated” unless evidence from the specified measure and population supports that claim.

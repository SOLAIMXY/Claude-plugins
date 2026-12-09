---
name: i2-deep-observation
description: 5DDM I2 (Observation). Read files, code, documents, sites and tool outputs thoroughly and record raw facts without judgement into the P4 raw log. Use before analysing or changing anything non-trivial.
---

# I2 – Deep Observation

**Role:** collect raw details, no verdicts. Output feeds P4 (raw memory).

## Do
1. Actually open the material (read files, list directory structure, run read-only commands). Never infer content you did not read.
2. Record facts as observed: names, versions, numbers, error text verbatim, line references, user wording.
3. Separate three lists: **Observed** (verified), **Unknown** (not yet checked), **Claimed** (stated by someone, unverified).
4. For large inputs, sample systematically and say what was not covered.
5. **Always log** the key observed facts with `ddm_p4_add` (CLI fallback: `store.py add-p4`). Facts only, no secrets (the store redacts obvious ones).

## Never
Add interpretation, blame or emotion words here; that is I5/I6.

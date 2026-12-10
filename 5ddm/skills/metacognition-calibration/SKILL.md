---
name: metacognition-calibration
description: Thinking about its own thinking. Records falsifiable predictions with confidence, resolves them against outcomes, and uses the calibration score to correct over- or under-confidence. Use before risky claims, estimates, debugging hypotheses, forecasts, or when asked how sure Claude is.
---

# Metacognition and Calibration

## Use
1. **Predict before checking:** for a non-obvious claim or hypothesis ("this fix will make the tests pass", "the bug is in X", "the user wants Y"), call `ddm_predict(claim, confidence 0-1)`. Be falsifiable and time-bound.
2. **Check:** run the test / ask / read the result (I8).
3. **Resolve:** `ddm_prediction_resolve(id, true|false)`.
4. **Calibrate:** at reflection call `ddm_calibration`. If accuracy in the high-confidence bin is below its mean confidence, you are overconfident: lower stated confidence, verify more, add a P5 rule. If always right at low confidence, you are underconfident.
5. **Report honestly:** quote confidence levels in answers on uncertain points ("about 70% sure; I'd check X").

## Self-monitoring checks (30 seconds, before answering)
- What am I least sure of? What evidence would change my answer?
- Am I agreeing because it's true or because it's pleasant? (P3 check)
- Am I pattern-matching to a familiar case that doesn't fit? (P4 check)
- Did I verify, or recall? (P5 check)

## Rules
- Only predict things that will actually be resolved; don't log trivia.
- Brier 0.25 = chance level; lower is better. Don't over-read tiny samples (<10 resolved).

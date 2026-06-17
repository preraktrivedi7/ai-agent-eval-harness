# Evaluation Rubric

Phase 1 uses deterministic scoring. The evaluator checks whether the output contains required
facts and whether it includes prohibited claims.

## Current Score

The score is a value between `0.0` and `1.0`.

- Required fact coverage starts as the fraction of required facts found.
- Each prohibited claim applies a fixed penalty.
- A run passes an example only when no required facts are missing and no prohibited claims appear.

## Future Rubric Dimensions

Later phases may add:

- Faithfulness to source text.
- Completeness beyond exact fact phrases.
- Format adherence.
- Tone and audience fit.
- Severity-weighted violations.
- Calibrated LLM-as-judge review.

Deterministic checks should remain available even after judge-based scoring is added because they
are cheap, explainable, and easy to gate on.


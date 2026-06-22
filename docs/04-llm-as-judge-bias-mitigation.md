# LLM-as-Judge Bias Mitigation

LLM-as-judge scoring is not implemented in Phase 1. When added, it should be treated as a
measurement system that needs calibration rather than as an objective source of truth.

Planned controls:

- Keep deterministic checks for facts and prohibited claims.
- Use rubrics with explicit pass and fail criteria.
- Hide model identity from judge prompts where practical.
- Include calibration examples with known expected outcomes.
- Track disagreement between judge scores and deterministic checks.
- Review samples manually before using judge results for release gates.

Judge scores should support analysis, not replace clear product requirements.


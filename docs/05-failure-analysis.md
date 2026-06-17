# Failure Analysis

Failure analysis should help teams understand what changed, why it matters, and whether a fix is
needed. Phase 1 records enough information to inspect each local result manually.

## Current Artifact

`data/sample_runs/fake_eval_results.jsonl` contains one row per evaluated example:

- Example ID.
- Task type.
- Model name.
- Model output.
- Score.
- Pass or fail status.
- Missing required facts.
- Prohibited claims found.
- Scoring metadata.

## Future Views

The dashboard should eventually group failures by dataset, tag, evaluator, model, prompt version,
and severity. It should also make before-and-after comparisons easy for reviewers.


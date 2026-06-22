# Golden Dataset Design

Golden datasets are JSONL files. Each row is a single evaluation example with source material,
expected facts, prohibited claims, and lightweight metadata.

## Required Fields

- `id`: stable example identifier.
- `task_type`: workflow being evaluated.
- `input`: user-facing instruction or task prompt.
- `source_text`: source material the model should use.
- `reference_answer`: concise target answer for human review.
- `must_include_facts`: facts that must appear in the output.
- `must_not_include`: claims that must not appear in the output.
- `format_requirements`: basic formatting expectations.
- `difficulty`: `easy`, `medium`, or `hard`.
- `tags`: labels for filtering and reporting.

## Design Principles

- Use public or synthetic data unless private data handling is explicitly supported.
- Keep examples stable so score changes indicate behavior changes.
- Write required facts as concrete, checkable phrases.
- Separate facts from style preferences.
- Version datasets in filenames, such as `filing_summaries.v1.jsonl`.


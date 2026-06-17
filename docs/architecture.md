# Architecture

The project uses a small `src/` Python package with explicit boundaries.

## Core Modules

- `schemas.py`: Pydantic contracts for golden examples and eval results.
- `datasets/loader.py`: JSONL loading and validation.
- `model_clients/`: model execution interface and deterministic fake clients.
- `evaluators/`: scoring interfaces and deterministic evaluator.
- `runners/run_eval.py`: local orchestration for the fake evaluation workflow.
- `reporting/`, `storage/`, `regression/`: reserved package boundaries for later phases.

## Data Flow

1. Load a JSONL golden dataset.
2. Validate each row against the schema.
3. Generate model output for each example.
4. Score the output.
5. Write one JSONL result row per example.
6. Read sample runs in the dashboard.

This keeps Phase 1 easy to run locally while leaving clear interfaces for provider clients, persistent
storage, and richer reporting.

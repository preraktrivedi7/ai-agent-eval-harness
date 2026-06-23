# AI Agent Eval Harness

AI teams need evals before they can trust model changes. Prompt edits, model upgrades,
retrieval changes, and safety rules can all alter behavior in ways that are hard to see from
manual spot checks. This project provides a local-first harness for testing model behavior
against golden datasets, deterministic checks, and eventually judge rubrics and regression gates.

Phase 1 is a complete local MVP. It runs without API keys, paid services, or hosted
infrastructure.

## What It Does Now

- Loads golden datasets from JSONL.
- Validates records with Pydantic schemas.
- Runs deterministic fake model clients with high, medium, and low quality modes.
- Scores outputs for required fact coverage and prohibited claim violations.
- Writes JSONL sample run artifacts to `data/sample_runs/`.
- Provides a placeholder Streamlit dashboard that reads local sample runs.
- Includes tests, Ruff linting, a Makefile, and GitHub Actions CI.

## Coming Later

- Optional OpenAI, Anthropic, and local provider integrations.
- LLM-as-judge rubrics with calibration data.
- SQLite-backed run storage.
- Regression gates for pull requests and release candidates.
- A fuller dashboard for run comparison and failure analysis.
- Hosted documentation once the project surface stabilizes.

## Quickstart

Requires Python 3.11 or newer.

```bash
python3 -m venv .venv
source .venv/bin/activate
make install
make test
make run-fake-eval
make run-dashboard
```

The fake eval writes `data/sample_runs/fake_eval_results.jsonl`. The dashboard reads the most
recent JSONL file in that directory.

## Common Commands

```bash
make install        # install package and development dependencies
make lint           # run Ruff
make test           # run pytest
make run-fake-eval  # run the local fake model evaluation
make run-dashboard  # start the placeholder Streamlit dashboard
```

## Dataset Format

Golden datasets live under `data/golden/` as JSONL. Each row contains the prompt input,
source text, a reference answer, required facts, prohibited claims, format requirements,
difficulty, and tags.

See `data/golden/filing_summaries.v1.jsonl` for synthetic filing-style examples.

## Provider Integrations

Real provider calls are intentionally out of scope for Phase 1. Future integrations will be
optional and isolated behind model client interfaces so the harness can continue to run locally
without credentials.

## Development Notes

The package uses a `src/` layout. Core behavior is intentionally small:

- `eval_harness.datasets.loader` validates JSONL golden datasets.
- `eval_harness.model_clients.fake_client` produces deterministic local outputs.
- `eval_harness.evaluators.deterministic` scores fact coverage and prohibited claims.
- `eval_harness.runners.run_eval` wires the local MVP together.

For a deeper project brief, architecture map, roadmap, and dated update log, see
`PROJECT.md`.

# Documentation

AI Agent Eval Harness is a local-first project for evaluating LLM behavior against golden
datasets. Phase 1 establishes the repo structure, JSONL data contract, fake model clients,
deterministic scoring, sample run artifacts, tests, and a placeholder dashboard.

## Start Here

- [Product overview](00-product-overview.md)
- [Behavior specification](01-behavior-spec.md)
- [Golden dataset design](02-golden-dataset-design.md)
- [Evaluation rubric](03-eval-rubric.md)
- [Architecture](architecture.md)
- [Roadmap](08-roadmap.md)

## Current Boundary

The current implementation does not call real model providers, persist to SQLite, run
LLM-as-judge scoring, or enforce regression gates. Those features are described here so future
work has a clear direction.


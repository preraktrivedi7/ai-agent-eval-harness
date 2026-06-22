# Contributing

Thanks for helping improve the harness. The project is early, so the best contributions are
small, well-tested changes that make the evaluation workflow clearer or more reliable.

## Local Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
make install
```

## Before Opening a Pull Request

Run:

```bash
make lint
make test
```

For changes to runner behavior, also run:

```bash
make run-fake-eval
```

## Contribution Scope

Good early contributions include dataset validation improvements, deterministic evaluator
coverage, documentation clarity, and small runner ergonomics. Provider integrations,
database-backed storage, and regression gates should stay aligned with the roadmap before
implementation.

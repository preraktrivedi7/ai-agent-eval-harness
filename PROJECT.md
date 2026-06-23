# AI Agent Eval Harness Project Manual

Updated: 2026-06-23

This is the compact source of truth for the project idea, current implementation, design
direction, and dated progress. Read this when you need the full context without opening every
README, doc, test, and module first.

## 1. One-Screen Summary

AI Agent Eval Harness is a local-first open-source framework for evaluating LLM behavior before
model, prompt, retrieval, or policy changes reach users. The project starts with deterministic
evaluation over golden datasets and is designed to grow into optional provider integrations,
LLM-as-judge scoring, regression gates, and an analysis dashboard.

Current state: Phase 1 local MVP.

Current guarantee: contributors can run the project without API keys, paid services, databases,
or hosted infrastructure.

Core loop:

```txt
golden JSONL -> schema validation -> model client -> evaluator -> JSONL run artifact -> dashboard
```

Phase 1 deliberately uses fake model clients. That keeps the first milestone deterministic,
testable, cheap, and safe for public contribution.

## 2. Why This Exists

AI product behavior changes for many reasons:

- Prompt edits alter formatting, refusal behavior, or fact selection.
- Model upgrades improve some tasks while regressing others.
- Retrieval and ranking changes shift the evidence a model sees.
- Safety and policy rules can block valid outputs or miss risky ones.
- Manual spot checks are inconsistent and hard to repeat.

This project treats model behavior as something that should be tested like product behavior.
The target user is an engineer, product-minded technical lead, or AI platform owner who needs a
repeatable way to answer:

- Did this change preserve required facts?
- Did it introduce unsupported or prohibited claims?
- Which examples failed, and why?
- Is a new model/prompt good enough to ship?
- Which failures are deterministic product bugs versus subjective quality issues?

The project avoids hype. The goal is not to declare that evals are perfect. The goal is to make
behavior checks explicit, reviewable, reproducible, and cheap enough to run often.

## 3. Product Positioning

### Current Product

A Python 3.11+ local harness that:

- Loads golden datasets from JSONL.
- Validates examples with Pydantic.
- Runs deterministic fake model clients at configurable quality levels.
- Scores outputs for required fact coverage and prohibited claim violations.
- Writes JSONL result artifacts.
- Displays sample run results in a minimal Streamlit dashboard.
- Ships with tests, Ruff linting, Make targets, and GitHub Actions CI.

### Future Product

A fuller evaluation platform that:

- Runs real model providers behind optional clients.
- Stores run history in SQLite.
- Supports deterministic and LLM-as-judge evaluators.
- Compares candidate runs against baselines.
- Enforces regression gates in CI.
- Helps reviewers inspect failures by dataset, tag, model, prompt version, and severity.

### Non-Goals For Phase 1

Phase 1 does not include:

- OpenAI, Anthropic, Ollama, LangChain, or LlamaIndex calls.
- LLM-as-judge scoring.
- SQLite persistence.
- Regression gates.
- Hosted docs.
- Auth, deployment, or multi-user workflows.
- Complex dashboard UX.
- Vector databases.

## 4. Audience And Contribution Style

Primary audience:

- Engineers building AI product workflows.
- Teams that need local, repeatable checks before connecting paid providers.
- Contributors who want a clear first codebase for eval infrastructure.

Contribution style:

- Prefer deterministic behavior before subjective scoring.
- Keep public examples synthetic or clearly public.
- Keep provider integrations optional.
- Keep tests focused on stable product contracts.
- Avoid large abstractions before the workflow needs them.
- Update this manual when concepts, commands, schemas, or phase boundaries change.

## 5. Repository Map

```txt
.
|-- README.md                         public quickstart
|-- PROJECT.md                        full project manual
|-- pyproject.toml                    package metadata, deps, pytest, Ruff
|-- Makefile                          install/lint/test/run commands
|-- data/
|   |-- golden/filing_summaries.v1.jsonl
|   |-- sample_runs/fake_eval_results.jsonl
|   `-- sample_db/.gitkeep
|-- docs/                             focused design notes and roadmap
|-- src/eval_harness/
|   |-- schemas.py                    Pydantic data contracts
|   |-- config.py                     project/data path config
|   |-- datasets/loader.py            JSONL loader and validation errors
|   |-- model_clients/                base interface and fake client
|   |-- evaluators/                   base interface and deterministic scoring
|   |-- runners/run_eval.py           local eval orchestration
|   |-- storage/                      reserved for later SQLite work
|   |-- reporting/                    reserved for later reporting work
|   `-- regression/                   reserved for later gate work
|-- app/dashboard.py                  placeholder Streamlit dashboard
|-- scripts/run_fake_eval.py          CLI wrapper
|-- scripts/seed_demo_db.py           future placeholder
|-- tests/                            import, loader, client, evaluator tests
`-- .github/workflows/ci.yml          Ruff + Pytest
```

## 6. Mental Model

The project has five core concepts.

### Golden Example

A single stable test case. It contains task instructions, source material, a reference answer,
facts that must appear, claims that must not appear, format expectations, difficulty, and tags.

### Dataset Loader

Reads JSONL and validates each row into a typed `GoldenExample`. Invalid rows fail with file and
line context so dataset authors can fix the source quickly.

### Model Client

An abstraction for generating an output from a `GoldenExample`. Phase 1 ships only fake clients.
Future real clients should implement the same interface and keep provider-specific setup isolated.

### Evaluator

Scores an output against a golden example. Phase 1 uses deterministic phrase matching. Future
evaluators can add format checks, semantic rubrics, and LLM-as-judge review.

### Run Artifact

A JSONL file with one result per example. It is intentionally simple so the dashboard, tests, and
future storage layer can build on a clear data contract.

## 7. Current Data Contracts

### `GoldenExample`

Required fields:

```txt
id: non-empty string
task_type: non-empty string
input: non-empty string
source_text: non-empty string
reference_answer: non-empty string
must_include_facts: non-empty list[str]
must_not_include: list[str]
format_requirements: FormatRequirements
difficulty: "easy" | "medium" | "hard"
tags: list[str]
```

Validation:

- `must_include_facts`, `must_not_include`, and `tags` cannot contain blank strings.
- `must_include_facts` must contain at least one item.
- `difficulty` is constrained to `easy`, `medium`, or `hard`.

### `FormatRequirements`

```txt
bullet_count: int >= 1 | null
tone: string | null
max_words: int >= 1 | null
```

Phase 1 records these requirements but only fake clients use `bullet_count` to shape output.
Deterministic scoring does not yet grade tone, max words, or bullet count.

### `DeterministicScore`

```txt
example_id
model_name
score: 0.0..1.0
passed: bool
required_facts_found
required_facts_missing
prohibited_claims_found
details
```

### `EvalResult`

The persisted result row. It includes task ID, model name, raw output, pass/fail, score, found and
missing required facts, prohibited claims, and evaluator metadata.

## 8. Sample Dataset

Dataset: `data/golden/filing_summaries.v1.jsonl`

Current examples: 5 synthetic business/filing-style summarization tasks.

Current task type: `executive_summary`

Current themes:

- Quarterly operating results and customer concentration.
- Supplier concentration and contract renewal risk.
- Proposed all-stock merger with approvals pending.
- Retail annual report signals and store closures.
- Registration statement metrics, losses, subscription mix, and voting control.

Dataset design rules:

- Use public or synthetic source material.
- Keep required facts concrete enough for deterministic matching.
- Put unsupported or dangerous claims in `must_not_include`.
- Version dataset filenames.
- Keep reference answers concise and reviewable.

## 9. Fake Model Clients

Class: `FakeModelClient`

Purpose: provide deterministic outputs with predictable quality levels so the harness can be
tested without live providers.

Quality levels:

```txt
high   -> includes all required facts
medium -> includes all but one required fact
low    -> includes first required fact and the first prohibited claim, when available
```

Output format:

- Bullet list.
- Each selected fact is emitted as a bullet.
- If a target bullet count exists, filler bullets are added until the count is reached.
- Output is deterministic for the same example and quality level.

Why fake clients matter:

- They make CI stable.
- They exercise the complete runner path.
- They let contributors inspect failure behavior without credentials.
- They establish the provider-client interface before real integrations exist.

## 10. Deterministic Scoring

Class: `DeterministicEvaluator`

Algorithm:

1. Normalize output and target phrases.
2. Mark required facts as found when their normalized phrase appears in output.
3. Mark prohibited claims as found when their normalized phrase appears in output.
4. Compute required fact coverage: `found_required / total_required`.
5. Apply prohibited claim penalty: `min(1.0, prohibited_count * 0.25)`.
6. Score: `max(0.0, coverage - penalty)`, rounded to 4 decimals.
7. Pass only when no required facts are missing and no prohibited claims are found.

Normalization:

- Lowercase.
- Preserve letters, digits, `.`, `%`, and `$`.
- Convert other punctuation/spacing to single spaces.

Current strengths:

- Cheap and deterministic.
- Easy to explain in PR reviews.
- Good for hard requirements like facts and banned claims.

Current limitations:

- Phrase matching is brittle when wording changes.
- It does not detect semantic equivalents.
- It does not evaluate tone, concision, bullet count, or source faithfulness beyond listed facts.
- It does not grade severity beyond the fixed prohibited-claim penalty.

## 11. Runner Flow

Entrypoint: `scripts/run_fake_eval.py`

Core function: `run_eval(...)`

Default inputs:

```txt
dataset: data/golden/filing_summaries.v1.jsonl
output:  data/sample_runs/fake_eval_results.jsonl
quality: high
```

CLI options:

```bash
python scripts/run_fake_eval.py --dataset PATH --output PATH --quality high
python scripts/run_fake_eval.py --quality medium
python scripts/run_fake_eval.py --quality low
```

Make target:

```bash
make run-fake-eval
```

Result behavior:

- The output directory is created if needed.
- Existing default sample run file is overwritten.
- Each dataset row produces one JSONL result row.
- Rows are JSON-sorted for stable output.

## 12. Dashboard

File: `app/dashboard.py`

Current role: placeholder dashboard that proves local results can be loaded and shown.

Current behavior:

- Looks in `data/sample_runs/` for JSONL files.
- Selects the most recently modified run.
- Displays example count, pass count, average score, and a result table.
- Shows missing required facts and prohibited claims per example.
- Explains the planned future dashboard views.

Current non-goal:

- The dashboard is not yet a full analysis product. It intentionally avoids complex state,
filters, charts, storage, and comparison views.

## 13. Commands

Requires Python 3.11+.

```bash
python3 -m venv .venv
source .venv/bin/activate
make install
make lint
make test
make run-fake-eval
make run-dashboard
```

Make targets:

```txt
install        install editable package and dev dependencies
lint           run Ruff
test           run Pytest
run-fake-eval  run local fake eval
run-dashboard  start Streamlit dashboard
```

Useful local override:

```bash
make test PYTHON=.venv/bin/python
```

## 14. Testing Strategy

Current tests:

- Package imports load successfully.
- Valid sample dataset loads.
- Invalid dataset rows raise `DatasetLoadError` with line context.
- Fake model output is deterministic.
- Fake model quality levels produce distinct behavior.
- Deterministic evaluator passes complete outputs.
- Deterministic evaluator catches missing facts and prohibited claims.

Test philosophy:

- Keep Phase 1 tests deterministic.
- Test public behavior, not incidental implementation.
- Add tests when changing schemas, loader errors, scoring semantics, or runner output.
- Avoid network-dependent tests until provider clients are optional and isolated.

CI:

- Runs on push to `main`.
- Runs on pull requests.
- Executes `ruff check .` and `pytest`.

## 15. Documentation Layout

`README.md`: public quickstart and project overview.

`PROJECT.md`: this full-context project manual.

`docs/index.md`: documentation entrypoint.

Focused docs:

- Product overview.
- Behavior specification.
- Golden dataset design.
- Evaluation rubric.
- LLM-as-judge bias mitigation.
- Failure analysis.
- Regression gates.
- Model decision memo.
- Roadmap.
- Architecture.
- Public excerpts.

Keep docs concise and practical. Prefer specific behavior and constraints over generic claims.

## 16. Extension Guide

### Add A Dataset

1. Create `data/golden/<name>.vN.jsonl`.
2. Follow the `GoldenExample` contract.
3. Include concrete `must_include_facts`.
4. Include realistic `must_not_include` claims.
5. Add or update loader tests if schema behavior changes.
6. Run `make test`.

### Add A Model Client

1. Implement the `ModelClient` interface.
2. Keep credentials optional and out of committed files.
3. Keep provider configuration isolated.
4. Add deterministic tests around request construction or mocked responses.
5. Do not make existing local commands require provider credentials.

### Add An Evaluator

1. Implement the evaluator interface.
2. Return structured score details.
3. Preserve deterministic checks for hard requirements.
4. Add tests for pass, fail, partial, and prohibited-claim cases.
5. Document scoring semantics before using scores in gates.

### Add Storage

1. Preserve JSONL run output as a simple artifact path.
2. Add SQLite as an optional local persistence layer.
3. Define migrations before expanding dashboard state.
4. Keep read paths simple enough for contributors to inspect directly.

### Add Regression Gates

1. Define baseline run selection.
2. Define pass/fail thresholds.
3. Separate hard blockers from warnings.
4. Produce CI-friendly summaries.
5. Allow documented overrides for deliberate behavior changes.

## 17. Phase Roadmap

### Phase 1: Local MVP

Status: implemented in PR #1.

Included:

- Project skeleton.
- JSONL golden dataset schema and loader.
- Five synthetic filing-style examples.
- Fake model clients.
- Deterministic evaluator.
- Local eval runner.
- Sample run output.
- Tests, Ruff, Pytest, Makefile, CI.
- README, docs, contributor files.
- Placeholder dashboard.

### Phase 2: Real Model Clients

Planned:

- Optional OpenAI, Anthropic, and local provider clients.
- Provider config and environment examples.
- Mocked tests for provider request/response handling.
- Side-by-side model comparison support.

Decision points:

- Which provider client comes first.
- How to record prompt/model/provider metadata.
- How to handle retries and rate limits without hiding failures.

### Phase 3: Storage And Reporting

Planned:

- SQLite-backed run history.
- Run metadata and example-level result tables.
- Dashboard filtering by dataset, tags, model, score, and failure type.
- Before/after run comparison.

Decision points:

- Migration tool.
- DB schema.
- Whether JSONL remains the primary interchange format.

### Phase 4: Judge Rubrics And Gates

Planned:

- LLM-as-judge evaluator interface.
- Calibration examples.
- Judge bias mitigation controls.
- Regression gate config.
- CI summaries for release decisions.

Decision points:

- Judge prompt format.
- Rubric versioning.
- Gate thresholds and override process.

## 18. Current Operational State

As of 2026-06-23:

- Draft PR #1 exists for the Phase 1 foundation.
- PR branch: `bootstrap/repo-foundation-pr`.
- Base branch: `main`.
- CI passed on the PR branch.
- A previous first-push branch, `bootstrap/repo-foundation`, still exists remotely.
- GitHub default branch may still need to be changed to `main` after PR #1 is merged.

Recommended repository cleanup after merge:

1. Merge PR #1 into `main`.
2. Set GitHub default branch to `main`.
3. Delete the older remote branch `bootstrap/repo-foundation` if it is no longer needed.
4. Keep or delete `bootstrap/repo-foundation-pr` according to normal branch cleanup policy.

## 19. Dated Update Log

### 2026-06-17

- Created the initial Phase 1 local MVP.
- Added Python 3.11+ package skeleton using `src/`.
- Added Pydantic schemas for golden examples, deterministic scores, and eval results.
- Added JSONL dataset loader with useful validation errors.
- Added fake model client with `high`, `medium`, and `low` quality modes.
- Added deterministic evaluator for required facts and prohibited claims.
- Added fake eval runner and script wrapper.
- Added five synthetic filing-style dataset examples.
- Added sample JSONL run output.
- Added placeholder Streamlit dashboard.
- Added tests for imports, loader behavior, fake client behavior, and deterministic scoring.
- Added Ruff, Pytest, Makefile, GitHub Actions CI, README, docs, and contributor files.
- Validated locally with lint, tests, fake eval run, and dashboard smoke test.

### 2026-06-22

- Pushed the initial work to GitHub.
- Created an empty `main` base branch because the first pushed branch became the default branch.
- Created PR-compatible branch `bootstrap/repo-foundation-pr`.
- Opened draft PR #1 into `main`.
- Confirmed PR #1 was mergeable.
- Confirmed GitHub Actions CI completed successfully.

### 2026-06-23

- Added this project manual as the dense onboarding and project-state reference.
- Documented current architecture, contracts, scoring behavior, roadmap, extension paths, and
  repository operational state.

## 20. Glossary

Golden dataset: curated examples used as stable behavior tests.

Golden example: one row in a golden dataset.

Required fact: a phrase that must appear in the model output.

Prohibited claim: a phrase that must not appear in the model output.

Deterministic evaluator: evaluator that produces repeatable scores without model calls.

LLM-as-judge: future evaluator that uses a model to grade outputs against a rubric.

Regression gate: future CI/release check that blocks unacceptable behavior changes.

Run artifact: JSONL output from an evaluation run.

Provider client: future model client implementation for a real model provider.

## 21. Maintainer Checklist

Before merging changes:

- Does the change preserve local operation without credentials?
- Are public commands still accurate?
- Are schemas and run artifacts documented if changed?
- Are tests deterministic?
- Does CI pass?
- Are docs updated for public workflow changes?
- Are committed examples public or synthetic?
- Are future features clearly separated from current behavior?


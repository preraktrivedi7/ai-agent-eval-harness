# Product Overview

Modern AI products change quickly. A team may adjust a prompt, swap a model, alter retrieval,
or change post-processing and unintentionally shift behavior. Manual review catches some issues,
but it is slow, inconsistent, and hard to repeat.

AI Agent Eval Harness is intended to make behavior checks repeatable:

- Golden datasets define the expected behavior for representative tasks.
- Model clients run the same examples against a target implementation.
- Evaluators score outputs with deterministic checks and later judge rubrics.
- Reports help teams inspect failures and compare runs.
- Regression gates eventually prevent known bad behavior from shipping.

Phase 1 focuses on the smallest useful loop: load data, generate deterministic fake outputs,
score them, write run artifacts, and display a basic local dashboard.


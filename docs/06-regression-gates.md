# Regression Gates

Regression gates are not implemented in Phase 1. The intended future behavior is to compare a
candidate run against a baseline and fail when changes cross agreed thresholds.

Possible gate inputs:

- Minimum pass rate.
- Maximum number of critical failures.
- No newly introduced prohibited claims.
- No score drop on protected examples.
- Manual approval requirement for known tradeoffs.

Gates should be strict enough to catch regressions while still allowing deliberate product
changes with documented review.


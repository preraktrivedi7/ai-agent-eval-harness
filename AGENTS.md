# Contributor Notes

This repository favors small, reviewable changes with clear tests. Keep Phase 1 local-first:
no network model calls, no database dependency, and no hosted service requirement.

When adding behavior:

- Prefer deterministic tests for scoring and data loading.
- Keep provider-specific logic behind model client interfaces.
- Avoid broad refactors unless they remove a real maintenance issue.
- Update docs when a public command, schema, or workflow changes.

